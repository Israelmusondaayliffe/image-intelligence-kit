#!/usr/bin/env python3
"""Offline checks for Image Intelligence Kit. Standard library only.

Run: python tests/run_checks.py
It checks the plugin files and tests the pixel comparison tool with PNG files
built in memory. It uses no network, runs no model and leaves no files behind.
"""
import csv
import importlib.util
import json
import os
import re
import struct
import subprocess
import sys
import tempfile
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "image-intelligence-kit"
TOOL = ROOT / "skills" / "image-preservation-auditor" / "scripts" / "compare_pixels.py"
results = []


def test(name, ok, detail=""):
    results.append((name, bool(ok), detail))


def read(path):
    return Path(path).read_text(encoding="utf-8")


def load(relative):
    try:
        return json.loads(read(ROOT / relative))
    except (OSError, ValueError) as error:
        test("read " + relative, False, str(error))
        return {}


def text_files():
    """Every UTF-8 file in the repo, as (relative path, text)."""
    found = []
    for path in sorted(ROOT.rglob("*")):
        rel = path.relative_to(ROOT).as_posix()
        if not path.is_file() or rel.startswith(".git/") or "__pycache__" in rel:
            continue
        try:
            found.append((rel, read(path)))
        except UnicodeDecodeError:
            continue
    return found


# 1. Manifests agree on name, version and description.
root_manifest = load("plugin.json")
claude = load(".claude-plugin/plugin.json")
codex = load(".codex-plugin/plugin.json")
claude_market = load(".claude-plugin/marketplace.json")
codex_market = load(".agents/plugins/marketplace.json")
for key in ("name", "version", "description"):
    values = [m.get(key) for m in (root_manifest, claude, codex)]
    test("manifests agree on " + key, values[0] and values.count(values[0]) == 3, str(values))
test("plugin name", claude.get("name") == NAME, str(claude.get("name")))
test("root manifest holds only the portable fields",
     sorted(root_manifest) == ["$schema", "description", "name", "version"], str(sorted(root_manifest)))
test("marketplaces list the plugin",
     claude_market.get("name") == NAME and codex_market.get("name") == NAME
     and [p.get("name") for p in claude_market.get("plugins", [])] == [NAME]
     and [p.get("name") for p in codex_market.get("plugins", [])] == [NAME])
interface = codex.get("interface", {})
test("codex interface block",
     interface.get("displayName") == "Image Intelligence Kit" and len(interface.get("defaultPrompt", [])) == 3
     and (ROOT / interface.get("logo", "missing")).is_file() and (ROOT / codex.get("skills", "missing")).is_dir())

# 2. Exactly 18 skills, each with valid front matter and a Codex card.
skills_dir = ROOT / "skills"
skills = sorted(p.name for p in skills_dir.iterdir() if p.is_dir())
test("18 skills", len(skills) == 18, "found %d" % len(skills))


def front_matter(text):
    """Return the name and description from simple YAML front matter."""
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        return None
    fields = {}
    key = None
    for line in match.group(1).split("\n"):
        top = re.match(r"([A-Za-z_-]+):\s*(.*)$", line)
        if top:
            key = top.group(1)
            fields[key] = top.group(2).strip()
        elif key and line.startswith((" ", "\t")):
            fields[key] = (fields[key] + " " + line.strip()).strip()
    for key, value in list(fields.items()):
        value = re.sub(r"^[>|][+-]?\s*", "", value)
        if value[:1] == '"':
            try:
                value = json.loads(value)
            except ValueError:
                return None
        elif value[:1] == "'" and value[-1:] == "'":
            value = value[1:-1].replace("''", "'")
        fields[key] = value
    return fields


