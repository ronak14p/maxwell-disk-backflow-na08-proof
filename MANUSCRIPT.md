# Sharp Maxwell Disk Backflow Bounds at NA 0.8

<div class="by">Ronak Patel   ·   Avon Labs   ·   December 13, 2026   ·   <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a></div>

**Abstract.** All constituent plane waves travel forward. How far below zero can their combined time-averaged power through a circular window fall? At numerical aperture 0.8 we certify the optimal angular sector for every radius up to 0.50329 wavelengths. Two changes of sector occur. At a radius of half a wavelength the largest reverse net power is about **0.134386%** of the incident power. We prove sharpness over arbitrary complex pupils of both polarizations by bounding a family of compact operators.

### Theorem 1  /  Disk backflow and its two transitions

Take monochromatic source-free vacuum fields with square-integrable transverse angular spectra on the forward cone cos θ ≥ 3/5, as specified on page 3. Let P be total axial power, a the radius of the disk in the plane z = 0, λ the wavelength, and

$$ x=(\pi a/\lambda)^2,\qquad B(x)=\max_{P>0}\frac{-\int_{\rho\leq a}S_z\,dA}{P},\qquad 0<x\leq 5/2. $$

The maximum is attained. For helicity h = ±1 write the pupil harmonic as exp(i h m φ) in the local helicity basis. The sole winning index m changes from **−1 to −2 to −3** at two transverse crossings, respectively,

$$ 0.93281566961 < x_1 < 0.93281566962,\qquad 2.28043745500 < x_2 < 2.28043745501. $$

Each winning radial eigenspace is simple per helicity. At a crossing exactly the two adjacent indices win. All maximizers are nonzero superpositions in the winning spaces. At **a = λ/2** we obtain

> **0.00134385988898 < B(π²/4) < 0.00134385988899.**

![Optimal sector curves](figures/branches.png)

<figcaption>Figure 1. Numerical branch maxima in percent of total power. Thick segments mark the certified winners. Dashed lines locate the two crossings approximately. The blue point marks the half-wave disk. The proof uses inequalities on whole intervals, independently of the plot.</figcaption>

<!-- page -->

## 1  /  What the literature already establishes

