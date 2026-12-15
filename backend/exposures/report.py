"""Aggregate matched comparisons without treating shared sources as independent trials."""

from collections import Counter, defaultdict
from statistics import median

from .fit import TIE


def mid(values):
    items = list(values)
    return median(items) if items else None


def direction(difference):
    if difference is None:
        return "missing"
    if difference < -TIE:
        return "wider"
    if difference > TIE:
        return "original"
    return "tie"


def contrast(cell, channel, key):
    scores = cell["scores"][channel]
    return scores["wider_quadratic"][key] - scores["original_quadratic"][key]


def paired(cells, channel, key):
    by_program = defaultdict(list)
    by_chip = defaultdict(list)
    values = {}
    pairs = Counter()
    for (name, chip), cell in cells.items():
        change = None
        if not cell["incomplete"]:
            change = contrast(cell, channel, key)
            by_program[cell["program"]].append(change)
            by_chip[chip].append(change)
        values[name, chip] = change
        if not cell["first"]:
            first = values[cell["partner"], chip]
            pairs[direction(first) + "/" + direction(change)] += 1
    usable = [v for v in values.values() if v is not None]
    per_program = {p: mid(v) for p, v in by_program.items()}
    return {
        "cell_counts": dict(Counter(map(direction, values.values()))),
        "repeated": dict(pairs),
        "program_medians": per_program,
        "program_balanced_median": mid(per_program.values()),
        "cell_median": mid(usable),
        "chip_counts": {
            str(c): dict(Counter(map(direction, v))) for c, v in by_chip.items()
        },
        "range": [min(usable), max(usable)] if usable else None,
    }


def metric_summary(cells, channel):
    groups = defaultdict(list)
    carry = defaultdict(list)
    for cell in cells:
        if cell["incomplete"]:
            continue
        for label, scores in cell["scores"][channel].items():
            groups[label].append(scores)
            prev = cell.get("carried", {}).get(channel, {}).get(label)
            if prev is not None:
                carry[label].append(prev["maximum"] - scores["maximum"])
    results = {}
    for label, rows in groups.items():
        results[label] = {
            "cells": len(rows),
            **{
                key: mid(r[key] for r in rows)
                for key in ("maximum", "p90", "median", "edge_maximum", "edge_p90")
            },
        }
        results[label]["worst"] = max(r["maximum"] for r in rows)
        if rows[0].get("gain") is not None:
            results[label]["median_gain"] = mid(r["gain"] for r in rows)
        if label in carry:
            differences = carry[label]
            results[label]["carry"] = {
                "pairs": len(differences),
                "median_change": mid(differences),
                "worse": sum(d > TIE for d in differences),
                "better": sum(d < -TIE for d in differences),
            }
    return results


def summarize(cells, measurements, engineering):
    expected = 12 if engineering else 60
    good = [v for v in cells.values() if not v["incomplete"]]
    measured = [
        detail
        for frame in measurements
        for detail in frame["chips"]
        if detail["state"] == "measured"
    ]
    quality = {}
    for label in ("reference", "score", "displaced"):
        tally = Counter()
        for detail in measured:
            tally.update(
                detail["displaced"]
                if label == "displaced"
                else detail["matches"][label]
            )
        n = sum(tally.values()) - tally.get("outside_shift", 0)
        quality[label] = {
            "counts": dict(tally),
            "tried": n,
            "fraction": tally["accepted"] / n if n else None,
        }
    actual = quality["score"]["fraction"]
    shifted = quality["displaced"]["fraction"]
    ratio = shifted / actual if actual and shifted is not None else None
    quality["displaced_to_score"] = ratio
    result = {
        "expected": expected,
        "measured": len(measured),
        "complete": len(good),
        "failures": {
            f"{name}/{chip}": c["incomplete"]
            for (name, chip), c in cells.items()
            if c["incomplete"]
        },
        "quality": quality,
        "totals": {
            key: sum(c[key] for c in good) for key in ("targets", "pool", "outer")
        },
    }
    for channel in ("measured", "model"):
        result[channel + "_outcome"] = {
            "metrics": metric_summary(cells.values(), channel),
            "differences": {
                metric: paired(cells, channel, metric)
                for metric in ("maximum", "edge_maximum", "p90")
            },
        }
    d = result["measured_outcome"]["differences"]

    def passes(metric, threshold):
        series = d[metric]["program_medians"]
        return len(series) == 4 and all(threshold(v) for v in series.values())

    if not engineering:
        conditions = {
            "complete": len(good) == expected,
            "maximum_in_every_program": passes("maximum", lambda v: v < -TIE),
            "repeats": d["maximum"]["repeated"].get("wider/wider", 0) > 15,
            "no_worse_outer": passes("edge_maximum", lambda v: v <= TIE),
            "no_worse_p90": passes("p90", lambda v: v <= TIE),
            "displaced_control": ratio is not None and ratio < 0.1,
        }
        result["conditions"] = conditions
        result["decision"] = (
            "prefer wider in this sample"
            if all(conditions.values())
            else "withhold preference"
        )
    return result
