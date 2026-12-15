"""Render the static-table comparison as SVG. Run from the repository root."""

import json
import sys
from fractions import Fraction as Q
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from backend.calibration.fields import PACKET, fields, subtract, evaluate
from backend.calibration.geometry import GRID, weights, fit
from backend.calibration.challenge import WIDE

INK = "#122f42"
GREY = "#405b6c"
PALETTE = ("#edf6f6", "#c8e7e4", "#90cdc8", "#4caea9", "#187f86", "#155c6e", "#103b53")
COLUMNS, ROWS = 96, 48


def text(x, y, s, size=17, color=INK, weight=400, anchor="start"):
    print(
        f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(s)}</text>'
    )


def panel(x0, points, field, caption, maximum):
    text(x0, 138, caption, 21, weight=600)
    text(x0 + 480, 138, f"{maximum:.5f} px", 21, weight=600, anchor="end")
    q = fit(weights(points, 2), tuple(evaluate(field, p) for p in points))
    difference = subtract(field, q)
    if abs(evaluate(difference, (Q(1), Q(0)))) > Q(str(maximum)):
        raise ValueError("Incorrect corner or comparison")
    tiles = [[] for _ in PALETTE]
    for i in range(COLUMNS):
        for j in range(ROWS):
            p = Q(2 * i + 1, 2 * COLUMNS), 1 - Q(2 * j + 1, 2 * ROWS)
            k = abs(evaluate(difference, p)) // Q(4, 1000)
            tiles[k].append(f"M{i * 5} {j * 5}h5v5h-5z")
    print(f'<g transform="translate({x0} 157)">')
    for color, paths in zip(PALETTE, tiles):
        print(
            f'<path fill="{color}" shape-rendering="crispEdges" d="{"".join(paths)}"/>'
        )
    print('<rect width="480" height="240" fill="none" stroke="#78939e"/>')
    for u, v in points:
        x, y = float(480 * u), float(240 * (1 - v))
        print(
            f'<circle cx="{x}" cy="{y}" r="6" fill="#ce541f" stroke="white" stroke-width="2"/>'
        )
    print('<path d="M462 240H480V222" stroke="#e59631" stroke-width="4" fill="none"/>')
    print("</g>")


def draw():
    first = json.loads((PACKET / "results.json").read_bytes())["fit_families"]
    next_result = json.loads((PACKET / "challenge.json").read_bytes())["wider_grid"][
        "full"
    ]
    p = fields()[0]["2X"]
    original = float(
        first["quadratic"]["finite_references"]["full"]["component_max_px"][1]
    )
    floor = float(first["affine"]["full_information"]["best_component_max_px"][0])
    wide = float(next_result["quadratic"]["component_max_px"][1])
    print("""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 706" width="1080" height="706" role="img" aria-labelledby="title desc">
<title id="title">Reference spacing changes the worst calibration error</title>
<desc id="desc">Two maps of the absolute error in the chip 2 X coordinate for simulated quadratic fits to Hubble calibration tables. Moving nine points closer to the edges reduces the worst discrepancy below the certified limit of any affine fit. These are fitted models, not exposures.</desc>
<rect width="1080" height="706" fill="#fcfdfd"/>
<g font-family="Arial, Helvetica, sans-serif">""")
    text(
        40, 47, "Reference spacing changes the worst calibration error", 31, weight=700
    )
    text(
        40,
        83,
        "Hubble ACS/WFC    ·    Chip 2, X coordinate    ·    Quadratic fit to nine simulated reference readings",
        19,
        GREY,
    )
    panel(40, GRID, p, "Original spacing", original)
    panel(560, WIDE, p, "Wider spacing", wide)
    print('<circle cx="48" cy="431" r="6" fill="#ce541f"/>')
    text(64, 437, "Reference", 16)
    print('<path d="M180 436h11v-11" stroke="#e59631" stroke-width="4" fill="none"/>')
    text(204, 437, "Peak", 16)
    text(334, 437, "Absolute difference (px)", 16)
    for i, color in enumerate(PALETTE):
        print(
            f'<rect x="{548 + i * 67}" y="421" width="67" height="15" fill="{color}"/>'
        )
    for i in range(len(PALETTE) + 1):
        text(548 + i * 67, 457, f"{i * 0.004:.3f}", 14, GREY, anchor="middle")
    print('<path d="M40 483H1040" stroke="#c6d4d9"/>')
    text(40, 519, "Maximum over both chips and both coordinates", 22, weight=600)

    def location(v):
        return 40 + v / 0.03 * 1000

    for v, label, color in (
        (wide, "Wider fit", "#087568"),
        (floor, "Best affine limit", "#344e65"),
        (original, "Original fit", "#a94926"),
    ):
        x = round(location(v), 2)
        print(f'<path d="M{x} 568v26" stroke="{color}" stroke-width="3"/>')
        text(x, 556, label, 16, color, 600, "middle")
    print('<path d="M40 581H1040" stroke="#738d9a" stroke-width="2"/>')
    for v, color in ((wide, "#087568"), (floor, "#344e65"), (original, "#a94926")):
        print(f'<circle cx="{location(v):.2f}" cy="581" r="6" fill="{color}"/>')
    for i in range(7):
        x = round(location(0.005 * i), 2)
        text(x, 621, f"{i * 0.005:.3f}", 15, GREY, anchor="middle")
    text(
        40,
        658,
        f"No affine correction can reduce this model discrepancy below {floor:.6f} nominal pixels.",
        18,
        weight=600,
    )
    text(
        40,
        685,
        "Maps sample the field. The bounds cover the continuous detector. No science images were scored.",
        16,
        GREY,
    )
    print("</g></svg>")


if __name__ == "__main__":
    draw()