skill_text = {}
for skill in skills:
    path = skills_dir / skill / "SKILL.md"
    if not path.is_file():
        test("skill %s has SKILL.md" % skill, False)
        continue
    skill_text[skill] = read(path)
    fields = front_matter(skill_text[skill])
    ok = bool(fields) and fields.get("name") == skill and bool(re.fullmatch(r"[a-z0-9-]{1,64}", skill))
    test("skill %s name matches its folder" % skill, ok, str(fields.get("name") if fields else "no front matter"))
    size = len(fields.get("description", "")) if fields else 0
    test("skill %s description length" % skill, 0 < size <= 1024, "%d characters" % size)
    card_path = skills_dir / skill / "agents" / "openai.yaml"
    card = read(card_path) if card_path.is_file() else ""
    short = re.search(r'^\s*short_description:\s*"(.*)"\s*$', card, re.M)
    prompt = re.search(r'^\s*default_prompt:\s*"(.*)"\s*$', card, re.M)
    test("skill %s codex card" % skill,
         bool(short) and 0 < len(short.group(1)) < 65 and bool(prompt) and ("$" + skill + " ") in prompt.group(1)
         and bool(re.search(r"^\s*display_name:\s*\S", card, re.M))
         and bool(re.search(r"^\s*allow_implicit_invocation:\s*true\s*$", card, re.M)),
         "short_description under 65 characters, default_prompt names $%s, implicit invocation on" % skill)

# 3. Test cases: 72 unique rows, the same four kinds for every skill.
try:
    rows = list(csv.DictReader(read(ROOT / "tests" / "cases.csv").splitlines()))
except OSError as error:
    rows = []
    test("read tests/cases.csv", False, str(error))
kind_column = "case" if rows and "case" in rows[0] else "kind"
ids = [r.get("id") for r in rows]
test("72 test cases", len(rows) == 72, "found %d" % len(rows))
test("test case ids are unique", len(set(ids)) == len(ids) and all(ids))
test("test case rows are unique", len({tuple(sorted(r.items())) for r in rows}) == len(rows))
test("test cases name real skills", {r.get("skill") for r in rows} <= set(skills),
     str(sorted({str(r.get("skill")) for r in rows} - set(skills))))
all_kinds = {r.get(kind_column) for r in rows}
test("four kinds of test case", len(all_kinds) == 4, str(sorted(map(str, all_kinds))))
for skill in skills:
    kinds = [r.get(kind_column) for r in rows if r.get("skill") == skill]
    test("skill %s has four kinds of case" % skill, len(kinds) == 4 and set(kinds) == all_kinds, str(kinds))

# 4. Every R-number a skill cites is in docs/Research.md with the same link.
research_path = ROOT / "docs" / "Research.md"
research = read(research_path) if research_path.is_file() else ""
sections = {}
for part in re.split(r"(?m)^(?=#{1,6} )", research):
    head = re.match(r"#{1,6}\s+\[?(R\d+)\b", part)
    if head:
        sections[head.group(1)] = part
test("research register has 20 entries", len(sections) == 20, "found %d R-number headings in docs/Research.md" % len(sections))
for skill, text in skill_text.items():
    problems = []
    for key in sorted(set(re.findall(r"\bR\d{1,3}\b", text))):
        if key not in sections:
            problems.append("%s is not in docs/Research.md" % key)
    for label, url in re.findall(r"\[([^\]]*)\]\(([^)\s]+)\)", text):
        for key in re.findall(r"\bR\d{1,3}\b", label):
            if key in sections and url not in sections[key]:
                problems.append("%s links to %s, which is not its link in docs/Research.md" % (key, url))
    test("skill %s research citations" % skill, not problems, "; ".join(problems))

# 5. Relative links in Markdown files resolve.
broken = []
for rel, text in text_files():
    if not rel.endswith(".md"):
        continue
    prose = re.sub(r"(?s)```.*?```", "", text)
    for target in re.findall(r"\]\(([^)\s]+)\)", prose):
        if re.match(r"[a-z][a-z0-9+.-]*:|#", target, re.I):
            continue
        if not (ROOT / rel).parent.joinpath(target.split("#")[0]).exists():
            broken.append("%s links to %s" % (rel, target))
test("relative links resolve", not broken, "; ".join(broken))

