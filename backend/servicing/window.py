"""ADR-020. Compare fixed acquisition policies on identical exposures."""

import argparse
import gzip
import json
from pathlib import Path

from backend.exposures.sample import digest, encoded, pinned, require

from .compare import evaluate
from .records import manifest, read
from .replay import seal
from .sample import LOG, ROOT, WINDOW_PROTOCOL, inventory
from .service import image, timeline

POLICIES = ("original", "boundary", "broad")
DESIGN = "NGC6426"
OPTION = "idc_affine"


def source(narrow):
    """Use only the original alignment report. No check-star data enter here."""
    if narrow["search"]["search_px"] == 40:
        return "broad"
    return "broad" if max(map(abs, narrow["shift"])) >= 7 else "original"


def same_detector(a, b):
    for key in (
        "headers",
        "fits_sha256",
        "gzip_sha256",
        "gaia",
        "psf",
        "protocol",
        "name",
    ):
        require(a[key] == b[key], "unpaired input " + key)
    for x, y in zip(a["chips"], b["chips"], strict=True):
        for k in ("chip", "selection", "unaligned", "delivered"):
            require(x[k] == y[k], "detector inputs changed")


def normalized(chip):
    search = chip["search"].copy()
    search.pop("initial_failure", None)
    return {**chip, "search": search}


def chip_bytes(root, frame, chip):
    with gzip.open(root / (frame.name + ".csv.gz"), "rb") as stream:
        return [r for r in stream if r.startswith(f"{chip},".encode("ascii"))]


def check_same(x, y, first, second, frame):
    require(
        normalized(x) == normalized(y)
        and chip_bytes(first, frame, x["chip"]) == chip_bytes(second, frame, y["chip"]),
        "direct and selected alignment disagree",
    )


def measured(info, stars):
    if stars is None:
        return {"state": "unavailable", "reason": info["reason"]}
    r = evaluate(stars, info["chip"])
    if "scores_mas" in r:
        r["scores_mas"] = {OPTION: r["scores_mas"][OPTION]}
        del r["catalogue"], r["post_minus_pre_mas"]
    return r


def alternatives(roots, frame, catalog):
    observations = {k: read(v, frame, catalog, k) for k, v in roots.items()}
    first = observations["original"][0]
    other = observations["broad"][0]
    if first is None or other is None:
        return {k: image(frame, None, {}) for k in POLICIES}
    same_detector(first, other)
    direct = observations.get("boundary", (None,))[0]
    if "boundary" in roots:
        require(direct is not None, "missing direct check")
        same_detector(first, direct)
    ledgers = {k: [] for k in POLICIES}
    scores = {k: {} for k in POLICIES}
    for j, (a, b) in enumerate(zip(first["chips"], other["chips"], strict=True)):
        chip = a["chip"]
        if a["search"]["search_px"] == 40:
            check_same(a, b, roots["original"], roots["broad"], frame)
        choice = source(a)
        if direct:
            selected = observations[choice][0]["chips"][j]
            check_same(
                selected, direct["chips"][j], roots[choice], roots["boundary"], frame
            )
        cases = {
            k: measured(info, observations[k][1].get(chip))
            for k, info in (("original", a), ("broad", b))
        }
        for policy in POLICIES:
            key = choice if policy == "boundary" else policy
            info = observations[key][0]["chips"][j]
            ledgers[policy].append(info)
            scores[policy][str(chip)] = {
                **cases[key],
                "radius": info["search"]["search_px"],
                "shift": info.get("shift"),
                "support": info["search"]["support"],
            }
    return {
        k: image(frame, {**first, "chips": ledgers[k]}, scores[k]) for k in POLICIES
    }


def reduce_field(images):
    clock = timeline(images, OPTION)
    first = clock.get("thresholds_mas", {}).get("25", {})
    accepted = first.get("clocks", {}).get("900", {}).get("state") == "in_window"
    return {
        "covered": [r["name"] for r in images if r["state"] == "covered"],
        "missing": clock["missing"],
        "by_900s": accepted,
        "first_25mas": first,
        "broad_calls": sum(
            c["radius"] == 40 for r in images for c in r["chips"].values()
        ),
    }


def compare_fields(fields):
    gains, losses, missed, late, recovered, unpaired = [], [], [], [], [], []
    improved = []
    for name, policies in fields.items():
        if name == DESIGN:
            continue
        old, new, broad = [policies[k] for k in POLICIES]
        if any(p["missing"] for p in policies.values()):
            unpaired.append(name)
        before = set(old["covered"])
        after = set(new["covered"])
        if after - before:
            improved.append(name)
        gains.extend(sorted(after - before))
        losses.extend(sorted(before - after))
        missed.extend(sorted(set(broad["covered"]) - after))
        if old["by_900s"] and not new["by_900s"]:
            late.append(name)
        if not old["by_900s"] and new["by_900s"]:
            recovered.append(name)
    test = [p for k, p in fields.items() if k != DESIGN]
    require(len(test) == 5 and fields.keys() == LOG.keys(), "wrong test fields")
    calls = {k: sum(p[k]["broad_calls"] for p in test) for k in POLICIES}
    passed = (
        not unpaired
        and len(improved) >= 2
        and not losses
        and not missed
        and not late
        and calls["boundary"] < calls["broad"]
    )
    return {
        "gained_images": gains,
        "lost_images": losses,
        "gaining_fields": improved,
        "broad_images_missed": missed,
        "lost_by_900s": late,
        "added_by_900s": recovered,
        "broad_calls": calls,
        "unpaired_fields": unpaired,
        "advance_for_testing": passed,
    }


def compute(roots):
    pinned(ROOT.parents[1] / "decisions/ADR-020.md", WINDOW_PROTOCOL)
    frames, catalogs = inventory()
    hashes = {}
    for method, path in roots.items():
        if method == "boundary":
            continue
        table = manifest(path, frames)
        require(
            table == json.loads((path / "manifest.json").read_bytes()),
            "wrong window inputs",
        )
        hashes[method] = digest(encoded(table))
    comparisons = [alternatives(roots, f, catalogs[f.field]) for f in frames]
    fields = {
        name: {
            method: reduce_field(
                [r[method] for r in comparisons if r[method]["field"] == name]
            )
            for method in POLICIES
        }
        for name in LOG
    }
    return {
        "window_protocol": WINDOW_PROTOCOL,
        "inputs": hashes,
        "design_field": DESIGN,
        "test": compare_fields(fields),
        "fields": fields,
        "images": comparisons,
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--original", type=Path, default=ROOT / "measurements")
    p.add_argument("--broad", type=Path, default=ROOT / "broad")
    p.add_argument(
        "--direct", type=Path, help="also check against direct boundary re-extraction"
    )
    p.add_argument("--new", type=Path, help="write comparison to this new JSON file")
    p.add_argument(
        "--seal", action="store_true", help="validate and seal the broad alternative"
    )
    args = p.parse_args()
    if args.seal:
        require(
            args.new and args.broad.resolve() != (ROOT / "broad").resolve(),
            "seal only new inputs",
        )
        seal(args.broad, "broad")
    roots = {"original": args.original, "broad": args.broad}
    if args.direct:
        roots["boundary"] = args.direct
    result = compute(roots)
    if args.new:
        with args.new.open("xb") as file:
            file.write(encoded(result))
    else:
        require(
            encoded(result) == (ROOT / "windows.json").read_bytes(),
            "window comparison changed",
        )
    print(result["test"])


if __name__ == "__main__":
    main()
