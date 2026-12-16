"""Logos for the Journey intro card, readable on the dark site.

The marks keep their own colours; only each logo's lettering, drawn dark for
white paper, is turned to cream (the site's --text) so it can be read. The EU
emblem is the official NEG version (white lettering, for dark backgrounds) from
the EU download centre's co-funded_en.zip (horizontal/RGB/PNG); its lettering
is warmed from white to cream, and the flag is untouched.

Reads the originals in ../app/src/assets/logos/, writes ../app/src/assets/logos/web/.

Usage: uv run python logos.py
"""
import re
from pathlib import Path
from PIL import Image

LOGOS = Path(__file__).parent / "../app/src/assets/logos"
OUT = LOGOS / "web"
CREAM = (0xF2, 0xEF, 0xE6)  # --text in app/src/styles/tokens.css
SCALE = 3  # pixels per CSS pixel, for sharp logos on high-density screens
REM = 16


def save(im: Image.Image, name: str, css_height_rem: float):
    im = im.crop(im.getbbox())
    h = round(css_height_rem * REM * SCALE)
    im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    im.save(OUT / name, optimize=True)
    print(f"{name}: {im.width}x{im.height}, {(OUT / name).stat().st_size // 1024} kB")


def cream_lettering(src: str, name: str, css_height_rem: float, is_lettering):
    """Pixels where is_lettering(x, y) become cream, keeping their alpha (and so
    their anti-aliasing); every other pixel keeps its colour."""
    im = Image.open(LOGOS / src).convert("RGBA")
    w = im.width
    im.putdata(
        [
            (*CREAM, p[3]) if is_lettering(i % w, i // w) else p
            for i, p in enumerate(im.get_flattened_data())
        ]
    )
    save(im, name, css_height_rem)


def cde_horizontal(src: str, name: str, css_height_rem: float):
    """The stacked CDE logo re-set side by side, as in the programme's horizontal
    version (cde_titelbild.jpg, too small and on white to use directly): the wordmark
    is 0.55 of the mark's height, centred on it, 0.19 of its height to the right.
    The wordmark keeps its native size and the mark is scaled to it, so nothing is
    enlarged. The mark keeps its colours; the lettering becomes cream."""
    im = Image.open(LOGOS / src).convert("RGBA")
    mark = im.crop((0, 0, im.width, 900))  # ink ends at row 845, the wordmark starts at 969
    mark = mark.crop(mark.getbbox())
    text = im.crop((0, 900, im.width, im.height))
    text = text.crop(text.getbbox())
    text.putdata([(*CREAM, a) for _, _, _, a in text.get_flattened_data()])
    m = round(text.height / 0.551)
    mark = mark.resize((round(mark.width * m / mark.height), m), Image.LANCZOS)
    gap = round(0.194 * m)
    out = Image.new("RGBA", (mark.width + gap + text.width, m), (0, 0, 0, 0))
    out.alpha_composite(mark, (0, 0))
    out.alpha_composite(text, (mark.width + gap, (m - text.height) // 2))
    save(out, name, css_height_rem)


def eu_emblem(src: str, name: str, css_height_rem: float):
    im = Image.open(LOGOS / src).convert("RGBA")
    # The lettering is the only white; the flag is blue and yellow
    im.putdata(
        [(*CREAM, a) if min(r, g, b) > 200 else (r, g, b, a) for r, g, b, a in im.get_flattened_data()]
    )
    save(im, name, css_height_rem)


def ubs(src: str, name: str):
    """Turn the "Université Bretagne Sud" lettering cream and crop the page's padding.

    The lettering is the #174f81 paths in the band above the mark (their transform's
    y offset is under 320); the colon's two dots share that navy lower down and keep it.
    The crop was measured once from a 1:1 render of the original page (artwork at
    x 140-983, y 171-624 of the 1122.52 x 793.71 viewBox), with 2 units of margin.
    """
    svg = (LOGOS / src).read_text(encoding="utf-8")
    recoloured = 0

    def path(m: re.Match) -> str:
        nonlocal recoloured
        tag = m.group(0)
        ty = re.search(r'transform="matrix\([^)]*,([-\d.]+)\)"', tag)
        if "fill:#174f81" in tag and ty and float(ty.group(1)) < 320:
            recoloured += 1
            return tag.replace("fill:#174f81", "fill:#f2efe6")
        return tag

    svg = re.sub(r"<path\b[^>]*>", path, svg)
    assert recoloured == 22, f"expected 22 lettering paths, recoloured {recoloured}"
    x, y, w, h = 138, 169, 847, 457
    svg, n = re.subn(
        r'width="[^"]*" height="[^"]*" viewBox="[^"]*"',
        f'width="{w}" height="{h}" viewBox="{x} {y} {w} {h}"',
        svg,
        count=1,
    )
    assert n == 1, "UBS svg header changed"
    (OUT / name).write_text(svg, encoding="utf-8")
    print(f"{name}: {(OUT / name).stat().st_size // 1024} kB")


OUT.mkdir(exist_ok=True)
cde_horizontal("CMIDE-logoCMYK.png", "cde.png", 1.6)
# Wordmark right of the green arch: ink starts again at column 341 of 1280
cream_lettering("Universität_Salzburg_-_Logo.svg.webp", "plus.png", 1.6, lambda x, y: x >= 333)
ubs("University_of_Southern_Brittany_(logo).svg", "ubs.svg")
eu_emblem("EN_Co-fundedbytheEU_RGB_NEG.png", "eu-cofunded.png", 1.6)
