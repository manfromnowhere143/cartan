"""Visualize the paired sign of the preregistered maximum-error contrast."""

import json
import sys
from collections import Counter
from datetime import datetime, timedelta
from itertools import groupby
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from backend.exposures.sample import STUDY, inventory, require

INK = "#102f42"
MUTED = "#425f70"
TEAL = "#0b7373"
RUST = "#ae4927"


def label(x, y, value, size=18, color=INK, weight=400, anchor="start"):
    print(
        f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(value))}</text>'
    )


def line(x, y, u, v):
    print(f'<path d="M{x} {y}L{u} {v}" stroke="#c7d8dc"/>')


def mark(x, y, state):
    if state == "wider":
        print(f'<circle cx="{x}" cy="{y}" r="9.5" fill="{TEAL}"/>')
    elif state == "original":
        print(f'<path d="M{x} {y - 10}l10 19h-20z" fill="{RUST}"/>')
    elif state == "tie":
        print(f'<path d="M{x - 8} {y}h16" stroke="{INK}" stroke-width="3"/>')
    else:
        print(
            f'<path d="M{x - 7} {y - 7}l14 14m-14 0l14 -14" stroke="{MUTED}" stroke-width="2.5"/>'
        )


def state(cell, kind):
    if cell["incomplete"]:
        return "missing"
    scores = cell["scores"][kind]
    diff = (
        scores["wider_quadratic"]["maximum"] - scores["original_quadratic"]["maximum"]
    )
    return "tie" if abs(diff) <= 1e-6 else "wider" if diff < 0 else "original"


def draw():
    cells = json.loads((STUDY / "later-cells.json").read_bytes())
    result = json.loads((STUDY / "later-results.json").read_bytes())
    later = [f for f in inventory() if not f.engineering]
    visits = [list(g) for _, g in groupby(later, key=lambda f: f.name[:6])]
    require(
        len(visits) == 5 and all(len(v) == 6 for v in visits), "unexpected visit size"
    )
    print("""<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="760" viewBox="0 0 1120 760" role="img" aria-labelledby="title desc">
<title id="title">Which nine-star layout has the smaller maximum error?</title>
<desc id="desc">Each row is a detector chip in one observing visit. Each adjacent pair shows two exposures of the same pointing. The left panel scores a simulated polynomial on available positions. The right panel scores measured displacements in the same images. Crosses are incomplete cases.</desc>
<rect width="1120" height="760" fill="#fcfdfd"/>
<g font-family="Arial, Helvetica, sans-serif">""")
    label(
        40, 51, "Which nine-star layout has the smaller maximum error?", 31, weight=700
    )
    label(
        40,
        88,
        "Hubble ACS/WFC   ·   30 later exposures of 47 Tuc   ·   Quadratic corrections scored on withheld stars",
        19,
        MUTED,
    )
    for x, key, caption in [
        (51, "wider", "Wider wins"),
        (239, "original", "Original wins"),
        (448, "tie", "Tie"),
        (555, "missing", "Incomplete"),
    ]:
        mark(x, 133, key)
        label(x + 20, 139, caption)
    line(40, 166, 1080, 166)
    label(40, 206, "Program", 18, weight=600)
    label(218, 206, "Chip", 18, weight=600, anchor="middle")
    for k, visit in enumerate(visits):
        y = 283 + 76 * k
        start = datetime(1858, 11, 17) + timedelta(days=visit[0].mjd)
        label(40, y + 5, visit[0].program, 19, weight=600)
        label(40, y + 30, start.strftime("%b %Y"), 16, MUTED)
        for chip in (1, 2):
            label(218, y + 5 + (chip - 1) * 31, chip, 17, MUTED, anchor="middle")
        line(40, y + 54, 1080, y + 54)
    for left, kind, title in [
        (270, "model", "Simulated field on star positions"),
        (690, "measured", "Measured image offsets"),
    ]:
        label(left + 192, 206, title, 19, weight=600, anchor="middle")
        counts = Counter()
        for pair in range(3):
            middle = left + 64 + pair * 128
            label(middle, 243, "Pair " + str(pair + 1), 16, MUTED, anchor="middle")
            for i, visit in enumerate(visits):
                y = 283 + i * 76
                for chip in (1, 2):
                    yy = y + (chip - 1) * 31
                    line(middle - 24, yy, middle + 24, yy)
                    for j in range(2):
                        frame = visit[pair * 2 + j]
                        require(frame.first == (j == 0), "unexpected pair order")
                        key = state(cells[f"{frame.name}/{chip}"], kind)
                        counts[key] += 1
                        mark(middle - 23 + 46 * j, yy, key)
        expected = result[kind + "_outcome"]["differences"]["maximum"]["cell_counts"]
        require(dict(counts) == expected, "figure and summary disagree")
        label(
            left + 192,
            683,
            f"{counts['wider']} wider   ·   {counts['original']} original   ·   {counts['missing']} incomplete",
            18,
            INK,
            600,
            "middle",
        )
    label(
        40,
        729,
        "Read each pair from earlier to later. Symbols show direction only. Stars can reappear in more than one visit.",
        18,
        MUTED,
    )
    print("</g></svg>")


if __name__ == "__main__":
    draw()
