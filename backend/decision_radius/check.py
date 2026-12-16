"""Second path from extracted CSV and search counts, independent of the scorer."""

import csv
import hashlib
import io

import numpy as np

from backend.exposures.sample import require


def independent(table, meta, start):
    rows = list(csv.DictReader(io.StringIO(table.decode("ascii"))))
    results = {}
    a = n = b = m = 0
    for info in meta["chips"]:
        if info["state"] != "measured":
            continue
        normal = info["matches"]["score"]
        displaced = info["displaced"]
        a += normal.get("accepted", 0)
        n += sum(normal.values())
        b += displaced.get("accepted", 0)
        m += sum(v for k, v in displaced.items() if k != "outside_shift")
        fit, test = [], []
        for r in rows:
            if int(r["chip"]) != info["chip"]:
                continue
            role = (
                int.from_bytes(
                    hashlib.sha256(("cartan-017:" + r["source_id"]).encode()).digest(),
                    "big",
                )
                % 3
            )
            x, y = float(r["x_px"]), float(r["y_px"])
            edge = 32 * min(x, 4095 - x) < 4095 or 32 * min(y, 2047 - y) < 2047
            point = [
                float(r[k])
                for k in ("idc_east_mas", "idc_north_mas", "east_mas", "north_mas")
            ]
            if not role:
                test.append((point, (x >= 2047.5, y >= 1023.5), edge, r["source_id"]))
            elif not edge:
                fit.append(point)
        if len(fit) < 12 or len(test) < 8:
            continue
        x, y = np.hsplit(np.asarray(fit), 2)
        u, v = np.hsplit(np.asarray([r[0] for r in test]), 2)
        # Independent two-column QR after eliminating the intercept.
        q, r = np.linalg.qr(x - x.mean(axis=0))
        coef = np.linalg.solve(r, q.T @ (y - y.mean(axis=0)))
        errors = (u - x.mean(axis=0)) @ coef + y.mean(axis=0) - v
        i, j = np.unravel_index(abs(errors).argmax(), errors.shape)
        results[str(info["chip"])] = {
            "covered": len({r[1] for r in test}) == 4 and sum(r[2] for r in test) >= 2,
            "max_mas": float(abs(errors[i, j])),
            "id": test[i][3],
            "axis": "EN"[j],
        }
    good = a * m > 10 * b * n
    h = meta["headers"]
    end = round((h["EXPEND"] - start) * 86400, 6)
    accept = (
        end <= 900
        and good
        and len(results) == 2
        and all(v["covered"] and v["max_mas"] <= 25 for v in results.values())
    )
    return results, good, end, accept


def crosscheck(table, meta, start, decision):
    other, ctrl, end, accepted = independent(table, meta, start)
    require(ctrl == decision["control"]["passed"], "control disagreement")
    require(
        end == decision["end_s"] and accepted == decision["accept"],
        "decision disagreement",
    )
    require(other.keys() == decision["scores"].keys(), "missing independent fit")
    for key, record in other.items():
        require(
            record["covered"] == (decision["states"][key] == "covered"),
            "coverage disagreement",
        )
        require(
            abs(record["max_mas"] - decision["scores"][key]) < 1e-5,
            "residual disagreement",
        )
    return other
