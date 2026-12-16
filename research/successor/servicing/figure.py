"""Draw the two measured views from the retained comparisons and star coordinates."""

import argparse
import csv
import gzip
import json
import sys
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from backend.exposures.sample import require, scoring

ROOT = Path(__file__).resolve().parent
INK = "#103145"
MUTED = "#456171"
TEAL = "#006e70"
RUST = "#ac411c"
LIGHT = "#c7d8dc"
FIELDS = {
    "NGC6426": "NGC 6426",
    "NGC7006": "NGC 7006",
    "PYXIS": "Pyxis",
    "PALOMAR15": "Palomar 15",
    "IC4499": "IC 4499",
    "RUPRECHT106": "Ruprecht 106",
}


def start(height, title, description):
    print(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="{height}" viewBox="0 0 1160 {height}" role="img" aria-labelledby="title desc">'
    )
    print(
        f'<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>'
    )
    print(
        '<rect width="100%" height="100%" fill="#fff"/><g font-family="Arial, sans-serif">'
    )
    label(35, 53, title, 32, INK, 700)


def label(x, y, words, size=18, color=INK, weight=400, anchor="start"):
    print(
        f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{escape(str(words))}</text>'
    )


def line(x, y, x2, y2, stroke=LIGHT):
    print(f'<path d="M{x} {y} L{x2} {y2}" stroke="{stroke}" fill="none"/>')


def mark(x, y, name):
    if name == "covered":
        print(f'<circle cx="{x}" cy="{y}" r="9" fill="{TEAL}"/>')
    elif name == "single":
        print(
            f'<path d="M{x} {y - 9}l10 18h-20z" fill="white" stroke="{RUST}" stroke-width="2.8"/>'
        )
    elif name == "control_failed":
        print(f'<path d="M{x} {y - 10}l10 10 -10 10 -10 -10z" fill="{RUST}"/>')
    elif name == "none":
        print(
            f'<path d="M{x - 7} {y - 7}l14 14m0 -14l-14 14" stroke="{MUTED}" stroke-width="3"/>'
        )
    else:
        raise ValueError("unreported image state")


