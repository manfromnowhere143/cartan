"""Generate the decision and location plates from retained numerical records."""

import csv
import gzip
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from backend.exposures.sample import require, scoring
from research.successor.servicing.figure import (
    INK,
    LIGHT,
    MUTED,
    RUST,
    TEAL,
    label,
    line,
    start,
)

ROOT = Path(__file__).resolve().parent
FIELDS = (("NGC6426", "NGC 6426", "ngc", "entry"), ("IC4499", "IC 4499", "ic", "exit"))


def read(name):
    return json.loads((ROOT / (name + ".json")).read_bytes())


def rect(x, y, w, h, fill):
    print(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>')


def decisions():
    t = read("trials/summary")
    start(
        535,
        "One star can change the field decision",
        "Maximum coordinate error over both chips. A motion-only change admits NGC 6426 and rejects IC 4499. A distinct minimum-distance search finds smaller reversals.",
    )
    label(
        35,
        90,
        "Same images and 900 s clock  ·  Change only one star’s proper motion in each field  ·  Lower error is better",
        20,
        MUTED,
    )
    left = 268

    def pos(m):
        return left + 40 * (m - 15)

    rect(left, 140, 400, 216, "#e6f3ee")
    rect(pos(25), 140, 400, 216, "#fff2e9")
    for m in [15, 20, 25, 30, 35]:
        x = pos(m)
        line(x, 140, x, 362, MUTED if m == 25 else LIGHT)
        label(x, 388, f"{m}", 18, INK, 700 if m == 25 else 400, "middle")
    label(pos(25), 128, "25 mas limit", 19, INK, 700, "middle")
    for j, (_, title, key, _) in enumerate(FIELDS):
        y = 195 + 108 * j
        a, b = [t[key + "-" + tag] for tag in ("zero", "motion")]
        m, n = [max(d["images"][0]["scores"].values()) for d in (a, b)]
        require((m <= 25) != (n <= 25), "no reversal")
        label(35, y - 3, title, 24, INK, 700)
        label(35, y + 25, "Fail to pass" if m > 25 else "Pass to fail", 19, MUTED)
        x, z = pos(m), pos(n)
        direction = 1 if z > x else -1
        print(f'<path d="M{x} {y}H{z}" stroke="{INK}" stroke-width="3"/>')
        print(
            f'<circle cx="{x}" cy="{y}" r="8" stroke="{RUST if m > 25 else TEAL}" stroke-width="4" fill="white"/>'
        )
        print(
            f'<path d="M{z} {y}l{-direction * 18} -11v22z" fill="{TEAL if n <= 25 else RUST}"/>'
        )
        label(x, y - 20, f"Original {m:.3f}", 18, INK, 700, "middle")
        label(z, y + 34, f"Changed {n:.3f}", 18, INK, 700, "middle")
    label(
        668,
        419,
        "Largest absolute check error across the two detectors (mas)",
        18,
        MUTED,
        400,
        "middle",
    )
    line(35, 440, 1125, 440)
    for j, (_, title, key, kind) in enumerate(FIELDS):
        r = t[key + "-" + kind]["perturbation"]["cost_upper"]
        label(35 + 560 * j, 476, f"{title}   ·   {r:.6f} norm units", 22, INK, 700)
    label(
        35,
        510,
        "Smallest flips found in separate full-catalogue replays. These are upper bounds on distance, with no probability attached.",
        18,
        MUTED,
    )
    print("</g></svg>")


def locations():
    evidence = read("evidence")["precision"]
    frames = {m["name"]: m for m in read("fixed")["images"]}
    start(
        555,
        "Where would an independent position help?",
        "Detector 1 with outer strip shaded. The decisive NGC 6426 check lies in that strip. The decisive IC 4499 check is in the interior.",
    )
    label(
        35,
        91,
        "Detector 1  ·  Dots mark withheld checks  ·  The outer strip is shaded  ·  A ring marks the decisive star",
        20,
        MUTED,
    )
    for j, (name, title, *_) in enumerate(FIELDS):
        info = evidence[name]
        frame = info["name"]
        mask = frames[frame]["score"]["1"]["mask"]
        x, y = 35 + 560 * j, 160
        w, h = 520, 260
        label(x, 138, title, 23, INK, 700)
        label(
            x + w, 138, f"{info['axis']}  ·  {info['source_id']}", 16, MUTED, 400, "end"
        )
        rect(x, y, w, h, "#fae2d1")
        rect(x + w / 32, y + h / 32, w * 15 / 16, h * 15 / 16, "#f4f8fa")
        line(x + w / 2, y, x + w / 2, y + h)
        line(x, y + h / 2, x + w, y + h / 2)
        with gzip.open(
            ROOT.parent / "servicing" / "measurements" / (frame + ".csv.gz"), "rt"
        ) as f:
            for row in csv.DictReader(f):
                if row["chip"] != "1" or not scoring(int(row["source_id"])):
                    continue
                a = x + w * float(row["x_px"]) / 4095
                b = y + h * (1 - float(row["y_px"]) / 2047)
                if row["source_id"] == info["source_id"]:
                    print(
                        f'<circle cx="{a}" cy="{b}" r="12" fill="none" stroke="{RUST}" stroke-width="3"/>'
                    )
                print(f'<circle cx="{a}" cy="{b}" r="4.5" fill="{TEAL}"/>')
        label(
            x,
            461,
            f"Interior {mask['interior_max']:.2f} mas   ·   All checks {frames[frame]['score']['1']['max_mas']:.2f} mas",
            20,
            INK,
            700,
        )
        label(
            x,
            494,
            f"North coordinate within {int(info['safe_below_mas'] * 100) / 100:.2f} mas of catalogue",
            18,
            TEAL,
            700,
        )
    label(
        35,
        534,
        "Panels span 4,095 × 2,047 pixel intervals. The coordinate limits assume fixed matches and a joint error radius of three.",
        18,
        MUTED,
    )
    print("</g></svg>")


if __name__ == "__main__":
    {"decisions": decisions, "locations": locations}[sys.argv[1]]()
