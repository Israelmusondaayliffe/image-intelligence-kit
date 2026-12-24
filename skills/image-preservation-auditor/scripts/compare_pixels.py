#!/usr/bin/env python3
"""Count the pixels an edit changed outside the area it was allowed to change.

Usage: python3 compare_pixels.py original.png edited.png mask.png

The original and the edit must be aligned, opaque, 8-bit RGB PNG files of the
same size. The mask must be an 8-bit grayscale PNG of that size. White (255)
marks pixels the edit may change. Black (0) marks protected pixels. Any other
mask value is refused.

Prints one line of JSON:
  protected          number of protected pixels
  changed            protected pixels whose RGB values differ
  bbox               [left, top, right, bottom] around the changed pixels,
                     right and bottom exclusive, or null when nothing changed
  max_channel_delta  largest difference in one channel of a protected pixel

Exit 0: nothing changed outside the mask. Exit 1: something changed.
Exit 2: the files cannot be compared, with the reason on standard error.

Standard library only, Python 3.9 or later. It reads the three files and
writes none. It does not align images, judge quality or say who made an image.
"""
import json
import os
import struct
import sys
import zlib

SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_PIXELS = 32_000_000          # about 96 MB of decoded RGB per image
MAX_FILE_BYTES = 512 * 1024 * 1024
MAX_PROFILE_BYTES = 16 * 1024 * 1024
COLOR_CHUNKS = (b"iCCP", b"gAMA", b"sRGB", b"cHRM")
KNOWN_CRITICAL = (b"IHDR", b"PLTE", b"IDAT", b"IEND")


class CompareError(Exception):
    """The input cannot be compared."""


class Png:
    def __init__(self, width, height, color_type, rows, color):
        self.width = width
        self.height = height
        self.color_type = color_type
        self.rows = rows      # one bytes object per scanline, filters removed
        self.color = color    # colour metadata by chunk name


def _exif_orientation(data, label):
    try:
        if data[:2] == b"II":
            order = "<"
        elif data[:2] == b"MM":
            order = ">"
        else:
            raise CompareError("%s: EXIF data is unreadable." % label)
        if struct.unpack_from(order + "H", data, 2)[0] != 42:
            raise CompareError("%s: EXIF data is unreadable." % label)
        offset = struct.unpack_from(order + "I", data, 4)[0]
        count = struct.unpack_from(order + "H", data, offset)[0]
        for i in range(count):
            entry = offset + 2 + 12 * i
            tag = struct.unpack_from(order + "H", data, entry)[0]
            if tag == 274:
                return struct.unpack_from(order + "H", data, entry + 8)[0]
    except struct.error:
        raise CompareError("%s: EXIF data is unreadable." % label)
    return 1


def _profile(data, label):
    """Return the decompressed ICC profile, so two encodings of one profile match."""
    end = data.find(b"\x00")
    if end < 0 or len(data) < end + 2 or data[end + 1] != 0:
        raise CompareError("%s: the colour profile is unreadable." % label)
    try:
        inflater = zlib.decompressobj()
        profile = inflater.decompress(data[end + 2:], MAX_PROFILE_BYTES + 1)
    except zlib.error:
        raise CompareError("%s: the colour profile is unreadable." % label)
    if len(profile) > MAX_PROFILE_BYTES or not inflater.eof:
        raise CompareError("%s: the colour profile is unreadable or too large." % label)
    return profile


def _paeth(a, b, c):
    p = a + b - c
    pa = abs(p - a)
    pb = abs(p - b)
    pc = abs(p - c)
    if pa <= pb and pa <= pc:
        return a
    if pb <= pc:
        return b
    return c