def ledger(study):
    r = json.loads((study / "windows.json").read_bytes())
    data = r["images"]
    require(
        len(data) == 35
        and all(c["state"] != "missing" for row in data for c in row.values()),
        "incomplete inputs",
    )
    start(
        772,
        "When could both detectors be checked?",
        "Seven sequences of five exposures. Each search policy is shown in exposure order. The design field stays separate.",
    )
    label(
        36,
        87,
        "Hubble ACS/WFC  ·  Six clusters after servicing  ·  Read each group from the short exposure to the fourth long one.",
        20,
        MUTED,
    )
    for x, name, legend in (
        (46, "covered", "Both chips and control"),
        (325, "single", "One chip only"),
        (535, "none", "Neither chip"),
        (749, "control_failed", "Both chips, control failed"),
    ):
        mark(x, 135, name)
        label(x + 21, 142, legend, 18)
    line(36, 166, 1124, 166)
    label(36, 207, "Target", 20, INK, 700)
    cols = (383, 689, 995)
    methods = ("original", "boundary", "broad")
    for x, name in zip(
        cols, ("Original search", "Check the boundary", "Always broad"), strict=True
    ):
        label(x, 207, name, 20, INK, 700, "middle")
        for j, t in enumerate(("S", "1", "2", "3", "4")):
            label(x + 49 * (j - 2), 239, t, 16, MUTED, 400, "middle")
    for i in range(7):
        y = 279 + i * 55
        group = data[i * 5 : i * 5 + 5]
        f = group[0]["original"]["field"]
        require(
            all(
                m["field"] == f and m["index"] % 5 == j
                for j, row in enumerate(group)
                for m in row.values()
            ),
            "sequence ordering",
        )
        title = FIELDS[f]
        if f == "PALOMAR15":
            title += "  ·  " + str(group[0]["original"]["index"] // 5 + 1)
        if not i:
            print(
                f'<rect x="26" y="{y - 23}" width="1108" height="46" rx="4" fill="#edf3f5"/>'
            )
            title += "  ·  design"
        label(36, y + 7, title, 19, INK, 700)
        for x, k in zip(cols, methods, strict=True):
            for j, row in enumerate(group):
                entry = row[k]
                state = entry["state"]
                if state == "incomplete":
                    ok = sum(c["state"] == "covered" for c in entry["chips"].values())
                    state = "single" if ok == 1 else "none"
                mark(x + (j - 2) * 49, y, state)
        line(36, y + 27, 1124, y + 27)
    label(36, 678, "Test images covered", 19, INK, 700)
    for x, k in zip(cols, methods, strict=True):
        n = sum(
            row[k]["state"] == "covered"
            for row in data
            if row[k]["field"] != r["design_field"]
        )
        label(x, 678, f"{n} / 30", 22, TEAL, 700, "middle")
    label(
        36,
        723,
        "Palomar 15 supplied two sequences. The test totals exclude the five images used to design the boundary rule.",
        18,
        MUTED,
    )
    label(
        36,
        750,
        "Coverage requires enough withheld stars across the field. A covered image can still miss its accuracy or timing target.",
        18,
        MUTED,
    )
    print("</g></svg>")


def positions(study):
    obs = "jb1604kyq"
    report = next(
        r
        for r in json.loads((study / "windows.json").read_bytes())["images"]
        if r["original"]["name"] == obs
    )
    with gzip.open(study / "broad" / (obs + ".csv.gz"), "rt", encoding="ascii") as f:
        rows = list(csv.DictReader(f))
    start(
        626,
        "More matches can still leave a blind spot",
        "Both detectors have an empty quadrant among the withheld stars after a wider search. Axes follow the native detector pixels.",
    )
    label(
        36,
        87,
        "NGC 6426  ·  Second exposure, 500 seconds  ·  Design field only",
        20,
        MUTED,
    )
    print(
        f'<circle cx="44" cy="137" r="7" fill="{TEAL}"/><circle cx="270" cy="137" r="4.5" fill="#647e8d"/><rect x="511" y="128" width="23" height="18" fill="#f8e4d7"/>'
    )
    for x, t in (
        (61, "Withheld check star"),
        (285, "Reference used in fit"),
        (545, "No check star in quadrant"),
    ):
        label(x, 144, t)
    for chip in ("1", "2"):
        data = report["boundary"]["chips"][chip]
        initial = report["original"]["chips"][chip]
        require(
            data == report["broad"]["chips"][chip] and data["quadrants"].count(0) == 1,
            "check sample changed",
        )
        x0 = 36 if chip == "1" else 604
        y0 = 223
        label(x0, 194, "Chip " + chip, 22, INK, 700)
        label(
            x0 + 519,
            194,
            f"{initial['check_stars']} → {data['check_stars']} checks",
            21,
            TEAL,
            700,
            "end",
        )
        q = data["quadrants"].index(0)
        print(
            f'<rect x="{x0 + 260 * (q % 2)}" y="{y0 + 130 * (1 - q // 2)}" width="260" height="130" fill="#f8e4d7"/>'
        )
        print(
            f'<rect x="{x0}" y="{y0}" width="520" height="260" fill="none" stroke="#536f7f"/>'
        )
        line(x0 + 260, y0, x0 + 260, y0 + 260)
        line(x0, y0 + 130, x0 + 520, y0 + 130)
        counts = [0] * 4
        refs = 0
        for held in (False, True):
            for row in rows:
                if row["chip"] != chip or scoring(int(row["source_id"])) != held:
                    continue
                u, v = float(row["x_px"]) / 4095, float(row["y_px"]) / 2047
                if held:
                    counts[int(u >= 0.5) + 2 * int(v >= 0.5)] += 1
                elif min(u, v, 1 - u, 1 - v) < 1 / 32:
                    continue
                else:
                    refs += 1
                color, size = (TEAL, 7) if held else ("#647e8d", 4.5)
                print(
                    f'<circle cx="{x0 + 520 * u:.2f}" cy="{y0 + 260 * (1 - v):.2f}" r="{size}" fill="{color}" stroke="#fff" stroke-width="1.3"/>'
                )
        require(
            counts == data["quadrants"] and refs == data["references"], "point counts"
        )
        label(
            x0,
            521,
            f"{refs} fitted stars   ·   {sum(counts)} withheld   ·   {data['outer_checks']} near an edge",
            18,
            MUTED,
        )
    line(36, 546, 1124, 546)
    label(
        36,
        579,
        "The count above each detector shows the change from the original search to the boundary check.",
        18,
        INK,
    )
    label(
        36,
        606,
        "Both panels show the wider search. Detector axes span 4,096 × 2,048 pixels. These are separate chip coordinates.",
        18,
        MUTED,
    )
    print("</g></svg>")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("view", choices=("ledger", "positions"))
    parser.add_argument("--study", type=Path, default=ROOT)
    args = parser.parse_args()
    {"ledger": ledger, "positions": positions}[args.view](args.study)
