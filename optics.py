"""Optional illustrations and Cartesian cross-check. No verifier imports."""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import MaxNLocator
from scipy.special import jv, roots_legendre

pi = np.pi


def rule(n):
    u, w = roots_legendre(n)
    return (u + 1) / 2, w / 2


def optimum(m, R, n=42):
    u, w = rule(n)
    t = 0.6 + 0.4 * u
    weights = 0.4 * w

    def K(sign):
        T = jv(abs(m + sign), np.outer(R * u, np.sqrt(1 - t * t))) * (1 - sign * t) / 2
        U = T * np.sqrt(np.outer(w * u, weights)) * R
        return U.T @ U

    vals, vecs = np.linalg.eigh(K(1) - K(-1))
    pupil = vecs[:, -1] / np.sqrt(weights)
    return vals[-1], t, weights, pupil * np.sign(pupil[-1])


def cartesian(t, w, f, r, nphi=80):
    # k=1, Z=1. Angular superposition is integrated directly along y=0.
    phi = 2 * pi * np.arange(nphi) / nphi
    c, s = np.cos(phi), np.sin(phi)
    q = np.sqrt(1 - t * t)
    wave = np.stack([np.outer(q, c), np.outer(q, s), np.outer(t, c * 0 + 1)], axis=-1)
    e = np.stack(
        [np.outer(t, c) - 1j * s, np.outer(t, s) + 1j * c, np.outer(-q, c * 0 + 1)],
        axis=-1,
    ) / np.sqrt(2)
    h = np.cross(wave, e)
    a = np.outer(w * f, np.exp(-3j * phi)) / nphi / np.sqrt(2 * pi)
    phase = np.exp(1j * np.outer(r, wave[:, :, 0].ravel()))
    E = phase @ (a[:, :, None] * e).reshape(-1, 3)
    H = phase @ (a[:, :, None] * h).reshape(-1, 3)
    return 0.5 * np.cross(E, H.conj())[:, 2].real


for n in [32, 64, 96]:
    B, t, w, f = optimum(-3, pi, n)
    u, v = rule(n)
    P = 0.5 * sum(w * f * f)
    estimate = -2 * pi**3 * sum(u * v * cartesian(t, w, f, pi * u)) / P
    print(f"n={n} radial={B:.16f} Cartesian={estimate:.16f} P={P:.16f}")
    if abs(estimate - 0.001343859888985) > 1e-13:
        raise ArithmeticError()
plt.rcParams.update(
    {
        "font.size": 9,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#8a959a",
        "axes.labelcolor": "#172f42",
        "text.color": "#172f42",
        "xtick.color": "#43546a",
        "ytick.color": "#43546a",
        "axes.titleweight": "bold",
        "axes.titlesize": 10,
        "legend.frameon": False,
    }
)
colors = ["#12685f", "#b94722", "#3b50a1"]


def save(fig, name):
    fig.savefig(
        "figures/" + name + ".png", dpi=320, bbox_inches="tight", pad_inches=0.04
    )
    plt.close(fig)


fig, ax = plt.subplots(figsize=(6.55, 2.83))
r = np.linspace(0.0001, np.sqrt(2.5) / pi, 350)
cuts = [0.307431273239, 0.480683494790]
for m, col in zip((-1, -2, -3), colors):
    y = 100 * np.array([optimum(m, 2 * pi * z, 28)[0] for z in r])
    ax.plot(r, y, color=col, lw=1.2, label="m = −" + str(-m))
    active = np.searchsorted(cuts, r) == -m - 1
    ax.plot(r[active], y[active], color=col, lw=2.8)
for z in cuts:
    ax.axvline(z, ls=(0, (3, 3)), lw=0.8, c="#8b8d96")
    ax.text(z - 0.006, 0.37, f"{z:.4f}", ha="right", fontsize=8)
ax.scatter([0.5], [B * 100], color=colors[2], s=23, zorder=4)
ax.set(
    xlim=(0, 0.514),
    ylim=(0, 0.401),
    xlabel="Disk radius  a / λ",
    ylabel="Reverse net power  (%)",
)
ax.set_axisbelow(True)
ax.grid(axis="y", lw=0.5, color="#dde3e6")
ax.legend(loc="upper left", bbox_to_anchor=(0, 1.20), ncol=3)
save(fig, "branches")
fig, axs = plt.subplots(1, 2, figsize=(6.6, 2.32), gridspec_kw={"wspace": 0.38})
a, b = axs
a.plot(t, f, color=colors[-1], lw=2)
a.set(
    title="A   Angular spectrum",
    xlabel="Direction cosine  t",
    ylabel="Amplitude  f(t)",
    xlim=(0.6, 1),
)
r = np.linspace(0, 0.54, 280)
dens = -100 * (2 * pi) ** 3 * r * cartesian(t, w, f, 2 * pi * r) / P
b.plot(r, dens, color=colors[-1], lw=1.6)
for mask, col in [(dens >= 0, colors[2]), (dens < 0, colors[1])]:
    b.fill_between(
        r, dens, 0, where=mask & (r <= 0.5), color=col, alpha=0.22, interpolate=True
    )
b.axvline(0.5, lw=0.8, ls="--", color="#555")
b.set(
    title="B   Annular contribution",
    xlabel="Radial coordinate  ρ / λ",
    ylabel="Reverse power  (% per λ)",
    xlim=(0, 0.55),
)
for ax in axs:
    ax.axhline(0, color="#778999", lw=0.7)
    ax.yaxis.set_major_locator(MaxNLocator(5))
save(fig, "pupil")