Bracken and Melloy studied the maximum quantum probability backflow in [*J. Phys. A* **27**, 2197 (1994)](https://doi.org/10.1088/0305-4470/27/6/040). Berry linked this phenomenon to optical retro-propagation in [*J. Phys. A* **43**, 415302 (2010)](https://doi.org/10.1088/1751-8113/43/41/415302).

The physical phenomenon and the variational method both have substantial precedents. The claim here is the **global sector classification, transverse crossings and sharp disk-flux enclosure** in Theorem 1. We found no previous value for this same optimum. The numbers below use other observables or admissible sets.

| Source and locator | Earlier result | Distinction for Theorem 1 |
|---|---|---|
| Mazilu et al. [arXiv:1010.3491](https://arxiv.org/abs/1010.3491), Eqs. 1–3, [Opt. Express 19, 933](https://doi.org/10.1364/OE.19.000933) | Quadratic optical measures on a finite family are extremized by Hermitian eigenvectors. | This principle is prior art. We need a continuum upper bound for an indefinite flux. |
| Teuwen & Urbach [arXiv:1801.02450](https://arxiv.org/abs/1801.02450), Eq. 87, Figs. 3–11 | Disk electric energy at fixed power. Numerical sectors ℓ = 0, 1, including a tie at NA 0.95 and radius 1.753656λ. | Closest geometry and power constraint. Electric energy is positive. Our signed axial power permits cancellation and different sectors. |
| Kotlyar et al. [Opt. Lett. 43, 2921](https://doi.org/10.1364/OL.43.002921) and [Laser Phys.](https://doi.org/10.1088/1555-6611/aae02f) | Reverse focal flux, including charge-two circular vortex illumination. | A local central reversal can miss the best integrated field. |
| Eliezer et al. [Optica](https://doi.org/10.1364/OPTICA.371494), [arXiv:1811.09163](https://arxiv.org/abs/1811.09163) | Experimental transverse optical backflow. | Different propagation component and measurement protocol. |
| Li et al. [Opt. Express 28, 18607](https://doi.org/10.1364/OE.391398) | Tuning on-axis flow by polarization modulation for charges ±2. | Our disk metric allows positive and negative annuli together. |
| Stafeev et al. [Photonics 8, 301](https://doi.org/10.3390/photonics8080301), Eqs. 9–11 and Fig. 1 | Grazing annulus, J₂² − J₀², reported 5:1 reverse/forward peak ratio. | A delta ring is outside our space. Peak ratios and disk power fractions cannot be ordered. |
| Saari & Besieris [Photonics 11, 1129](https://doi.org/10.3390/photonics11121129), Fig. 9b | Integral backward/forward flow ratios for needle pulses. | Sign-separated spatial integrals for particular pulses differ from a signed planar window. |
| Han et al. [Phys. Rev. A 111, 032206](https://doi.org/10.1103/PhysRevA.111.032206) and Guo et al. [Front. Phys.](https://doi.org/10.3389/fphy.2026.2015542) | Structured hybrid and cylindrical vector beams, including conditions for central or annular reversal. | We optimize over arbitrary polarizations and all harmonics. |
| [arXiv:2604.07089](https://arxiv.org/abs/2604.07089) and Radożycki [Phys. Rev. A](https://doi.org/10.1103/qpvp-djxn) | Orbital and spin flow in a 2D field, and polarization in paraxial beams, respectively. | The cone here is three-dimensional and fully vectorial. |

### Search boundary

We queried arXiv, OpenAlex, Crossref and the public literature, then inspected the closest formulas and numerical claims. The accompanying search record distinguishes full-text checks from abstract screening. Priority is provisional. No improvement factor over a named prior bound is claimed.

<!-- page -->

## 2  /  From Maxwell fields to radial operators

Use phasors with time factor exp(−iωτ), vacuum impedance Z and wavenumber k = 2π/λ. Write φ<sub>k</sub> for the spectral azimuth (φ in Theorem 1) and φ for the spatial observation azimuth. Put t = cos θ, q = √(1 − t²), d = (q cos φ<sub>k</sub>, q sin φ<sub>k</sub>, t), and use the usual spherical unit vectors. For h = ±1 let e<sub>h</sub> = (e<sub>θ</sub> + ih e<sub>φ<sub>k</sub></sub>)/√2. Our electric field is the sum over h of

$$ \mathbf{E}_h(\mathbf{r})=\frac{1}{2\pi}\int_{3/5}^{1}\int_0^{2\pi} F_h(t,\phi_k)\,\mathbf{e}_h\, e^{ik\mathbf{d}\cdot\mathbf{r}}\,d\phi_k\,dt,\qquad \mathbf{H}_h=-ih\mathbf{E}_h/Z. $$

The magnetic relation follows from d × e<sub>h</sub> = −ih e<sub>h</sub>. Require F<sub>h</sub> in L²(dt dφ<sub>k</sub>). The two polarizations span the transverse plane for almost every direction. The cone avoids grazing, so the change between solid-angle and planar spectral measures is nonsingular.

### Total power and the sign of the local flux

The two helicities have zero cross term in S = Re(E × H<sup>∗</sup>)/2 because the mixed vector products enter with opposite signs after taking the real part. In laboratory circular axes u<sub>s</sub> = (x̂ + is ŷ)/√2, s = ±1, the contribution to 2ZS<sub>z</sub> is hs times the squared modulus of the corresponding electric component. Indeed, u<sub>s</sub> × u<sub>s</sub><sup>∗</sup> = −is ẑ. Its plane-wave coefficient is

$$ \mathbf{u}_s^*\cdot\mathbf{e}_h=\frac{1}{2}(t+sh)e^{-is\phi_k},\qquad \sum_{s=\pm1}hs\,(t+sh)^2/4=t. $$

Planar Plancherel with transverse wavevector area k²t dt dφ<sub>k</sub> thus gives **2Zk²P = Σ‖F<sub>h</sub>‖²**. The factor t in flux cancels one inverse Jacobian. This identity fixes the normalization in the theorem.

### Angular diagonalization

Expand F<sub>h</sub> in exp(ihmφ<sub>k</sub>)/√(2π) with coefficients f<sub>hm</sub>(t). Angular integration uses the Fourier coefficient i<sup>ℓ</sup>J<sub>ℓ</sub>(kρq) exp(iℓφ) of a plane wave at observation angle φ, with ℓ = hm − s. Different m are orthogonal on every full circle for each s. Put σ = −hs, n = |m + σ|, w<sub>σ</sub> = (1 − σt)/2, and u = ρ/a. Signs from negative orders disappear after squaring. For unit radial f define

$$ \langle f,A_m(x) f\rangle=\sum_{\sigma=\pm 1}\sigma\int_0^1 u\,\left|\int_{3/5}^1 w_\sigma(t)J_{|m+\sigma|}(2\sqrt{x}\,u q)f(t)\,dt\right|^2du. $$

For clarity, angular integration leaves the radial field in each circular component with a prefactor of modulus 1/√(2π). Integration in φ cancels its squared modulus. Thus with the disk denoted by D the exact identity before optimization is

$$ -2Zk^2\int_D S_z\,dA=4x\sum_{h,m}\langle f_{hm}, A_m(x) f_{hm}\rangle . $$

The area scale k²a² is 4x. Dividing by the total power gives a weighted average of sector quotients. Equality requires every occupied sector to win and each occupied radial vector to be maximizing. Therefore B(x) = 4x sup<sub>m</sub> λ<sub>max</sub>(A<sub>m</sub>), using spectral supremum. Each operator is a difference of two compact Gram operators with continuous kernels. A positive winning eigenvalue will imply attainment. Angular sums follow by L² approximation since restriction to the disk is bounded.

<!-- page -->

## 3  /  A finite certificate for an infinite pupil

### Eliminating infinitely many angular orders

The Poisson integral for J<sub>n</sub> gives |J<sub>n</sub>(z)| ≤ (|z|/2)<sup>n</sup>/n! for real z and integer n ≥ 0. This follows by bounding the characteristic function of the normalized weight (1 − y²)<sup>n−1/2</sup> on [−1,1] by one. Drop the negative term, apply Cauchy–Schwarz, and use xq² ≤ 8/5 and ∫w<sub>+</sub>² dt = (2/5)³/12. For n = |m + 1| ≥ 3,

$$ \sup\operatorname{spec} A_m\leq \frac{(2/5)^3}{12}\,\frac{(8/5)^n}{(n!)^2(2n+2)}<8\cdot 10^{-5}. $$

The majorant decreases from n = 3. We will beat this uniform bound with an explicit pupil on every cell. Only **m = −3, −2, −1, 0, 1** remain.

### Bessel products and rational moments

For each sign take n = |m + σ| and g<sub>σi</sub> = w<sub>σ</sub> q<sup>n+2i</sup>. Use the convergent expansion

$$ J_n(2\sqrt{x}\,u q)=\sum_{i=0}^{\infty}\frac{(-1)^i\,x^{n/2+i}(u q)^{n+2i}}{i!\,(n+i)!}. $$

Multiply the two factors and integrate the power of u. The contribution indexed by i,j ≥ 0, with d = n + i + j, is the rank-one operator

$$ \frac{\sigma(-1)^{i+j}x^d}{(2d+2)\,i!\,(n+i)!\,j!\,(n+j)!}\ g_{\sigma i}\otimes g_{\sigma j}^{*}. $$

Keep 0 ≤ i,j < 15. For a pair of features with total exponent 2l and signs σ,τ the inner product is ∫(1 − σt)(1 − τt)(1 − t²)<sup>l</sup> dt / 4. The exponent is even by parity. Expand binomially using moments [1 − (3/5)<sup>r+1</sup>]/(r+1). The verifier factors the rational Gram matrix G = LDLᵀ, checks positive pivots and reconstructs G. The rows of L√D are the feature coordinates in an orthonormal basis. The truncated operator is a 30 × 30 polynomial of degree at most 32, extended by zero on the complement. Explicitly, stack the features in order of increasing i with + before −. Multiplying that column by D<sup>−1/2</sup>L<sup>−1</sup> produces the orthonormal functions in which each witness is expressed.

### Uniform error including the derivative at x = 0

Set X = 5/2, b<sub>i</sub> = (8/5)<sup>i</sup>/(i!)². In the product bound, use q ≤ 4/5, ‖w<sub>σ</sub>‖ ≤ 1, (n+i)! ≥ n! i!, and (8/5)<sup>n</sup>/(n!)² ≤ 2. Each term has norm at most 2b<sub>i</sub>b<sub>j</sub>, its derivative at most the same times d/X. This bounds the derivative of the product even at zero.

Let T,U be the tails from i = 15 of Σb<sub>i</sub>, Σi b<sub>i</sub>, and B₀,U₀ the full sums. Geometric majorants give T ≤ b₁₅/(1−r) and U ≤ b₁₅[15+r/(1−r)]/(1−r), r = (8/5)/16². Counting two signs and either omitted index, the errors are at most 8TB₀ and 8[(4T+U)B₀+TU₀]/X. Each is below 5 × 10⁻¹⁹. The same estimates justify termwise differentiation.


<!-- page -->

## 4  /  Certifying a continuum of radii

### Polynomial and endpoint enclosures

Write C<sub>m</sub>(x) for the matrix polynomial after rounding coefficients toward zero to multiples of 1/S, S = 10⁴². The verifier takes integer square roots of squared scaled coefficients and restores the sign. At a rational point let M<sub>m</sub> be the Horner value, flooring each product to that mesh. T<sub>m</sub> is the same evaluation of C′<sub>m</sub>. Here and below, M = M(c) and T = T(c) denote the rational matrices obtained by scaling the integer arrays at c in <code>verify_certificate.py</code> by 1/S. Keep the extension by zero throughout.

For a symmetric matrix, the maximum absolute row sum bounds the operator norm. Hence a uniform allowance for coefficient error and Horner error together, for either the polynomial or its derivative, is

$$ \frac{60}{S}\sum_{d=0}^{32}(d+1)X^d < 5\cdot 10^{-19}. $$

Indeed each coefficient entry costs at most one unit, multiplied by d on differentiation. Each Horner stage adds at most one unit propagated by the remaining powers of x. Thus **ε = 10⁻¹⁸** covers series, coefficient and endpoint errors together. Define H<sub>m</sub> as the sum of the absolute row-sum norms of the coefficients of C″<sub>m</sub>, each weighted by X to its degree.

### Why a finite list of inequalities suffices

On [a₀,b₀] of length L the true operator differs from the chord of its two computed endpoint matrices by at most

$$ e_m=\varepsilon+H_m L^2/8. $$

Apply the scalar linear interpolation remainder to each unit-vector quadratic form of C<sub>m</sub>, then take the supremum. The remaining terms are the series and rounding allowances above. This argument needs no assumption about the curvature of the eigenvalue.

For a proposed winner w, use one nonzero integer vector v throughout the cell. Write Q = vvᵀ/(vᵀv). At each endpoint compute l = tr(QM<sub>w</sub>) − e<sub>w</sub>. The verifier requires

$$ l>8\cdot10^{-5},\quad M_m+e_m I\prec lI\quad(m\ne w),\quad M_w-Q+e_w I\prec lI. $$

Here m ranges over retained competitors. Inside a transition bracket we temporarily omit the other contender. The verifier also requires l > e<sub>m</sub> in each comparison, so all inequalities extend to the zero complement.

Interpolate the two values of l. The Rayleigh quotient of v stays at least this high, every retained competitor stays strictly below, and the high orders are excluded by page 4. On the orthogonal complement of v the rank-one penalty vanishes. The min–max principle therefore puts the second spectral value strictly below the lower bound. This proves simplicity without estimating an eigenvector by floating point.

### Integer positive definiteness test

For a pivot p > 0 and column c, subtract floor(c<sub>i</sub>c<sub>j</sub>/p) entrywise and then subtract dI for the remaining dimension d. The result is a lower bound on the exact Schur complement because the error has row sums at most d in absolute value. Induct on pivots. The same safety margin handles the rational projector, and scalar shifts are floored. Acceptance certifies strict positivity.

<!-- page -->

## 5  /  Locating both crossings

The verifier checks an ordered cover from 0 to 5/2 with exact common endpoints. The normalized operators extend to zero, although the zero-area window is excluded from the theorem. Here I₁ and I₂ denote the closed decimal brackets on page 1.

| Region in x | Comparison cells | Result for m |
|---|---:|---|
| 0 to left endpoint of I₁ | 21 | −1 alone |
| I₁ | 1 | Only −1, −2 can win |
| Right endpoint of I₁ to left endpoint of I₂ | 42 | −2 alone |
| I₂ | 1 | Only −2, −3 can win |
| Right endpoint of I₂ to 5/2 | 18 | −3 alone |

### A sign test for the exact eigenvalue derivative

For each of the two contenders on each bracket let c be its midpoint and δ its half-length. Suppress the mode index. Set M = M(c), T = T(c), let v be the normalized witness, Q = vv<sup>∗</sup>, r = v<sup>∗</sup>Mv and η = ‖Mv − rv‖. Norms of finite matrices below can be replaced by the row-sum bound. Taylor's formula for the rounded polynomial gives

$$ \|A(x)-M\|\leq D=\varepsilon+\delta(\|T\|+\varepsilon)+H\delta^2/2,\qquad
\|A'(x)-T\|\leq\varepsilon+H\delta. $$

Here ε covers the endpoint and uniform errors as before. With g = 1/20000, replay checks r > g+D, M − Q ≺ (r − g)I and 2D < g. Therefore the top eigenvalue is at least r − D and the second at most r − g + D. In particular each contender has a simple leading eigenvalue. Project (A − rI)v onto the orthogonal complement of its top eigenvector u. The spectral theorem yields

$$ \sin\angle(u,v)\leq\frac{\eta+D}{g-D},\quad
|\lambda_1'(x)-v^*Tv|\leq 2\|T\|\frac{\eta+D}{g-D}+\varepsilon+H\delta. $$

Indeed a simple isolated eigenvalue of this analytic family is differentiable. Differentiating its normalized eigenvalue equation gives λ₁′ = u<sup>∗</sup>A′u. The trace norm of uu<sup>∗</sup> − vv<sup>∗</sup> is twice the sine of the acute angle, by diagonalizing in their span. Replay takes an upper rational square root for η.

For decreasing and increasing branches respectively, certified lower bounds on **−λ′ and +λ′**, in millionths, are **3074 and 170** on I₁, **525 and 43** on I₂. These are derivatives of A's leading value before multiplication by 4x. The two contenders exchange strict order at the endpoints by the adjacent cells. Hence they meet exactly once inside each bracket. The common positive factor 4x preserves transversality at equality. This proves the sector and multiplicity assertions.

### Degeneracy and polarization

The two helicities have identical radial problems under m = hℓ for pupil harmonic ℓ. They give two independent complex directions for every winning m. At a tie the maximizing space therefore has complex dimension four, and elsewhere it has dimension two. This count allows coherent mixtures because the flux form already separates the helicities.

<!-- page -->

## 6  /  The half-wave disk

For π use 16 arctan(1/5) − 4 arctan(1/239). The tangent addition rule and the first-quadrant range give this identity. For each arctangent, 20 alternating terms give a lower bound, and adding the next term gives an upper bound. Squaring the positive π bounds and dividing by four gives [l,u] strictly inside the last region. Put

$$ x_0=2.46740110027233965470862275,\qquad e=\varepsilon+\max(|l-x_0|,|u-x_0|)\sum_j\|[x^j]C'_{-3}\|_\infty X^j. $$

For M = M<sub>−3</sub>(x₀) this bounds the operator error at π²/4. With Q from the half-wave witness and L,U the decimal limits in Theorem 1, replay proves

$$ 4l\,[\operatorname{tr}(QM)-e]>L,\qquad (U/(4u)-e)I-M\succ 0. $$

The first inequality exhibits a finite pupil attaining more than L. The second excludes every radial field above U in this sector. Together with the preceding classification these inequalities complete the proof. □

![Pupil and annular distribution](figures/pupil.png)

<figcaption>Figure 2. Numerical half-wave solution for h = +1 and m = −3. The real pupil has unit L²(dt) norm. Panel B shows −2πλρ S<sub>z</sub>/P in percent. The shaded area integrates to the reverse fraction in percent. The profile illustrates a single fixed field, whereas Figure 1 reoptimizes at each radius.</figcaption>

### Physical reading

At a radius of λ/2, a beam carrying 1 W can direct just under 1.344 mW of net power backward through the disk in this model. Conservation requires the rest of the plane to carry the corresponding excess forward. The optimizing sector has transverse orders 2 and 4, so its transverse electric field vanishes on axis. In the numerical profile of Figure 2B, the optimal m = −3 half-wave pupil gives strictly negative S<sub>z</sub> for 0 < ρ ≤ λ/2, first turning positive outside the disk (ρ > λ/2, beyond the plot). A search requiring strong reversal at the center would exclude this solution.

For small windows the low-order reverse component benefits from J₀(0) = 1. As the radius grows the forward component also contributes. Higher orders delay that contribution, moving useful reverse flux out into an annulus. This interpretation motivates the angular comparison. The global bound itself follows from the operator inequalities.

<!-- page -->

## 7  /  Evidence and limits

### Reproducibility record

Proof repository (v1.0.0)  ·  [https://github.com/ronak14p/maxwell-disk-backflow-na08-proof](https://github.com/ronak14p/maxwell-disk-backflow-na08-proof)

The repository contains the rational witness data, proof checker, replay transcript, optional numerical scripts and manuscript source. Run <code>sha256sum -c SHA256SUMS.txt</code> and <code>python3 -I -B verify_certificate.py</code> in the repository root. The proof run needs only the Python standard library and the JSON witness. Integer and rational comparisons decide every acceptance test. Optimization flags do not disable the checks.

| Item | Result or status |
|---|---|
| Angular comparison | Analytic high-order bound and five retained modes |
| Radial approximation | 15 terms per sign, dimension 30, degree ≤ 32 |
| Uniform error | ≤ 10⁻¹⁸ for value and first derivative at computed points |
| Coverage | 81 ordinary closed cells plus two transition brackets |
| Negative controls | Eight deliberate failures rejected |
| Cartesian check | 0.0013438598889848 at all three resolutions, illustrative |

The controls raise the lower bound, lower the upper bound, shorten the Bessel series, reverse a derivative sign, substitute a poor pupil, claim a wrong sector, omit cells and offer an indefinite matrix. Each must fail its mathematical test. Hashes protect file integrity separately.

For a numerical check we solve the radial problem by Gauss–Legendre quadrature, reconstruct the electric plane waves in Cartesian coordinates and compute each magnetic wave by a cross product. Integrating Re(E × H<sup>∗</sup>)/2 with 80 azimuths and 32, 64 or 96 nodes in both t and radius gives the table entry. This reuses the numerically optimized spectrum. It tests signs and normalization through a second evaluation of the flux. The proof does not use this agreement.

### Scope and review

The disk is a mathematical window in an unperturbed vacuum field. A screen, material detector, scatterer or nearby interface can change that field. No absorption bound follows. We optimize the signed integral, allowing cancellations inside the disk. Integrating only the negative part, optimizing local speed or fixing one field for several radii would change the question.

The theorem assumes monochromatic propagation, an unrestricted complex pupil within NA 0.8 and finite plane power. It excludes evanescent waves, grazing singularities and pulses. No result is asserted for larger radii or other apertures. The reported digits enclose an ideal optimum and convey no experimental tolerance.

**Method and authorship.** Ronak Patel, Avon Labs. AI assisted with problem selection, literature search, derivation, programming, checks and writing. Independent cross-family AI verification included a separate Cartesian calculation and certificate replay. The reduction from Maxwell fields to finite inequalities is a written argument. The arithmetic checker verifies those inequalities. This preprint has no proof-assistant formalization or journal peer review. Priority remains provisional.
