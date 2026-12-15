"""Propose finite witnesses with SciPy. No floating-point result is trusted.

Run as a module; only this optional search command requires NumPy and SciPy.
The verifier neither imports nor calls it.
"""

import json
from fractions import Fraction as Q
from itertools import product

from .fields import SOURCE_HASH, PROTOCOL_HASH, basis, fields, evaluate
from .geometry import weights


def balance(atoms, degree):
    """Remove numerical moment defects with polynomial interpolation."""
    nodes = tuple((Q(i, 2), Q(j, 2)) for i, j in basis(degree))
    shape = weights(nodes, degree)
    if shape is None:
        raise ArithmeticError("Invalid interpolation basis")
    result = atoms.copy()
    for node, cardinal in zip(nodes, shape):
        delta = sum(w * evaluate(cardinal, p) for p, w in atoms.items())
        result[node] = result.get(node, Q(0)) - delta
    return [[str(x), str(y), str(w)] for (x, y), w in sorted(result.items()) if w]


def propose(field, degree):
    import numpy as np
    from scipy.optimize import linprog

    terms = basis(degree)
    sample = {
        p: evaluate(field, p) for p in product([Q(i, 16) for i in range(17)], repeat=2)
    }
    # Refine around occupied dual sites. This is a search heuristic. Only
    # the subsequent continuous enclosure can resolve missed extrema.
    for step in range(16):
        pts = sorted(sample)
        xy = np.array(pts, dtype=float)
        design = np.column_stack([xy[:, 0] ** i * xy[:, 1] ** j for i, j in terms])
        scale = 1e4
        f = np.array([float(sample[p]) * scale for p in pts])
        c = np.zeros(len(terms) + 1)
        c[-1] = 1
        rows = np.vstack((design, -design))
        problem = linprog(
            c,
            A_ub=np.column_stack((rows, -np.ones(len(rows)))),
            b_ub=np.concatenate((f, -f)),
            bounds=[(None, None)] * len(terms) + [(0, None)],
            method="highs-ds",
            options={"presolve": True, "threads": 1},
        )
        if not problem.success:
            raise ArithmeticError(problem.message)
        multipliers = problem.ineqlin.marginals
        net = multipliers[: len(pts)] - multipliers[len(pts) :]
        atoms = {p: Q(str(float(w))) for p, w in zip(pts, net) if w != 0}
        if not atoms:
            raise ArithmeticError("Need a nonzero dual witness")
        if step == 15:
            break
        increment = Q(1, 2 ** (step + 5))
        old = len(sample)
        for x, y in atoms:
            for dx, dy in product((-increment, Q(0), increment), repeat=2):
                p = x + dx, y + dy
                if p not in sample and all(0 <= v <= 1 for v in p):
                    sample[p] = evaluate(field, p)
        if len(sample) == old:
            break
    return {
        "polynomial": [str(Q(str(float(a))) / int(scale)) for a in problem.x[:-1]],
        "atoms": balance(atoms, degree),
    }


def proposals():
    from scipy.optimize import linprog
    import scipy
    import numpy

    main, _ = fields()
    return {
        "source": SOURCE_HASH,
        "protocol": PROTOCOL_HASH,
        "search": {
            "numpy": numpy.__version__,
            "scipy": scipy.__version__,
            "solver": linprog.__name__ + "/highs-ds",
        },
        "fits": {
            channel: {str(d): propose(p, d) for d in range(3)}
            for channel, p in main.items()
        },
    }


if __name__ == "__main__":
    print(json.dumps(proposals(), sort_keys=True, indent=2))
