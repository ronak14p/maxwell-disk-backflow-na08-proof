# Prior art for Sharp Maxwell Disk Backflow Bounds at NA 0.8

Literature search of 12 December 2026. The search is bounded by indexing, the query vocabulary and access. A theorem about literature priority does not follow from a search. The claimed contribution is the specific certified result on page 1, conditional only on the mathematical definitions and the correctness of the proof. Priority remains provisional.

## Triage and search sequence

We prioritized signed axial flow because unrestricted Maxwell cone spectra give an exact disk kernel and positive normalization without a material fit or a ray-model discretization. Before settling on this target we looked for existing backflow bounds, disk eigenproblems and counterexamples to novelty. The alternatives considered were material scattering bounds, which would need a separate realization and passivity analysis, and caustics, which depend sharply on source and surface conventions. Neither was developed into a separate claim.

Initial API calls used each of the phrases “optical backflow”, “Poynting vector optimization focal plane” and “maximum energy backflow” in that order (suffixes 0, 1, 2).

- arXiv export API, https://export.arxiv.org/api/query with search_query=all:"PHRASE" and max_results=15. Returned 6, 0, 0 entries. The empty narrow searches alone carry little weight.
- OpenAlex, https://api.openalex.org/works with search=PHRASE and per_page=20.
- Crossref, https://api.crossref.org/works with query.title=PHRASE and rows=20. The third query initially returned HTTP 429. A later retry delivered the 20 entries included in the index.
- Further OpenAlex queries used per_page=12 with “energy backflow tightly focused”, “optical eigenmodes Poynting flux”, “optimal focused electric energy bounded regions”, “maximum electromagnetic backflow”. Additional Crossref lookups checked DOI metadata. A guessed page-number DOI for Li et al. returned 404. [PubMed](https://pubmed.ncbi.nlm.nih.gov/32672158/) identified the correct DOI 10.1364/OE.391398.
- Public full-text and abstract searches included “maximum optical backflow Poynting vector bounds optimal monochromatic beam finite aperture integrated reverse power”, “maximize power through circular disk plane optical eigenmodes focal region maximum poynting flux prolate Slepian electromagnetic waves optical concentration eigenvalue Urbach”, “Poynting backflow eigenvalue optical power electromagnetic limits backward energy flow integrated aperture focused optical beam maximum backflow”, and “optical backflow bound maximum possible electromagnetic backflow coefficient flux beam optimization backflow efficiency Poynting”. Further searches followed named papers, negative energy flow, optical eigenmode and integral-flow references.

The index SEARCH_INDEX.tsv lists response hashes, ranks, identifiers and titles, including noisy matches and duplicates. It is a search record, not a list of full-text reviews. The repository excludes third-party full texts and API responses. Search rankings can change.

## Background on backflow

Bracken and Melloy studied the maximum quantum probability backflow in [*J. Phys. A* **27**, 2197 (1994)](https://doi.org/10.1088/0305-4470/27/6/040). Berry linked this phenomenon to optical retro-propagation in [*J. Phys. A* **43**, 415302 (2010)](https://doi.org/10.1088/1751-8113/43/41/415302).

## Closest mathematical precedents

### On Maximum Focused Electric Energy in Bounded Regions

Jonas Teuwen and H. Paul Urbach, [arXiv:1801.02450v1](https://arxiv.org/abs/1801.02450v1). Full text checked in the abstract, disk reduction around Eq. 87, numerical results, figure captions, conclusion and discretization appendix.

The authors fix time-averaged power on the incident plane and optimize an electric-field quadratic observable in a bounded set. For a disk they decouple angular Fourier orders, use decay to address high orders and solve by numerical discretization. Their reported electric-energy candidates alternate between orders 0 and 1. Examples include order 1 at NA 0.95 and radius 0.5λ and coexisting solutions at NA 0.95 and radius 1.753656λ. This is strong precedent for sector transitions. Their eigenproblem uses a positive electric intensity and does not supply the minimum of the signed longitudinal Poynting integral. The present result resolves a different indefinite problem, including proof of exactly two transverse crossings on a specified interval. Angular labels should always be read in the basis of the respective paper.

### Optical Eigenmodes

M. Mazilu, J. Baumgartl, S. Kosmeier and K. Dholakia, [arXiv:1010.3491v2](https://arxiv.org/abs/1010.3491v2), [Optics Express 19, 933](https://doi.org/10.1364/OE.19.000933). Full text checked at Eqs. 1–3, optical measures, applications and conclusion.

The extremal eigenvectors of a finite Hermitian optical measure optimize that measure at fixed coefficient norm. This already supplies the key finite-dimensional variational principle, including minimization. A restricted basis can miss competitors. The added evidence needed here is a two-sided continuum comparison including all angular orders and all radii, with a physical power metric. No original claim is made for the Rayleigh principle, optical eigenmodes or the idea of optimizing flux.

## Closest physical precedents

- [Stafeev, Kozlova and Kotlyar, Photonics 8, 301](https://doi.org/10.3390/photonics8080301). Full text checked at Eqs. 7–11 and Fig. 1. A limiting grazing ring produces a J₂² minus J₀² profile with reported ratio 5:1 for opposite peak flows. The paired orders are prior art. That illumination is singular and outside the specified cone. Its local ratio is incommensurate with a signed disk integral divided by plane power.
- [Saari and Besieris, Photonics 11, 1129](https://doi.org/10.3390/photonics11121129). Full text checked around Eqs. 13–14 and Fig. 9b. Integrated positive and negative flows of specified needle pulses address an important related question using a different integration domain, normalization and field class.
- [Guo et al.](https://doi.org/10.3389/fphy.2026.2015542) discuss on-axis selection and off-axis annular behavior for cylindrical vector vortex beams. [Li et al.](https://doi.org/10.1364/OE.391398) tune the axial sign for specific polarization charges. [Ring apertures](https://doi.org/10.1016/j.optcom.2019.05.057) extend the negative region in depth. These comparisons use public article excerpts and abstracts.
- Related experimental, vortex, paraxial and two-dimensional papers in the manuscript table were screened at title, abstract or accessible excerpt level. [Urbach and Pereira](https://doi.org/10.1103/PhysRevA.79.013825) concern a focal electric component. [Near-field backflow](https://doi.org/10.1088/2040-8986/ab0a54) includes particular spectra. [Maximal free-space concentration](https://doi.org/10.1103/PhysRevApplied.14.014007) addresses focal intensity under spot constraints. None of these results was used as an upper bound in the proof.
