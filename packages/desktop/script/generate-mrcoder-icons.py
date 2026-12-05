#!/usr/bin/env python3
"""Generate MrCoder desktop installer icons from the supplied vector mark."""
from pathlib import Path
import io
import re
import struct
import xml.etree.ElementTree as ET

from PIL import Image, ImageDraw

DESKTOP = Path(__file__).resolve().parents[1]
SOURCE = DESKTOP / "branding" / "mrcoder.svg"
DEST = DESKTOP / "resources" / "icons"
SUPERSAMPLE = 2
SIZE = 512

def parse_polygons(svg_path):
    root = ET.parse(svg_path).getroot()
    polygons = []
    for element in root.iter():
        if element.tag.endswith("path"):
            values = [float(value) for value in re.findall(r"-?\d+(?:\.\d+)?", element.attrib["d"])]
            points = list(zip(values[0::2], values[1::2]))
            if len(points) >= 3:
                polygons.append(points)
    if not polygons:
        raise RuntimeError("No logo paths found in mrcoder.svg")
    return polygons

def render_mark():
    high = SIZE * SUPERSAMPLE
    mask = Image.new("L", (high, high), 0)
    draw = ImageDraw.Draw(mask)
    scale = (SIZE - 48) / 440
    offset_x = 24
    offset_y = (SIZE - 434 * scale) / 2
    for polygon in parse_polygons(SOURCE):
        points = [((x * scale + offset_x) * SUPERSAMPLE,
                   (y * scale + offset_y) * SUPERSAMPLE) for x, y in polygon]
        draw.polygon(points, fill=255)

    # Teal -> electric blue -> violet diagonal gradient, clipped to the mark.
    stops = [(0.0, (34, 183, 213)), (0.48, (38, 143, 226)), (1.0, (91, 44, 199))]
    pixels = []
    denom = max(1, 2 * (high - 1))
    for y in range(high):
        row = []
        for x in range(high):
            t = (x + y) / denom
            if t <= stops[1][0]:
                left, right = stops[0], stops[1]
            else:
                left, right = stops[1], stops[2]
            f = (t - left[0]) / (right[0] - left[0])
            row.append(tuple(round(a + (b - a) * f) for a, b in zip(left[1], right[1])) + (255,))
        pixels.extend(row)
    gradient = Image.new("RGBA", (high, high))
    gradient.putdata(pixels)
    gradient.putalpha(mask)
    return gradient.resize((SIZE, SIZE), Image.Resampling.LANCZOS)

def png_bytes(image):
    buffer = io.BytesIO()
    image.save(buffer, format="PNG", optimize=True)
    return buffer.getvalue()

def write_ico(image):
    png = png_bytes(image.resize((256, 256), Image.Resampling.LANCZOS))
    # One PNG-compressed 256px ICO entry (supported by Windows Vista and later).
    header = struct.pack("<HHH", 0, 1, 1)
    entry = struct.pack("<BBBBHHII", 0, 0, 0, 0, 1, 32, len(png), 22)
    (DEST / "icon.ico").write_bytes(header + entry + png)

def write_icns(image):
    chunks = []
    for chunk_type, size in [("icp4", 16), ("icp5", 32), ("icp6", 64),
                             ("ic07", 128), ("ic08", 256), ("ic09", 512)]:
        data = png_bytes(image.resize((size, size), Image.Resampling.LANCZOS))
        chunks.append(chunk_type.encode("ascii") + struct.pack(">I", len(data) + 8) + data)
    payload = b"".join(chunks)
    (DEST / "icon.icns").write_bytes(b"icns" + struct.pack(">I", len(payload) + 8) + payload)

def main():
    DEST.mkdir(parents=True, exist_ok=True)
    image = render_mark()
    for size, filename in [(32, "32x32.png"), (64, "64x64.png"),
                           (128, "128x128.png"), (256, "128x128@2x.png"),
                           (256, "256x256.png"), (512, "512x512.png"),
                           (512, "icon.png"), (512, "dock.png")]:
        image.resize((size, size), Image.Resampling.LANCZOS).save(DEST / filename, optimize=True)
    write_ico(image)
    write_icns(image)
    print("Generated MrCoder Windows, macOS and Linux installer icons.")

if __name__ == "__main__":
    main()