# 6. No private data anywhere in the repo.
PRIVATE = [
    ("email address", r"[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[a-z]{2,}\b"),
    ("local path", r"/(?:Users|home)/"),
    ("Notion link", r"notion[.](?:so|site|com)"),
    ("tracking tag", r"utm[_]"),
    ("file-upload link", r"file-upload:[/][/]"),
]
leaks = []
for rel, text in text_files():
    for label, pattern in PRIVATE:
        hit = re.search(pattern, text, re.I)
        if hit:
            leaks.append("%s in %s: %s" % (label, rel, hit.group(0)))
test("no private data", not leaks, "; ".join(leaks))

# 7. Skills name other skills, never a bare catalog number such as "see 08".
NUMBER_REF = re.compile(
    r"(?<![\w.:/#-])0[1-9](?![\w:/%-]|\.\d)"
    r"|\b(?:is|are|see|use|try|to)\s+1[0-8](?=[.,;)]|\s+(?:or|and)\b|\s*$)", re.M)
for skill, text in skill_text.items():
    hits = sorted({m.group(0) for m in NUMBER_REF.finditer(re.sub(r"\]\([^)]*\)", "]", text))})
    test("skill %s has no bare catalog numbers" % skill, not hits, "found: " + ", ".join(hits))


# 8. The pixel comparison tool, tested with PNG files built in memory.
def chunk(kind, body):
    return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body) & 0xFFFFFFFF)


def paeth(a, b, c):
    p = a + b - c
    pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
    return a if pa <= pb and pa <= pc else (b if pb <= pc else c)


def filtered(rows, bpp, filter_type):
    """Apply PNG filters. filter_type is 0 to 4, or "mixed" to cycle through all five."""
    out = bytearray()
    prev = bytes(len(rows[0]))
    for y, row in enumerate(rows):
        kind = y % 5 if filter_type == "mixed" else filter_type
        out.append(kind)
        for i, value in enumerate(row):
            left = row[i - bpp] if i >= bpp else 0
            up = prev[i]
            upper_left = prev[i - bpp] if i >= bpp else 0
            guess = (0, left, up, (left + up) >> 1, paeth(left, up, upper_left))[kind]
            out.append((value - guess) & 255)
        prev = row
    return bytes(out)


