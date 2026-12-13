# Sharp Maxwell Disk Backflow Bounds at NA 0.8

Ronak Patel · Avon Labs · December 13, 2026 · v1.0.0

[Read the preprint](maxwell-disk-backflow-na08.pdf) · [Manuscript source](MANUSCRIPT.md) · [Prior art](PRIOR_ART.md) · [Proof repository](https://github.com/ronak14p/maxwell-disk-backflow-na08-proof)

How much power can flow backward through a disk when every plane wave travels forward? At a radius of half a wavelength, the maximum reverse fraction of total axial power satisfies

**0.00134385988898 < B(π²/4) < 0.00134385988899.**

The maximizing angular index changes from −1 to −2 to −3 as the disk grows over 0 < (πa/λ)² ≤ 5/2. The theorem covers ideal monochromatic vacuum Maxwell fields with square-integrable transverse angular spectra on the forward cone at NA 0.8. It measures signed net flux through a mathematical window. A material detector can perturb that field.

## Replay the proof

Use Python 3.10 or later in this directory. The exact replay uses only the standard library and the supplied witness data. It runs offline on a CPU.

```sh
sha256sum -c SHA256SUMS.txt
python3 -I -B verify_certificate.py > replay.out
diff -u REPLAY.txt replay.out
```

All three commands should exit with status zero. The expected [transcript](REPLAY.txt) includes 81 closed comparison cells, two crossing intervals and eight `REJECT` lines. Each rejection confirms that the checker caught a deliberately invalid input. The slope margins refer to the radial operators before multiplication by 4x. The final integer bounds use units of 10⁻¹⁴ of total axial power.

## What is checked

- [verify_certificate.py](verify_certificate.py) checks integer and rational inequalities using exact fractions and integer square roots. It recomputes the matrices and checks the cover, crossing derivatives and half-wave bounds.
- [certificate.json](certificate.json) supplies witnesses. Each ordinary cell stores its right endpoint and an integer vector. The left endpoint is inherited. The two crossing pairs give midpoint vectors for the decreasing and increasing branches, in that order. The `pi` vector supports the half-wave lower bound. Page 4 defines their common basis convention.
- The manuscript gives the Maxwell reduction, analytic estimates and argument connecting these finite tests to the continuum. The checker does not formalize those arguments in a proof assistant.
- [PRIOR_ART.md](PRIOR_ART.md) distinguishes full-text checks from screening. [SEARCH_INDEX.tsv](SEARCH_INDEX.tsv) records the literature queries’ results. Priority remains provisional.
- [SHA256SUMS.txt](SHA256SUMS.txt) covers every distributed repository file except itself.

## Optional numerical and rendering checks

[optics.py](optics.py) evaluates the flux independently of the verifier using Cartesian fields. [NUMERICAL.txt](NUMERICAL.txt) records the results at three quadrature resolutions. The two plots in [figures](figures/) illustrate the calculation. Figure 1 reoptimizes at each radius. Figure 2 follows a single half-wave pupil. Its pointwise sign profile is a numerical observation. The certificate concerns the integrated optimum.

Use a separate copy for regeneration because these commands overwrite artifacts. Install the packages in [requirements-optional.txt](requirements-optional.txt) in a Python environment with WeasyPrint system libraries, DejaVu Sans and Noto Serif. The optional tools were tested with Python 3.14.

```sh
export MPLBACKEND=Agg OPENBLAS_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=""
python3 optics.py
python3 render.py
python3 make_certificate.py
python3 -I -B verify_certificate.py
```

The witness generator uses floating-point linear algebra. Eigenvector signs and last digits may vary across systems. Replay the exact checks on any regenerated witness. PDF rendering may vary with installed fonts and libraries.

## Authorship and licensing

AI assisted with research, derivation, implementation, checking and writing. Independent cross-family AI verification included replay and a separate Cartesian calculation. This preprint has not undergone journal peer review.

The paper, figures, documentation and data are available under CC BY 4.0. The Python code is available under the MIT License. See [LICENSE](LICENSE).
