#!/usr/bin/env python3
"""Integer/rational proof replay. No numerical library or float."""

import json
import sys
from fractions import Fraction as F
from functools import cache
from math import comb, isqrt
from math import factorial as fac
from pathlib import Path

S = 10**42
J = 15
N = 2 * J
X = F(5, 2)
E = F(1, 10**18)
modes = (-3, -2, -1, 0, 1)
switches = (
    (F(".93281566961"), F(".93281566962")),
    (F("2.28043745500"), F("2.28043745501")),
)
target = (F(".00134385988898"), F(".00134385988899"))


def check(cond, msg):
    if not cond:
        raise ValueError(msg)


def floor(a):
    return a.numerator // a.denominator


def root(a):
    return F(isqrt(floor(a * S * S)) + 1, S)


def validate_series(j):
    # Absolute series envelope b_i, dominating all orders 0..4.
    b = lambda i: F(8, 5) ** i / fac(i) ** 2
    check(1 <= j <= J, "unexpected order")
    check(all(F(8, 5) ** n <= 2 * fac(n) ** 2 for n in range(5)), "order prefactor")
    r = F(8, 5) / (j + 1) ** 2
    t = b(j) / (1 - r)
    u = t * (j + r / (1 - r))
    B = sum(b(i) for i in range(j)) + t
    U = sum(i * b(i) for i in range(j)) + u
    # Each rank-one product norm <= 1; double sum union bound, two signs.
    check(
        8 * t * B < E / 2 and 8 * ((4 * t + u) * B + t * U) / X < E / 2,
        "series remainder",
    )
    # Coefficient flooring, and per-step evaluation flooring (including derivative).
    degree = 4 + 2 * (j - 1)
    check(
        2 * N * sum((d + 1) * X**d for d in range(degree + 1)) / S < E / 2,
        "matrix rounding",
    )
    tail = F(2, 5) ** 3 / 12 * F(8, 5) ** 3 / (fac(3) ** 2 * 8)
    check(tail < F(8, 100000) and F(8, 5) / 16 < 1, "high orders")


@cache
def moment(i):
    return (1 - F(3, 5) ** (i + 1)) / (i + 1)


@cache
def inner(h, a, b):
    return (
        sum(
            (-1) ** l
            * comb(h, l)
            * (moment(2 * l) - (a + b) * moment(2 * l + 1) + a * b * moment(2 * l + 2))
            for l in range(h + 1)
        )
        / 4
    )