def png(rows, color_type=2, depth=8, filter_type=0, extra=(), parts=1, interlace=0, size=None, raw=None):
    bpp = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[color_type] * (depth // 8)
    width, height = size or (len(rows[0]) // bpp, len(rows))
    data = zlib.compress(filtered(rows, bpp, filter_type) if raw is None else raw)
    step = max(1, -(-len(data) // parts))
    body = b"".join(chunk(b"IDAT", data[i:i + step]) for i in range(0, len(data), step))
    header = struct.pack(">IIBBBBB", width, height, depth, color_type, 0, 0, interlace)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header)
            + b"".join(chunk(k, v) for k, v in extra) + body + chunk(b"IEND", b""))


def exif(orientation):
    return (b"eXIf", b"MM\x00\x2a\x00\x00\x00\x08\x00\x01" + struct.pack(">HHIHH", 274, 3, 1, orientation, 0)
            + b"\x00\x00\x00\x00")


W, H = 7, 6
BASE = [bytes((x * 37 + y * 91 + c * 53 + x * y * 7) % 256 for x in range(W) for c in range(3)) for y in range(H)]
GRAY = [bytes((x * 67 + y * 29 + x * y * 11) % 256 for x in range(W)) for y in range(H)]


def edit(rows, pixels):
    rows = [bytearray(r) for r in rows]
    for (x, y), (channel, amount) in pixels.items():
        rows[y][3 * x + channel] = (rows[y][3 * x + channel] + amount) % 256
    return [bytes(r) for r in rows]


def mask_rows(white=(), fill=0, soft=None):
    rows = [bytearray([fill]) * W for _ in range(H)]
    for x, y in white:
        rows[y][x] = 255
    if soft:
        rows[soft[1]][soft[0]] = 127
    return [bytes(r) for r in rows]


tool = None
try:
    spec = importlib.util.spec_from_file_location("compare_pixels", str(TOOL))
    tool = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tool)
except Exception as error:  # the tool is missing or does not import
    test("pixel tool loads", False, repr(error))

if tool:
    ORIGINAL = png(BASE)
    MASK = png(mask_rows(white=[(2, 2)]), color_type=0)

    def outcome(a, b, m):
        try:
            return tool.compare_bytes(a, b, m)
        except tool.CompareError as error:
            return "refused: %s" % error
        except Exception as error:  # a crash is a failure, not a refusal
            return "crashed: %r" % error

    def refuses(name, a, b, m):
        got = outcome(a, b, m)
        test("pixel tool refuses " + name, isinstance(got, str) and got.startswith("refused"), str(got))

    def accepts(name, a, b, m, want=None):
        got = outcome(a, b, m)
        want = want or {"protected": W * H - 1, "changed": 0, "bbox": None, "max_channel_delta": 0}
        test("pixel tool " + name, got == want, "got %s, wanted %s" % (got, want))

    # Every filter type decodes back to the same pixels, in RGB and in grayscale.
    for filter_type in (0, 1, 2, 3, 4, "mixed"):
        try:
            got_rgb = tool.decode(png(BASE, filter_type=filter_type)).rows
            got_gray = tool.decode(png(GRAY, color_type=0, filter_type=filter_type)).rows
        except Exception as error:
            got_rgb = got_gray = repr(error)
        test("pixel tool decodes filter type %s" % filter_type, got_rgb == BASE and got_gray == GRAY)

    accepts("passes identical images", ORIGINAL, png(BASE, filter_type=4), MASK)
    accepts("reads image data split over several chunks", png(BASE, parts=5), png(BASE, filter_type="mixed", parts=3), MASK)
    accepts("allows a change inside the mask", ORIGINAL, png(edit(BASE, {(2, 2): (1, 90)})), MASK)
    LEAK = png(edit(BASE, {(2, 2): (1, 90), (4, 3): (0, 1), (1, 1): (2, 7)}), filter_type=3)
    LEAK_RESULT = {"protected": W * H - 1, "changed": 2, "bbox": [1, 1, 5, 4], "max_channel_delta": 7}
    accepts("reports a leak outside the mask with its exact box", ORIGINAL, LEAK, MASK, LEAK_RESULT)
    accepts("counts a single changed pixel", ORIGINAL, png(edit(BASE, {(6, 5): (0, 255)})), MASK,
            {"protected": W * H - 1, "changed": 1, "bbox": [6, 5, 7, 6], "max_channel_delta": 1})
    accepts("accepts matching colour metadata and upright EXIF",
            png(BASE, extra=[(b"gAMA", struct.pack(">I", 45455)), exif(1)]),
            png(BASE, extra=[(b"gAMA", struct.pack(">I", 45455))]), MASK)

    refuses("a soft mask", ORIGINAL, ORIGINAL, png(mask_rows(white=[(2, 2)], soft=(0, 0)), color_type=0))
    refuses("an all-white mask", ORIGINAL, ORIGINAL, png(mask_rows(fill=255), color_type=0))
    refuses("an RGB mask", ORIGINAL, ORIGINAL, ORIGINAL)
    refuses("a grayscale image", png(GRAY, color_type=0), png(GRAY, color_type=0), MASK)
    refuses("an edit of another size", ORIGINAL, png([r[:-3] for r in BASE]), MASK)
    refuses("a mask of another size", ORIGINAL, ORIGINAL, png(mask_rows()[:-1], color_type=0))
    refuses("an alpha channel", ORIGINAL, png([bytes(4 * W)] * H, color_type=6), MASK)
    refuses("a transparency chunk", ORIGINAL, png(BASE, extra=[(b"tRNS", bytes(6))]), MASK)
    refuses("a palette image", ORIGINAL, png(GRAY, color_type=3, extra=[(b"PLTE", bytes(768))]), MASK)
    refuses("a 16-bit image", ORIGINAL, png([r + r for r in BASE], depth=16), MASK)
    refuses("an interlaced image", ORIGINAL, png(BASE, interlace=1), MASK)
    refuses("an animated image", ORIGINAL, png(BASE, extra=[(b"acTL", struct.pack(">II", 2, 0))]), MASK)
    refuses("a rotated image", ORIGINAL, png(BASE, extra=[exif(6)]), MASK)
    refuses("a rotated mask", ORIGINAL, ORIGINAL, png(mask_rows(), color_type=0, extra=[exif(3)]))
    profile = lambda body: (b"iCCP", b"icc\x00\x00" + zlib.compress(body))
    for kind, one, two in (("gAMA", (b"gAMA", struct.pack(">I", 45455)), (b"gAMA", struct.pack(">I", 100000))),
                           ("sRGB", (b"sRGB", b"\x00"), None),
                           ("cHRM", (b"cHRM", bytes(32)), (b"cHRM", bytes(31) + b"\x01")),
                           ("iCCP", profile(b"profile one"), profile(b"profile two"))):
        refuses("mismatched %s" % kind, png(BASE, extra=[one]), png(BASE, extra=[two] if two else []), MASK)
    # Byte -13 is the last byte of the image data chunk's checksum, so only the checksum test can catch it.
    refuses("a bad checksum", ORIGINAL, ORIGINAL[:-13] + bytes([ORIGINAL[-13] ^ 1]) + ORIGINAL[-12:], MASK)
    refuses("a file cut short", ORIGINAL, ORIGINAL[:len(ORIGINAL) // 2], MASK)
    refuses("a file with no end chunk", ORIGINAL, ORIGINAL[:-12], MASK)
    refuses("image data cut short", ORIGINAL, png(BASE, raw=filtered(BASE, 3, 0)[:-5]), MASK)
    refuses("more image data than the header allows", ORIGINAL, png(BASE, raw=filtered(BASE + BASE, 3, 0)), MASK)
    refuses("damaged image data", ORIGINAL,
            b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", b"not zlib data") + chunk(b"IEND", b""), MASK)
    refuses("an unknown filter type", ORIGINAL, png(BASE, raw=b"\x09" + filtered(BASE, 3, 0)[1:]), MASK)
    refuses("an oversized header", ORIGINAL, png(BASE, size=(100000, 100000)), MASK)
    refuses("a file that is not a PNG", ORIGINAL, b"GIF89a" + bytes(40), MASK)
    refuses("an empty file", ORIGINAL, b"", MASK)

    # The command line: exit codes, JSON on standard output, and no files written.
    with tempfile.TemporaryDirectory() as tmp:
        files = {"original.png": ORIGINAL, "same.png": png(BASE, filter_type=2), "leak.png": LEAK,
                 "mask.png": MASK, "short.png": ORIGINAL[:40]}
        for name, data in files.items():
            Path(tmp, name).write_bytes(data)

        def run(*names):
            done = subprocess.run([sys.executable, str(TOOL)] + [os.path.join(tmp, n) for n in names],
                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
            return done.returncode, done.stdout.strip(), done.stderr.strip()

        code, out, err = run("original.png", "same.png", "mask.png")
        test("command line exits 0 for no change", code == 0 and json.loads(out or "{}").get("changed") == 0, repr((code, out, err)))
        code, out, err = run("original.png", "leak.png", "mask.png")
        test("command line exits 1 for a leak", code == 1 and json.loads(out or "{}") == LEAK_RESULT, repr((code, out, err)))
        for label, names in (("a damaged file", ("original.png", "short.png", "mask.png")),
                             ("a missing file", ("original.png", "absent.png", "mask.png")),
                             ("too few files", ("original.png", "same.png"))):
            code, out, err = run(*names)
            test("command line exits 2 for " + label, code == 2 and not out and err and "Traceback" not in err,
                 repr((code, out, err)))
        test("command line writes no files", sorted(os.listdir(tmp)) == sorted(files), str(os.listdir(tmp)))

failed = [r for r in results if not r[1]]
for name, ok, detail in results:
    print(("PASS " if ok else "FAIL ") + name + ("" if ok or not detail else "\n     " + detail))
print("\n%d/%d passed" % (len(results) - len(failed), len(results)))
sys.exit(1 if failed else 0)
