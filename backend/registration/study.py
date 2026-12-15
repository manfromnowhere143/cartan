"""Replay the fixed ADR-015 design screen. No data acquisition or hardware API."""

from __future__ import annotations

import hashlib
import json
from dataclasses import replace
from fractions import Fraction as Q
from math import ceil
from pathlib import Path

from .beam import Member, Shunt
from .envelope import equal_bulk

ROOT = Path(__file__).resolve().parents[2]
INPUT = ROOT / "research/foundations/physical-support/results.json"
DIGEST = "aeb3b251cbd8bf7a0f9d588f2091453564ce0ffd1f4fe8d69c95cd33d9602755"
SPEC = ROOT / "research/successor/image-registration/SPEC.md"
SPEC_DIGEST = "4858e691853ca00796654287abb899a80c81d6e4e9893278416d18c6cd599bb9"
TRADE_DIGEST = "dddf31f13fcc18585906068b0cf382234c9b755dd70d81c2fb767384693819c3"
DISTANCE = Q(705_000)
LIMIT = Q(30)
MM = Q(1, 1000)
CONTACT = Q(1, 50)


def checked_bytes(path: Path, digest: str) -> bytes:
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError(f"Review changed study input: {path.name}")
    return raw


def inputs() -> dict:
    checked_bytes(SPEC, SPEC_DIGEST)
    checked_bytes(SPEC.with_name("SECTION-TRADE.md"), TRADE_DIGEST)
    return json.loads(checked_bytes(INPUT, DIGEST), parse_float=Q)


def member(data: dict, name: str) -> Member:
    row = data["members"][name]
    props = data["property_inputs"]
    modulus = 10**9 * sum(
        c * 293**i for i, c in enumerate(props["nist_E_coefficients"])
    )
    return Member(
        row["length_m"],
        row["width_m"],
        row["wall_m"],
        modulus,
        props["density_aluminum_kg_m3"],
    )


def strap_mass(data: dict, material: str) -> Q:
    req = data["requirements"]
    props = data["property_inputs"][material]
    strap = Shunt(
        props["k_in_plane_W_mK"], props["density_kg_m3"], 100 * MM, 150 * MM, 10 * MM
    )
    return strap.mass_kg(req["heat_W"], req["hot_limit_K"] - req["cold_K"], CONTACT)


def describe(beam: Member, load: Q) -> dict:
    p = beam.project(DISTANCE)
    solid = replace(beam, wall_m=beam.width_m / 2).project(DISTANCE)
    return {
        "width_mm": beam.width_m / MM,
        "span_mm": beam.span_m / MM,
        "handling_deflection_mm": beam.translation_m(load) / MM,
        "projected_m_per_N": p.force_m_per_N,
        "projected_m_per_Nm": p.moment_m_per_Nm,
        "force_only_limit_N": LIMIT / p.force_m_per_N,
        "moment_only_limit_Nm": LIMIT / p.moment_m_per_Nm,
        "solid_force_only_limit_N": LIMIT / solid.force_m_per_N,
        "solid_allows_full_unobserved_force": solid.force_m_per_N * load <= LIMIT,
    }


def crossing_mm(local: Member, shared: Member) -> Q | None:
    ratio = local.project(DISTANCE).crossing_m(shared.project(DISTANCE))
    return None if ratio is None else ratio / MM


