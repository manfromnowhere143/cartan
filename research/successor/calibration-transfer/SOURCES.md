# Calibration transfer · source ledger

Read 15 December 2026. The measurements and the instrument belong to other
teams. CARTAN uses a small part of three published fitted models in an
independent calculation.

## Instrument and reference data

S. L. Hoffmann and V. Kozhurina-Platais, [STScI ACS ISR 2020-09](https://www.stsci.edu/files/live/sites/www/files/home/hst/instrumentation/acs/documentation/instrument-science-reports-isrs/_documents/isr2009.pdf),
30 November 2020, §§1 and 4.1, Table 2. The team checked F606W observations of
47 Tuc against Gaia DR2 and examined a separate mosaic. Their three distortion
tables distinguish the pre-servicing solution from the two post-servicing
files. A later subarray change motivates the third file. The full-size
post-servicing polynomial is a useful negative control. We do not have
their catalogue comparisons as an independent per-star truth set.

| Regime | HST Calibration Reference Data System file | SHA-256 of 285,120 bytes |
|---|---|---|
| Pre-SM4 | [4bb1536oj_idc.fits](https://hst-crds.stsci.edu/unchecked_get/references/hst/4bb1536oj_idc.fits) | `8078ef8a34ecd186592f3ad08ca2c4818ced895c6c3b621944eb0377dcd8f782` |
| Post-SM4, earlier | [4bb1536cj_idc.fits](https://hst-crds.stsci.edu/unchecked_get/references/hst/4bb1536cj_idc.fits) | `9bef1901fdecff5c797e8b277870e16800a79b8f7703a06d23835dcdfbcf6ccf` |
| Post-SM4, later | [4bb1536mj_idc.fits](https://hst-crds.stsci.edu/unchecked_get/references/hst/4bb1536mj_idc.fits) | `fd8b8dc04ee08d3cf031dcc78da47a9a0bdd2e4cf4455e0fee72e2d5be4467b5` |

All three files were downloaded from CRDS. Inspected the primary headers,
column schema and full-frame row selectors before defining the comparison.
In binary table extension 1 the one-based rows 443 and 444 are the two
FORWARD, F606W, CLEAR2L, 4096 × 2048 records. Their shared reference point
is (2048, 1024) and SCALE is 0.05. NORDER is five. TDD_DATE differs between
the pre and post solutions. Our static comparison retains the linear terms
as tabulated, without evaluating either table at an invented observation date.

[ACS Instrument Handbook §10.4](https://hst-docs.stsci.edu/acsihb/chapter-10-imaging-reference-material/10-4-geometric-distortion-in-acs)
and [STScI distortion notes](https://www.stsci.edu/hst/instrumentation/acs/data-analysis/distortion)
describe the polynomial, filter-dependent residuals, detector grid and
time-dependent terms. The cause of the change in linear terms is unresolved.
The guessed direct URL for ISR 2015-06 was inaccessible in the web reader.
The 2020 report, handbook, actual files and implementation support the
comparison used here. We make no statement about the latest pipeline release.

[STWCS table reader](https://github.com/spacetelescope/stwcs/blob/76b335ef08741c50cf01744b764958a4bf925129/stwcs/distortion/mutil.py#L189-L245)
and [polynomial evaluation](https://github.com/spacetelescope/stwcs/blob/76b335ef08741c50cf01744b764958a4bf925129/stwcs/distortion/models.py#L144-L194)
at `76b335e` establish the indexing, reference subtraction and scale division.
We follow the arithmetic at unit output scale. Units below are nominal
rectified pixels. No absolute sky transform, detector stitching or physical
registration is inferred.

## Mathematical methods

* J. Titi and J. Garloff, [Reliable Computing 25 (2017), §3.1, equations 4–5](https://www-home.htwg-konstanz.de/~garloff/reliable-computing-25-pp-024-037.pdf).
  Tensor-product Bernstein coefficients enclose a polynomial on a box.
  A large coefficient need not occur at any point. Retain a separate lower witness.
* M. Dressler et al., [Optimization-Aided Construction of Multivariate Chebyshev Polynomials](https://arxiv.org/pdf/2405.10438), v3, 26 October 2024, Definition 1 and
  the following extremal signature criterion. Weighted point evaluations that
  annihilate the approximating space supply a lower bound. We need only the
  elementary inequality in the protocol, without claiming exact optimality
  or implementing their semidefinite hierarchy.
* [SciPy HiGHS dual simplex](https://docs.scipy.org/doc/scipy/reference/optimize.linprog-highs-ds.html),
  objective, inequality constraints and marginals, for candidate discovery.
  [Astropy FITS tables](https://docs.astropy.org/en/stable/io/fits/usage/table.html)
  for source extraction. Neither adapter supplies the mathematical verdict.

## Reading the numerical scale

In §4.1, Figure 3 and the accompanying text of [ACS ISR 2020-09](https://www.stsci.edu/files/live/sites/www/files/home/hst/instrumentation/acs/documentation/instrument-science-reports-isrs/_documents/isr2009.pdf),
the authors express the change in **average plate-scale residual** across
2,048 pixels as an improvement from 0.11 to 0.03 pixel. Their comparison
changed pipeline reference versions on real images and used a catalogue.
The newer solution still had a time trend in relative skew. Neither statistic
bounds the error of one matched point, establishes our reference placement,
or measures the difference between the two static fields used here.