def _unfilter(raw, height, stride, bpp, label):
    rows = []
    prev = bytes(stride)
    pos = 0
    for _ in range(height):
        kind = raw[pos]
        line = raw[pos + 1:pos + 1 + stride]
        pos += 1 + stride
        if kind == 0:
            cur = bytes(line)
        elif kind == 1:
            cur = bytearray(line)
            for i in range(bpp, stride):
                cur[i] = (cur[i] + cur[i - bpp]) & 255
        elif kind == 2:
            cur = bytes([(x + y) & 255 for x, y in zip(line, prev)])
        elif kind == 3:
            cur = bytearray(line)
            for i in range(stride):
                left = cur[i - bpp] if i >= bpp else 0
                cur[i] = (cur[i] + ((left + prev[i]) >> 1)) & 255
        elif kind == 4:
            cur = bytearray(line)
            for i in range(stride):
                if i >= bpp:
                    left = cur[i - bpp]
                    upper_left = prev[i - bpp]
                else:
                    left = upper_left = 0
                cur[i] = (cur[i] + _paeth(left, prev[i], upper_left)) & 255
        else:
            raise CompareError("%s: unknown PNG filter type %d. The file is damaged." % (label, kind))
        prev = bytes(cur)
        rows.append(prev)
    return rows


def decode(data, label="file"):
    """Decode PNG bytes into rows. Raise CompareError for anything not comparable."""
    if data[:8] != SIGNATURE:
        raise CompareError("%s: not a PNG file." % label)
    pos = 8
    header = None
    idat = []
    color = {}
    ended = False
    while pos < len(data):
        if pos + 8 > len(data):
            raise CompareError("%s: the file is cut short." % label)
        length, kind = struct.unpack_from(">I4s", data, pos)
        body = data[pos + 8:pos + 8 + length]
        crc = data[pos + 8 + length:pos + 12 + length]
        if len(body) != length or len(crc) != 4:
            raise CompareError("%s: the file is cut short." % label)
        if zlib.crc32(kind + body) & 0xFFFFFFFF != struct.unpack(">I", crc)[0]:
            raise CompareError("%s: checksum error in the %s chunk. The file is damaged."
                               % (label, kind.decode("latin-1")))
        pos += 12 + length
        if header is None:
            if kind != b"IHDR" or length != 13:
                raise CompareError("%s: the PNG header is missing." % label)
            header = struct.unpack(">IIBBBBB", body)
            continue
        if kind == b"IHDR":
            raise CompareError("%s: the PNG has two headers." % label)
        if kind == b"IDAT":
            idat.append(body)
        elif kind == b"IEND":
            ended = True
            break
        elif kind == b"acTL":
            raise CompareError("%s: animated PNG. Use a single frame." % label)
        elif kind == b"tRNS":
            raise CompareError("%s: the PNG has transparency. Use an opaque file." % label)
        elif kind == b"eXIf":
            if _exif_orientation(body, label) != 1:
                raise CompareError("%s: EXIF says the image is rotated or flipped. "
                                   "Save it upright without that tag first." % label)
        elif kind == b"iCCP":
            color[kind] = _profile(body, label)
        elif kind in COLOR_CHUNKS:
            color[kind] = body
        elif kind not in KNOWN_CRITICAL and not kind[0] & 0x20:
            raise CompareError("%s: unsupported PNG chunk %s." % (label, kind.decode("latin-1")))
    if header is None:
        raise CompareError("%s: the PNG header is missing." % label)
    if not ended:
        raise CompareError("%s: the file is cut short." % label)

    width, height, depth, color_type, compression, filtering, interlace = header
    if width == 0 or height == 0:
        raise CompareError("%s: the image has no pixels." % label)
    if compression != 0 or filtering != 0:
        raise CompareError("%s: unsupported PNG compression or filter method." % label)
    if interlace != 0:
        raise CompareError("%s: interlaced PNG. Save it without interlacing." % label)
    if color_type in (4, 6):
        raise CompareError("%s: the PNG has an alpha channel. Use an opaque file." % label)
    if color_type == 3:
        raise CompareError("%s: palette PNG. Save it as 8-bit RGB." % label)
    if color_type not in (0, 2):
        raise CompareError("%s: unknown PNG colour type." % label)
    if depth != 8:
        raise CompareError("%s: %d-bit PNG. Use 8 bits per channel." % (label, depth))
    if width * height > MAX_PIXELS:
        raise CompareError("%s: %d by %d pixels is over the limit of %d pixels."
                           % (label, width, height, MAX_PIXELS))
    if not idat:
        raise CompareError("%s: the PNG has no image data." % label)

    bpp = 3 if color_type == 2 else 1
    stride = width * bpp
    expected = height * (stride + 1)
    try:
        inflater = zlib.decompressobj()
        raw = inflater.decompress(b"".join(idat), expected + 1)
    except zlib.error:
        raise CompareError("%s: the image data is damaged." % label)
    if len(raw) > expected:
        raise CompareError("%s: more image data than the header allows." % label)
    if len(raw) < expected or not inflater.eof:
        raise CompareError("%s: the image data is cut short." % label)
    return Png(width, height, color_type, _unfilter(raw, height, stride, bpp, label), color)


