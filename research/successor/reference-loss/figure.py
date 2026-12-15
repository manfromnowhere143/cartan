"""Show two compatible calibrations on an exact synthetic record."""

import sys
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from backend.reference_loss.interval import recover

INK = "#102f42"
MUTED = "#445f6b"
BLUE = "#126879"
RUST = "#a0411e"
GRID = "#c9d9dd"


def text(x, y, value, size=18, color=INK, weight=400, anchor="start"):
    print(
        f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}">{escape(value)}</text>'
    )


def segment(x, y, u, v, color=GRID, width=1, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    print(
        f'<path d="M{x} {y} L{u} {v}" stroke="{color}" stroke-width="{width}"{extra}/>'
    )


def circle(x, y, r, fill, color):
    print(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="2.5"/>'
    )


def draw():
    points = tuple(product((Q(0), Q(1, 2), Q(1)), repeat=2))
    reports = [None] + [9] * 7 + [1]
    interval = recover(
        points, reports, (Q(1, 4), Q(1, 2)), degree=2, epsilon=0, unreliable=1
    )
    if (interval.low, interval.high) != (9, 12):
        raise ValueError("example changed")
    print("""<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="668" viewBox="0 0 1120 668" role="img" aria-labelledby="title desc">
<title id="title">One record admits two different calibrations</title>
<desc id="desc">Synthetic unit square with the lower left report missing, one at the upper right and seven nines. If the upper right reading is faulty, a constant nine fits. If the centre is faulty, a quadratic fits and predicts twelve instead of nine at the target.</desc>
<rect width="1120" height="668" fill="#fcfdfd"/>
<g font-family="Arial, Helvetica, sans-serif">""")
    text(42, 52, "One record admits two different calibrations", 32, weight=700)
    text(
        42,
        88,
        "Synthetic example   ·   One missing report   ·   One unknown faulty report   ·   All other readings exact",
        19,
        MUTED,
    )
    segment(42, 113, 1078, 113)
    text(42, 157, "Eight available readings", 22, weight=700)
    text(482, 157, "Two predictions along the middle row", 22, weight=700)
    for t in (0, 1, 2):
        segment(85, 215 + 130 * t, 345, 215 + 130 * t)
        segment(85 + 130 * t, 215, 85 + 130 * t, 475)
    segment(56, 345, 374, 345, "#8caaaf", 2, "5 5")
    for (x, y), v in zip(points, reports, strict=True):
        px, py = 85 + int(x * 260), 475 - int(y * 260)
        if v is None:
            circle(px, py, 21, "#eef3f4", "#879ca3")
            segment(px - 6, py - 6, px + 6, py + 6, MUTED, 2)
            segment(px + 6, py - 6, px - 6, py + 6, MUTED, 2)
        else:
            col = BLUE if (x, y) == (1, 1) else RUST if x == y else INK
            circle(px, py, 20, "#fcfdfd", col)
            text(px, py + 7, str(v), 21, col, 700, "middle")
    print(f'<path d="M150 337l8 8-8 8-8-8z" fill="{INK}"/>')
    text(150, 323, "Target", 16, INK, 600, "middle")
    text(85, 521, "Missing", 16, MUTED, 500, "middle")
    text(344, 521, "x = 1", 16, MUTED, 500, "middle")
    x0, x1 = 526, 1054
    at = x0 + (x1 - x0) // 4
    y0 = 467
    for v in (9, 10, 11, 12, 13):
        y = y0 - (v - 9) * 59
        segment(x0, y, x1, y)
        text(x0 - 15, y + 6, str(v), 17, MUTED, 400, "end")
    segment(at, 205, at, y0 + 5, MUTED, 1.5, "5 6")
    for i in range(5):
        text(
            x0 + 132 * i,
            502,
            ("0", "0.25", "0.5", "0.75", "1")[i],
            17,
            INK if i == 1 else MUTED,
            600 if i == 1 else 400,
            "middle",
        )
    text(at, 201, "Target", 16, INK, 600, "middle")
    # 9 + 16x(1−x) is a quadratic Bézier segment with control ordinate 17.
    print(
        f'<path d="M{x0} {y0} Q790 {y0 - 8 * 59} {x1} {y0}" stroke="{RUST}" stroke-width="4" fill="none"/>'
    )
    segment(x0, y0, x1, y0, BLUE, 4)
    circle(at, y0, 6, "white", BLUE)
    circle(at, y0 - 177, 6, "white", RUST)
    text(at - 11, y0 - 183, "12", 20, RUST, 700, "end")
    text(at + 13, y0 - 10, "9", 20, BLUE, 700)
    text(790, 210, "Centre faulty", 17, RUST, 600, "middle")
    text(1002, 448, "Upper right faulty", 17, BLUE, 600, "end")
    segment(42, 551, 1078, 551)
    text(
        42,
        594,
        "The best correction is 10.5. The worst error is still 1.5.",
        24,
        weight=700,
    )
    text(
        42,
        632,
        "The same readings support both fields. Repeating the same fault need not resolve the difference.",
        19,
        MUTED,
    )
    print("</g></svg>")


if __name__ == "__main__":
    draw()
