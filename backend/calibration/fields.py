"""Power-basis fields on the unit square. The numerical search is downstream."""

import hashlib
import json
from fractions import Fraction as Q
from math import comb
from pathlib import Path

PACKET = Path(__file__).resolve().parents[2] / "research/successor/calibration-transfer"
SOURCE_HASH = "4e8bf415d8c93868446d35d41a287946e26c43161276f69e2fb787cf1d1e63cd"
PROTOCOL_HASH = "7f59c1149bbda158985bb0ed0c97f5a2d50c8c8325a45139dbe57160411bcf9e"
CHANNELS = ("1X", "1Y", "2X", "2Y")
Point = tuple[Q, Q]
Poly = dict[tuple[int, int], Q]


def checked(path: Path, digest: str) -> bytes:
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"Unexpected bytes in {path.name}")
    return data


def basis(degree: int) -> tuple[tuple[int, int], ...]:
    return tuple((n - j, j) for n in range(degree + 1) for j in range(n + 1))


def evaluate(p: Poly, point: Point) -> Q:
    x, y = point
    return sum((a * x**i * y**j for (i, j), a in p.items()), Q(0))


def subtract(f: Poly, q: Poly) -> Poly:
    return {k: f.get(k, Q(0)) - q.get(k, Q(0)) for k in sorted(f.keys() | q.keys())}


def _power(n: int, offset: int, width: int):
    # Coefficients of (offset + width*u)^n.
    return [comb(n, i) * offset ** (n - i) * width**i for i in range(n + 1)]


def _field(record: dict, axis: str) -> Poly:
    result = {k: Q(0) for k in basis(5)}
    for n in range(1, 6):
        for j in range(n + 1):
            a = Q.from_float(float.fromhex(record[f"C{axis}{n}{j}"])) * 20
            for i, c in enumerate(_power(j, -2047, 4095)):
                for k, d in enumerate(_power(n - j, -1023, 2047)):
                    result[i, k] += a * c * d
    return result


def fields() -> tuple[dict[str, Poly], dict[str, Poly]]:
    checked(PACKET / "PROTOCOL.md", PROTOCOL_HASH)
    raw = json.loads(checked(PACKET / "coefficients.json", SOURCE_HASH))
    main, control = {}, {}
    for channel in CHANNELS:
        pre, post, later = (
            _field(raw[key]["coefficients"][channel], channel[1])
            for key in ("pre", "post", "control")
        )
        main[channel] = subtract(post, pre)
        control[channel] = subtract(later, post)
    return main, control
