"""Penguin sightings GIF for the Conger Ice Shelf page.

Crops screenshots of the GEE app (one per sighting, in date order) to the map,
labels each with its date, and writes a looping GIF.

Usage: uv run python penguin_gif.py <screenshots dir> <out.gif> <first-frame.png>
"""
import sys, glob
from PIL import Image, ImageDraw, ImageFont
src, out = sys.argv[1], sys.argv[2]
dates = ["2019-10-03", "2020-10-10", "2021-10-15", "2022-10-07", "2024-10-06", "2026-09-16"]
files = sorted(glob.glob(src + "/*.png"))
assert len(files) == len(dates)
box = (620, 170, 2878, 1334)  # map only: no side panel or map buttons
width = 1100
font = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 40)
frames = []
for f, d in zip(files, dates):
    im = Image.open(f).convert("RGB").crop(box)
    im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    dr = ImageDraw.Draw(im)
    x, y = 24, 22
    l, t, r, b = dr.textbbox((x, y), d, font=font)
    dr.rounded_rectangle((l - 14, t - 10, r + 14, b + 10), radius=8, fill="white")
    dr.text((x, y), d, font=font, fill="#1a1a1a")
    frames.append(im.quantize(colors=256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE))
frames[0].save(out, save_all=True, append_images=frames[1:], duration=1600, loop=0, optimize=True)
frames[0].convert("RGB").save(sys.argv[3])
print(frames[0].size)
