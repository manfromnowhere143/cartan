"""Keep chip coverage, timing, catalogue sensitivity and service authority separate."""

from collections import Counter
from statistics import median

from backend.exposures.sample import require

from .compare import OPTIONS
from .stress import TOL

LIMITS_MAS = (5, 10, 25, 50, 100)
DEADLINES_S = (900, 3600)


def controls(meta):
    accepted = trials = displaced = attempted = 0
    for x in meta["chips"]:
        if x["state"] == "measured":
            score = x["matches"]["score"]
            shifted = x["displaced"]
            accepted += score.get("accepted", 0)
            trials += sum(score.values())
            displaced += shifted.get("accepted", 0)
            attempted += sum(shifted.values()) - shifted.get("outside_shift", 0)
    # Cross multiplication keeps the strict one-in-ten rule at equality.
    return {
        "accepted": accepted,
        "searched": trials,
        "displaced": displaced,
        "attempted": attempted,
        "passed": 10 * displaced * trials < accepted * attempted,
    }


def image(frame, meta, chips):
    record = {
        "name": frame.name,
        "field": frame.field,
        "index": frame.index,
        "chips": chips,
    }
    if meta is None:
        return {**record, "state": "missing", "start_mjd": None, "end_mjd": None}
    h = meta["headers"]
    require(chips.keys() == {"1", "2"}, "incomplete image")
    diagnostic = controls(meta)
    if not all(c["state"] == "covered" for c in chips.values()):
        state = "incomplete"
    elif not diagnostic["passed"]:
        state = "control_failed"
    else:
        state = "covered"
    return {
        **record,
        "state": state,
        "start_mjd": h["EXPSTART"],
        "end_mjd": h["EXPEND"],
        "control": diagnostic,
    }


def timeline(images, option):
    """Earliest ends are lower bounds. Source gaps remain visible in every result."""
    require(
        option in OPTIONS
        and images
        and [x["index"] for x in images] == list(range(len(images)))
        and len({x["field"] for x in images}) == 1,
        "inconsistent target sequence",
    )
    start = images[0]["start_mjd"]
    unavailable = [x["name"] for x in images if x["state"] == "missing"]
    if start is None:
        return {"state": "missing_origin", "missing": unavailable}
    records = []
    last = start
    for x in images:
        if x["state"] == "missing":
            continue
        require(last <= x["start_mjd"] < x["end_mjd"], "overlap or reversed exposure")
        last = x["end_mjd"]
        if x["state"] != "covered":
            continue
        err = max(c["scores_mas"][option]["max"] for c in x["chips"].values())
        if not records or err < records[-1]["max_mas"]:
            records.append(
                {
                    "name": x["name"],
                    "index": x["index"],
                    "end_s": round((last - start) * 86400, 6),
                    "max_mas": err,
                }
            )
    thresholds = {}
    for tol in LIMITS_MAS:
        first = next((x for x in records if x["max_mas"] <= tol), None)
        if first is None:
            status = (
                "missing_evidence"
                if unavailable
                else "above_tolerance"
                if records
                else "no_coverage"
            )
            thresholds[str(tol)] = {"state": status}
        else:
            times = {}
            for t in DEADLINES_S:
                times[str(t)] = {
                    "state": "in_window" if first["end_s"] <= t else "late",
                    "margin_s": round(t - first["end_s"], 6),
                }
            thresholds[str(tol)] = {
                "state": "observed",
                "first": first["name"],
                "end_s": first["end_s"],
                "clocks": times,
            }
    return {
        "state": "partial_archive" if unavailable else "complete_archive",
        "missing": unavailable,
        "best_so_far": records,
        "thresholds_mas": thresholds,
    }


def field_summary(images):
    chips = [c for x in images for c in x["chips"].values()]
    covered = [c for c in chips if c["state"] == "covered"]
    effects = {
        k: median(c["post_minus_pre_mas"][k] for c in covered) if covered else None
        for k in ("max", "p90", "outer")
    }
    intervals = [c["catalogue"]["effect_interval_mas"] for c in covered]
    bounds = [median(z) for z in zip(*intervals)] if covered else None
    return {
        "effect_interval_mas": bounds,
        "covered_images": sum(x["state"] == "covered" for x in images),
        "chip_states": dict(Counter(c["state"] for c in chips)),
        "covered_catalogue": dict(Counter(c["catalogue"]["state"] for c in covered)),
        "covered_effects_mas": effects,
        "timing": {k: timeline(images, k) for k in OPTIONS},
    }


def decision(fields):
    require(len(fields) == 6, "incomplete field ledger")
    values = list(fields.values())
    effects = [r["covered_effects_mas"] for r in values]
    complete = all(v["max"] is not None for v in effects)
    every_image = all(f["covered_images"] > 0 for f in values)
    net = median(v["max"] for v in effects) if complete else None
    checks = {}
    for option, sign in (("post", 1), ("pre", -1)):
        checks[option] = {
            "all_fields_have_covered_image": every_image,
            "field_medians_stable": complete
            and all(
                max(sign * u for u in f["effect_interval_mas"]) < -TOL for f in values
            ),
            "field_maxima": complete and all(sign * v["max"] < -TOL for v in effects),
            "field_tail_and_outer": complete
            and all(sign * v[k] <= TOL for v in effects for k in ("outer", "p90")),
            "every_covered_chip_stable": complete
            and all(
                f["covered_catalogue"].get("stable", 0) == f["chip_states"]["covered"]
                for f in values
            ),
        }
    preferred = next((k for k, v in checks.items() if all(v.values())), None)
    return {
        "field_balanced_post_minus_pre_mas": net,
        "gates": checks,
        "calibration_preference": preferred or "withhold",
        "physical_qualification": "unmeasured",
        "delivery_time_s": None,
        "authority_to_retire_incumbent": False,
    }
