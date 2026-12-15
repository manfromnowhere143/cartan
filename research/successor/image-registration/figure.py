"""Draw the comparison from the retained computation. Writes SVG to stdout."""

import json
from math import log10
from pathlib import Path
from xml.sax.saxutils import escape

LEFT, RIGHT = 236, 1060
INK, SECONDARY = "#142f43", "#3e596e"
LOCAL, SHARED = "#087868", "#a04b26"


def position(ratio_mm):
    if not 1 <= ratio_mm <= 10_000:
        raise ValueError("Crossover outside the displayed logarithmic axis")
    return LEFT + (RIGHT - LEFT) * log10(ratio_mm) / 4


def text(x, y, line, size=17, anchor="start", color=INK, weight=400):
    print(
        f'<text x="{x:.2f}" y="{y}" font-size="{size}" font-weight="{weight}" '
        f'text-anchor="{anchor}" fill="{color}">{escape(line)}</text>'
    )


def bar(x, y, end, color):
    print(
        f'<rect x="{x:.2f}" y="{y}" width="{end - x:.2f}" height="18" fill="{color}"/>'
    )


def draw(data):
    if data["schema"] != "cartan.registration.v1":
        raise ValueError("Unrecognized registration result")
    print("""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 564"
width="1120" height="564" role="img" aria-labelledby="title desc">
<title id="title">When does shared support give smaller image error?</title>
<desc id="desc">At equal bulk mass compare four local supports with one shared
support. Read each row from local on the left to shared on the right. The shaded
interval changes winner with mass. The accompanying table lists the boundaries.</desc>
<defs><pattern id="hatch" width="7" height="7" patternUnits="userSpaceOnUse">
<rect width="7" height="7" fill="#e4ebf1"/>
<path d="M-1 1L1 -1M0 7L7 0M6 8L8 6" stroke="#718ba1" stroke-width="1.5"/>
</pattern></defs>
<rect width="1120" height="564" fill="#f9fbfc"/>
<g font-family="Arial, Helvetica, sans-serif">""")
    text(36, 46, "When does shared support give smaller image error?", 30, weight=700)
    text(
        36,
        80,
        "Each comparison counts four local supports and shunts against one shared support and shunt.",
        19,
        color=SECONDARY,
    )
    for x, color, key in (
        (36, LOCAL, "Local gives smaller error"),
        (389, "url(#hatch)", "Choice depends on mass"),
        (750, SHARED, "Shared gives smaller error"),
    ):
        bar(x, 108, x + 28, color)
        text(x + 40, 123, key, 18, weight=600)
    for tick in (1, 10, 100, 1000, 10000):
        x = position(tick)
        print(
            f'<path d="M{x:.2f} 205V305 M{x:.2f} 375V472" stroke="#bbcbd6" stroke-dasharray="4 4"/>'
        )
        text(x, 497, f"{tick:,}", 18, "middle")
    text(36, 169, "Uniform 2 mm walls", 19, weight=700)
    text(36, 339, "Walls resized", 19, weight=700)
    text(LEFT + 13, 169, "Equal mass at the original shared section", color=SECONDARY)
    text(
        LEFT + 13,
        339,
        "Equal mass from the handling limit to the original shared section",
        color=SECONDARY,
    )
    fixed = data["retained_shared"]["mass_screens"]
    for i, (material, name) in enumerate(
        (("pgs_25um", "25 µm graphite"), ("pgs_10um", "10 µm graphite"))
    ):
        trade = data["variable_wall_equal_bulk"][material]
        for y, thresholds in (
            (211 + i * 60, [fixed[material]["cap_crossing_mm"]]),
            (
                381 + i * 60,
                [
                    trade["lightest_shared_feasible_side"]["crossing_mm"],
                    trade["original_shared_mass"]["crossing_mm"],
                ],
            ),
        ):
            text(36, y + 15, name, 18)
            start, end = position(thresholds[0]), position(thresholds[-1])
            bar(LEFT, y, start, LOCAL)
            if start < end:
                bar(start, y, end, "url(#hatch)")
            bar(end, y, RIGHT, SHARED)
            for threshold in thresholds:
                x = position(threshold)
                print(
                    f'<path d="M{x:.2f} {y - 4}v26" stroke="{INK}" stroke-width="2.5"/>'
                )
                text(x, y - 10, f"{threshold:,.1f}", 18, "middle", weight=600)
    text(
        (LEFT + RIGHT) / 2,
        530,
        "Residual moment bound ÷ force bound  (mm, logarithmic scale)",
        19,
        "middle",
        weight=600,
    )
    text(36, 530, "Ideal tubes only", 17, color=SECONDARY)
    print("</g></svg>")


if __name__ == "__main__":
    draw(json.loads(Path(__file__).with_name("results.json").read_bytes()))