def compare(original, edited, mask):
    """Compare three decoded Png objects. Return the result dict."""
    if (original.width, original.height) != (edited.width, edited.height):
        raise CompareError("The original is %d by %d and the edit is %d by %d. "
                           "Sizes must match. Do not resize for an exact check."
                           % (original.width, original.height, edited.width, edited.height))
    if (mask.width, mask.height) != (original.width, original.height):
        raise CompareError("The mask is %d by %d and the images are %d by %d. Sizes must match."
                           % (mask.width, mask.height, original.width, original.height))
    if original.color_type != 2 or edited.color_type != 2:
        raise CompareError("The original and the edit must be 8-bit RGB, not grayscale.")
    if mask.color_type != 0:
        raise CompareError("The mask must be 8-bit grayscale, not RGB.")
    for name in COLOR_CHUNKS:
        if original.color.get(name) != edited.color.get(name):
            raise CompareError("Colour metadata differs between the original and the edit (%s). "
                               "Equal numbers would not mean equal colours." % name.decode("ascii"))

    width = original.width
    protected = changed = max_delta = 0
    left = top = right = bottom = None
    for y in range(original.height):
        m = mask.rows[y]
        if m.translate(None, b"\x00\xff"):
            raise CompareError("The mask has values other than 0 and 255. "
                               "Use pure black for protected and pure white for allowed.")
        zeros = m.count(0)
        protected += zeros
        a = original.rows[y]
        b = edited.rows[y]
        if not zeros or a == b:
            continue
        for x in range(width):
            if m[x]:
                continue
            i = 3 * x
            if a[i:i + 3] == b[i:i + 3]:
                continue
            delta = max(abs(a[i] - b[i]), abs(a[i + 1] - b[i + 1]), abs(a[i + 2] - b[i + 2]))
            changed += 1
            max_delta = max(max_delta, delta)
            if top is None:
                top = y
                left = right = x
            bottom = y
            left = min(left, x)
            right = max(right, x)
    if not protected:
        raise CompareError("The mask is all white, so no area is protected and there is nothing to check.")
    bbox = None if top is None else [left, top, right + 1, bottom + 1]
    return {"protected": protected, "changed": changed, "bbox": bbox, "max_channel_delta": max_delta}


def compare_bytes(original, edited, mask):
    """Compare three PNG files given as bytes."""
    return compare(decode(original, "original"), decode(edited, "edit"), decode(mask, "mask"))


def _read(path, label):
    try:
        if os.path.getsize(path) > MAX_FILE_BYTES:
            raise CompareError("%s: the file is over %d MB." % (label, MAX_FILE_BYTES // (1024 * 1024)))
        with open(path, "rb") as handle:
            return handle.read()
    except OSError as error:
        raise CompareError("%s: cannot read %s (%s)." % (label, path, error.strerror or error))


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if args in (["-h"], ["--help"]):
        print(__doc__.strip())
        return 0
    if len(args) != 3:
        sys.stderr.write("Usage: compare_pixels.py original.png edited.png mask.png\n")
        return 2
    try:
        images = [decode(_read(path, label), label)
                  for path, label in zip(args, ("original", "edit", "mask"))]
        result = compare(*images)
    except CompareError as error:
        sys.stderr.write("Cannot compare. %s\n" % error)
        return 2
    except MemoryError:
        sys.stderr.write("Cannot compare. The images are too large for this machine's memory.\n")
        return 2
    print(json.dumps(result))
    return 1 if result["changed"] else 0


if __name__ == "__main__":
    sys.exit(main())