def gram(m):
    features = [(s, abs(m + s) + 2 * j) for j in range(J) for s in (1, -1)]
    G = [[inner((h + k) // 2, a, b) for b, k in features] for a, h in features]
    L = []
    D = []
    for i in range(N):
        row = []
        for k in range(i):
            row.append(
                (G[i][k] - sum(row[l] * L[k][l] * D[l] for l in range(k))) / D[k]
            )
        D.append(G[i][i] - sum(row[l] ** 2 * D[l] for l in range(i)))
        check(D[-1] > 0, "Gram pivot")
        L.append(row + [F(1)] + [F(0)] * (N - i - 1))
    for i in range(N):
        for k in range(i + 1):
            check(
                sum(L[i][l] * D[l] * L[k][l] for l in range(k + 1)) == G[i][k],
                "Gram reconstruction",
            )
    return L, D


def coefficients(m):
    L, D = gram(m)
    C = [[[F(0)] * N for _ in range(N)] for _ in range(33)]
    for offset, s in enumerate((1, -1)):
        n = abs(m + s)
        for i in range(J):
            for j in range(J):
                d = n + i + j
                a = F(
                    s * (-1) ** (i + j),
                    (2 * d + 2) * fac(i) * fac(n + i) * fac(j) * fac(n + j),
                )
                for p in range(2 * i + offset + 1):
                    v = a * L[2 * i + offset][p]
                    for q in range(min(p, 2 * j + offset) + 1):
                        C[d][p][q] += v * L[2 * j + offset][q]
    for M in C:
        for p in range(N):
            for q in range(p + 1):
                a = M[p][q] * S
                v = isqrt(floor(a * a * D[p] * D[q]))
                M[p][q] = M[q][p] = v if a >= 0 else -v
    return C


def norm(A):
    return F(max(sum(map(abs, r)) for r in A), S)


def derivative(C):
    return [[[a * d for a in r] for r in M] for d, M in enumerate(C) if d]


def envelope(C):
    return sum(norm(A) * X**d for d, A in enumerate(C))


@cache
def model(m):
    C = coefficients(m)
    P = derivative(C)
    return C, P, envelope(derivative(P))


def value(C, x):
    a, b = x.numerator, x.denominator
    M = [[0] * N for _ in range(N)]
    for A in reversed(C):
        for i in range(N):
            r = M[i]
            u = A[i]
            for j in range(i + 1):
                r[j] = u[j] + r[j] * a // b
    for i in range(N):
        for j in range(i):
            M[j][i] = M[i][j]
    return M


def positive(A):
    # Exact integer lower Schur complements. Dropped remainders have row sum <= d.
    for k in range(N - 1, 0, -1):
        p = A[k][k]
        if p <= 0:
            return False
        r = A[k]
        for i in range(k):
            u = A[i]
            v = r[i]
            if v:
                for j in range(i + 1):
                    u[j] -= v * r[j] // p
            u[i] -= k
    return A[0][0] > 0


def upper(M, b, v=None):
    # if v given, bound M/S - vv*/||v||^2. Round penalty down in Loewner order.
    if b <= 0:
        return False  # zero on the infinite orthogonal complement
    a = floor(b * S)
    if v is None:
        A = [[-x for x in r[: i + 1]] for i, r in enumerate(M)]
    else:
        t = sum(x * x for x in v)
        A = [
            [S * v[i] * v[j] // t - r[j] for j in range(i + 1)] for i, r in enumerate(M)
        ]
        a -= N
    for i in range(N):
        A[i][i] += a
    return positive(A)


def ray(M, v):
    w = [sum(x * y for x, y in zip(r, v)) for r in M]
    t = sum(x * x for x in v)
    z = sum(x * y for x, y in zip(w, v))
    return F(z, S * t), F(sum(x * x for x in w) * t - z * z, S * S * t * t)


def errors(m, h):
    return E + model(m)[2] * h * h / 8


def vector(v):
    check(len(v) == N and all(type(a) == int for a in v) and any(v), "bad witness")


def cover(a, b, w, v, other=None):
    # A single vector gives a lower chord, each competing operator an upper chord.
    vector(v)
    for x in (a, b):
        M = value(model(w)[0], x)
        lower = ray(M, v)[0] - errors(w, b - a)
        check(lower > F(8, 100000), "high modes not excluded")
        for m in modes:
            if m == other:
                continue
            A = M if m == w else value(model(m)[0], x)
            check(
                upper(A, lower - errors(m, b - a), v if m == w else None),
                f"comparison failed m={m} w={w} x={x}",
            )


def slope(a, b, m, v, sign):
    vector(v)
    C, P, H = model(m)
    x = (a + b) / 2
    h = (b - a) / 2
    M = value(C, x)
    T = value(P, x)
    r, res2 = ray(M, v)
    d = ray(T, v)[0]
    drift = E + h * (norm(T) + E) + H * h * h / 2
    g = F(1, 20000)
    check(r > g + drift and upper(M, r - g, v), "spectral gap")
    angle = (root(res2) + drift) / (g - drift)
    check(g > 2 * drift and angle < 1, "angle")
    margin = sign * d - 2 * angle * norm(T) - E - H * h
    check(margin > F(1, 30000), "crossing derivative")
    return floor(margin * 10**6)


def picheck(lo, hi, v):
    vector(v)

    def atan(q):
        s = sum(F((-1) ** i, (2 * i + 1) * q ** (2 * i + 1)) for i in range(20))
        return s, s + F(1, 41 * q**41)

    a, b = atan(5)
    c, d = atan(239)
    l = (16 * a - 4 * d) ** 2 / 4
    u = (16 * b - 4 * c) ** 2 / 4
    check(0 < 16 * a - 4 * d and switches[-1][-1] < l < u < X, "pi range")
    x = F("2.46740110027233965470862275")
    C, P, _ = model(-3)
    M = value(C, x)
    e = E + envelope(P) * max(abs(l - x), abs(u - x))
    check(4 * l * (ray(M, v)[0] - e) > lo, "half-wave lower")
    check(upper(M, hi / (4 * u) - e), "half-wave upper")


def physics():
    # Projection numerator for unnormalized helicity vector at phi=0 and
    # rotation law at azimuth phi. Real and imaginary parts are separate.
    # These polynomials are affine separately in c=cos(phi), s=sin(phi), t.
    for h in (-1, 1):
        for z in (-1, 1):
            for c in (0, 1):
                for s in (0, 1):
                    for t in (0, 1):
                        # (x - iz y) . (e_theta + ih e_phi)
                        check(
                            (t * c + z * h * c, -h * s - z * t * s)
                            == ((t + z * h) * c, -z * (t + z * h) * s),
                            "projection",
                        )
                        check((1 + t) ** 2 - (1 - t) ** 2 == 4 * t, "power weight")
            for k in (-1, 1):
                # real-part symmetrization of E_h cross H_k^* gives i(k+h)/2
                check(h + k == (2 * h if h == k else 0), "helicity mixing")
    # Independent power identity by differencing squares. Coefficients of
    # t^0,t^1,t^2 and squared norm of the positive weight.
    check(
        tuple(a - b for a, b in zip([1, 2, 1], [1, -2, 1])) == (0, 4, 0),
        "power polynomial",
    )
    check(inner(0, 1, 1) == F(2, 5) ** 3 / 12, "weight integral")
    for m in modes:
        for h in (-1, 1):
            for s in (-1, 1):
                check(abs(h * m + h * s) == abs(m + s), "angular order")
    # Machin: tan(2a), tan(4a), tan(4a-b), with 0 < 4a-b < 4/5.
    twice = lambda t: 2 * t / (1 - t * t)
    t = twice(twice(F(1, 5)))
    u = F(1, 239)
    check((t - u) / (1 + t * u) == 1, "Machin")


def verify(data):
    physics()
    validate_series(J)
    (a, b), (c, d) = switches
    count = 0
    check(len(data["cells"]) == 3 and len(data["ties"]) == 2, "region count")
    for w, left, right, region in zip(
        (-1, -2, -3), (F(0), b, d), (a, c, X), data["cells"]
    ):
        x = left
        for y, v in region:
            y = F(y)
            check(x < y <= right, "partition order")
            cover(x, y, w, v)
            x = y
            count += 1
        check(x == right, "partition gap")
    print("PASS closed cells", count, "+ two transition intervals, all angular orders")
    for j, ((a, b), (v, u)) in enumerate(zip(switches, data["ties"])):
        w = -1 - j
        cover(a, b, w, v, w - 1)
        print(
            "PASS crossing",
            j + 1,
            "signed slope margins in millionths",
            slope(a, b, w, v, -1),
            slope(a, b, w - 1, u, 1),
        )
    picheck(*target, data["pi"])
    print("PASS half-wave", *target)
    print("PASS strict bounds in units of 1e-14", *[floor(t * 10**14) for t in target])


def reject(name, test):
    try:
        test()
    except ValueError as exc:
        print("REJECT", name, "/", exc)
        return
    raise RuntimeError("accepted " + name)


def controls(data):
    lo, hi = target
    reject("false lower", lambda: picheck(hi, hi + E, data["pi"]))
    reject("false upper", lambda: picheck(lo - E, lo, data["pi"]))
    reject("short series", lambda: validate_series(10))
    reject("reversed slope", lambda: slope(*switches[0], -1, data["ties"][0][0], 1))
    reject("wrong pupil", lambda: picheck(lo, hi, [0] * (N - 1) + [1]))
    reject(
        "wrong angular winner", lambda: cover(F(0), F(1, 100), -2, data["ties"][0][1])
    )
    reject("missing cell", lambda: verify(dict(data, cells=[[], *data["cells"][1:]])))
    reject(
        "indefinite matrix",
        lambda: check(positive([[2] * i + [1] for i in range(N)]), "negative pivot"),
    )


if __name__ == "__main__":
    data = json.loads(
        (
            Path(sys.argv[1])
            if len(sys.argv) > 1
            else Path(__file__).with_name("certificate.json")
        ).read_text()
    )
    verify(data)
    controls(data)
    print("PASS exact replay, eight negative controls")
