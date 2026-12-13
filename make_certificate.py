"""Untrusted witness search. Only verify_certificate.py is part of proof replay."""

import numpy as np

from verify_certificate import (
    F,
    Path,
    S,
    X,
    cover,
    json,
    model,
    picheck,
    slope,
    switches,
    target,
    value,
)


def witness(m, x):
    M = np.array(value(model(m)[0], x), dtype=float) / float(S)
    v = np.linalg.eigh(M)[1][:, -1]
    return [int(round(z * 10**15)) for z in v]


def partition(a, b, m, depth=0):
    c = (a + b) / 2
    v = witness(m, c)
    try:
        cover(a, b, m, v)
        return [[str(b), v]]
    except ValueError:
        if depth > 30:
            raise
        return partition(a, c, m, depth + 1) + partition(c, b, m, depth + 1)


(a, b), (c, d) = switches
data = dict(pi=witness(-3, F("2.46740110027233965470862275")), ties=[], cells=[])
picheck(*target, data["pi"])
for i, (l, u) in enumerate(switches):
    m = -i - 1
    v, w = [witness(k, (l + u) / 2) for k in (m, m - 1)]
    print(slope(l, u, m, v, -1), slope(l, u, m - 1, w, 1))
    cover(l, u, m, v, m - 1)
    data["ties"].append([v, w])
for l, u, m in [(F(0), a, -1), (b, c, -2), (d, X, -3)]:
    region = partition(l, u, m)
    print(m, len(region))
    data["cells"].append(region)
Path("certificate.json").write_text(json.dumps(data, sort_keys=True) + "\n")
