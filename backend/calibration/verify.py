"""Reconstruct a proof from a proposed fit. No optimizer or FITS dependency."""

import json
import re
from dataclasses import dataclass
from fractions import Fraction as Q
from pathlib import Path

from .enclosure import enclose, Enclosure
from .fields import (
    CHANNELS,
    PROTOCOL_HASH,
    SOURCE_HASH,
    Poly,
    basis,
    evaluate,
    subtract,
)

TARGET = Q(1, 100000)


@dataclass(frozen=True)
class Proof:
    universal_lower: Q
    candidate: Enclosure

    @property
    def resolved(self):
        return (
            self.candidate.resolved
            and self.candidate.upper - self.universal_lower <= TARGET
        )


def number(text: str) -> Q:
    if type(text) is not str or not re.fullmatch(
        r"-?[0-9]{1,100}(/[1-9][0-9]{0,99})?", text
    ):
        raise ValueError("Expected a bounded rational string")
    return Q(text)


def verify_fit(field: Poly, degree: int, proposal: dict) -> Proof:
    """Bound the best attainable error in the entire stated polynomial space."""
    if (
        degree not in (0, 1, 2)
        or not isinstance(proposal, dict)
        or set(proposal) != {"polynomial", "atoms"}
    ):
        raise ValueError("Unexpected family or witness")
    terms = basis(degree)
    coefficients = proposal["polynomial"]
    atoms = proposal["atoms"]
    if (
        type(coefficients) is not list
        or len(coefficients) != len(terms)
        or type(atoms) is not list
        or not 1 <= len(atoms) <= 64
    ):
        raise ValueError("Invalid polynomial or support size")
    candidate = dict(zip(terms, map(number, coefficients), strict=True))
    weights = {}
    for item in atoms:
        if type(item) is not list or len(item) != 3:
            raise ValueError("Expected a point and weight")
        x, y, w = map(number, item)
        if not (0 <= x <= 1 and 0 <= y <= 1):
            raise ValueError("Point outside the detector")
        weights[x, y] = weights.get((x, y), Q(0)) + w
    variation = sum(abs(w) for w in weights.values())
    if not variation:
        raise ValueError("Empty signed measure")
    for i, j in terms:
        if sum(w * x**i * y**j for (x, y), w in weights.items()):
            raise ValueError(f"Nonzero signed moment ({i},{j})")
    lower = abs(sum(w * evaluate(field, p) for p, w in weights.items())) / variation
    candidate_bound = enclose(subtract(field, candidate))
    if lower > candidate_bound.upper:
        raise ArithmeticError("Contradictory upper and lower bounds")
    return Proof(lower, candidate_bound)


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate certificate key")
    return result


def verify_file(path: Path, fields: dict[str, Poly]) -> dict[str, dict[int, Proof]]:
    if path.stat().st_size > 256 * 1024:
        raise ValueError("Oversized certificate")
    data = json.loads(path.read_bytes(), object_pairs_hook=unique)
    if not isinstance(data, dict) or set(data) != {
        "source",
        "protocol",
        "search",
        "fits",
    }:
        raise ValueError("Unexpected certificate structure")
    if data["source"] != SOURCE_HASH or data["protocol"] != PROTOCOL_HASH:
        raise ValueError("Witnesses belong to a different source or protocol")
    fits = data["fits"]
    if (
        not isinstance(fits, dict)
        or set(fits) != set(CHANNELS)
        or any(
            not isinstance(entry, dict) or set(entry) != {"0", "1", "2"}
            for entry in fits.values()
        )
    ):
        raise ValueError("Incomplete comparison")
    return {
        name: {d: verify_fit(fields[name], d, fits[name][str(d)]) for d in range(3)}
        for name in CHANNELS
    }