def compare(data: dict, shared: Member, local: Member, max_width: Q) -> dict:
    req = data["requirements"]
    count, load = req["bays"], req["fixture_force_N"]
    ref = shared.project(DISTANCE)
    lo, hi = local.width_bracket(
        max_width, lambda b: b.project(DISTANCE).force_m_per_N <= ref.force_m_per_N
    )
    witness = replace(local, width_m=ceil(hi / MM) * MM)
    if (
        witness.width_m > max_width
        or witness.translation_m(load) > req["fixture_ideal_tip_limit_mm"] * MM
    ):
        raise ValueError("Rounded witness violates a geometric or handling limit")
    mass_screens = {}
    for material in ("pgs_25um", "pgs_10um"):
        strap = strap_mass(data, material)
        # Four installed bypasses versus one shared beam and one shunt.
        total = shared.mass_kg + strap
        local_budget = total / count - strap
        width = local.wall_m + local_budget / (
            4 * local.density_kg_m3 * local.span_m * local.wall_m
        )
        cap = (
            None
            if width < local.width_m
            else replace(local, width_m=min(width, max_width))
        )
        mass_screens[material] = {
            "one_strap_kg": strap,
            "shared_bulk_kg": total,
            "four_witness_bulk_kg": count * (witness.mass_kg + strap),
            "max_extra_shared_kg_at_witness_parity": count * (witness.mass_kg + strap)
            - total,
            "mass_parity_width_mm": width / MM,
            "widest_admissible_local_mm": None if cap is None else cap.width_m / MM,
            "cap_matches_force_only": cap is not None
            and cap.project(DISTANCE).force_m_per_N <= ref.force_m_per_N,
            "cap_crossing_mm": None if cap is None else crossing_mm(cap, shared),
        }
    return {
        "shared": describe(shared, load),
        "matching_local_width_bracket_mm": [lo / MM, hi / MM],
        "rounded_local": describe(witness, load),
        "rounded_crossing_mm": crossing_mm(witness, shared),
        "mass_screens": mass_screens,
    }


def report() -> dict:
    data = inputs()
    req = data["requirements"]
    load, tip = req["fixture_force_N"], req["fixture_ideal_tip_limit_mm"] * MM
    shared = member(data, "shared")
    local = member(data, "local")
    wide = member(data, "initial_40mm_comparator")
    # The section at the low end of this inversion is solid and much too small.
    low, high = replace(shared, width_m=2 * shared.wall_m).width_bracket(
        shared.width_m, lambda b: b.translation_m(load) <= tip
    )
    return {
        "schema": "cartan.registration.v1",
        "scope": "One-axis analytical screen, ideal members, no measured loads or hardware acceptance",
        "source_sha256": DIGEST,
        "spec_sha256": SPEC_DIGEST,
        "section_trade_sha256": TRADE_DIGEST,
        "engine_sha256": {
            p.name: hashlib.sha256(p.read_bytes()).hexdigest()
            for p in (
                Path(__file__),
                Path(__file__).with_name("beam.py"),
                Path(__file__).with_name("envelope.py"),
            )
        },
        "assumptions": {
            "distance_m": DISTANCE,
            "limit_m": LIMIT,
            "repeat_days": 16,
            "members_per_local_design": req["bays"],
            "modulus_Pa": shared.modulus_Pa,
            "handling_force_N": load,
            "handling_limit_mm": tip / MM,
            "nonbulk_K_W": CONTACT,
            "heat_W": req["heat_W"],
            "temperature_difference_K": req["hot_limit_K"] - req["cold_K"],
            "intercepts": "Other residual terms set to zero only for one-at-a-time design ceilings",
        },
        "original_local": describe(local, load),
        "wide_local": describe(wide, load),
        "retained_shared": compare(data, shared, local, wide.width_m),
        "handling_minimum_shared_width_bracket_mm": [low / MM, high / MM],
        "reduced_shared": compare(
            data, replace(shared, width_m=high), local, wide.width_m
        ),
        "variable_wall_equal_bulk": {
            material: equal_bulk(
                shared,
                wide,
                req["bays"],
                strap_mass(data, material),
                load,
                tip,
                DISTANCE,
            )
            for material in ("pgs_25um", "pgs_10um")
        },
        "physical_assessment": {
            "status": "unresolved",
            "residual_force_N": None,
            "residual_moment_Nm": None,
            "other_error_m": None,
            "net_other_mass_kg": None,
            "calibrated_output": "unmeasured",
        },
    }


def display(value: Q) -> float:
    if not isinstance(value, Q):
        raise TypeError(type(value).__name__)
    return float(value)  # Conversion only at the output boundary.


if __name__ == "__main__":
    print(
        json.dumps(report(), default=display, allow_nan=False, indent=2, sort_keys=True)
    )
