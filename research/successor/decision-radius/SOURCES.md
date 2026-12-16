# What the available methods establish

Review cutoff 16 December 2026. The starting point is the [original
inventory, exclusions, queries and acknowledgements](../servicing/SOURCES.md).
The [Gaia DR3](https://www.cosmos.esa.int/gaia) data used here were
processed by the [Data Processing and Analysis Consortium](https://www.cosmos.esa.int/web/gaia/dpac/consortium)
with funding from national institutions, especially those participating
in the Gaia Multilateral Agreement. See the [release paper](https://doi.org/10.1051/0004-6361/202243940)
and [credit instructions](https://gea.esac.esa.int/archive/documentation/GDR3/Miscellaneous/sec_credit_and_citation_instructions/).
Use the original DR3 observations throughout.

## The closest alternatives

* [Úbeda, Kozhurina-Platais and Bedin, ACS ISR 2013-03](https://www.stsci.edu/files/live/sites/www/files/home/hst/instrumentation/acs/documentation/instrument-science-reports-isrs/_documents/isr1303.pdf),
  §§2, 4–6, compare individual F606W frames with a 47 Tuc reference
  and measure time-dependent skew across servicing. A fresh affine fit
  absorbs linear changes. A good residual after fitting cannot establish
  unchanged hardware. The [ACS observing manual](https://hst-docs.stsci.edu/acsoam/phase-ii-program-development-and-design-issues/vii-reference-frames-high-precision-astrometry-and-point-spread-functions-psfs)
  also identifies shorter-term optical effects. The separate STScI
  distortion landing page was inaccessible to the reference reader.
* [GaiaHub](https://arxiv.org/pdf/2205.08009), §2, uses six-parameter
  frame alignment and iterative refinement of membership. [McKinnon
  et al., BP3M](https://arxiv.org/pdf/2310.20099v2), §§2–3, jointly
  estimate transformations and astrometry using Gaia priors, analytic
  conditional inference, sampling and outlier updates. This is the
  strongest joint inference alternative reviewed. It answers how to
  estimate better trajectories given observations. It changes the
  estimator and has no obligation to preserve a particular withheld
  sample, displaced control and decision at a deadline.
* [Arenberg, HWO servicing architecture](https://arxiv.org/pdf/2510.03214v1),
  §§3–5, includes observatory verification in the trade space. It supplies
  neither the trial limits here nor evidence of a specific requalification
  time. A timed acceptance test could distinguish upgrades whose eventual
  science performance is similar.

## Defining the uncertainty set

[Butkevich and Lindegren](https://arxiv.org/pdf/1407.4664v2), §5, eq. 59
and Appendix A, derive six-parameter propagation with perspective,
light time and covariance transport. [Gaia DR3 §4.1.7](https://gea.esac.esa.int/archive/documentation/GDR3/Data_processing/chap_cu3ast/sec_cu3ast_intro/ssec_cu3ast_intro_tansforms.html)
describes transformations and their limits. Reuse the five-parameter
observer model actually employed by the decision. Recompute the triad
on replay. No measured radial velocities or orbit-level observer model
enter this test.

[Vasiliev and Baumgardt](https://arxiv.org/pdf/2102.09568v3#page=5),
§3, eqs. 1–2 and Figs. 3–5, use globular clusters and larger-scale
constraints to model correlated errors. For separation t in degrees use
the sum of 50/(1+t/0.3) and 70 exp(−t/30−(t/50)²), multiplied by
max(1, min(G₁,G₂)−17) for parallax. For each proper motion use
400/(1+t/0.3) + 300 exp(−t/12). Both are in squared micro-units.
The fitted functions and a 20% formal-error inflation scenario cannot
bound tails in these selected fields. Small-scale calibration depends
on magnitude, crowding and the sample. [Gaia-CRF3](https://arxiv.org/pdf/2204.12574),
§§2, 4 and Appendix E, motivates separate orientation and spin checks.
Double counting a global floor in both a kernel and an independent
spin model would require additional evidence.

## Guarantees and experimental design

[Ben-Tal and Nemirovski](https://www2.isye.gatech.edu/~nemirovs/MOR_RCO_1998.pdf),
§§2–3, provide the relevant robust counterpart for ellipsoidal
uncertainty. For affine residuals a half-space support calculation or
minimum-norm projection already solves the conditional geometry.
[LAPACK's least-squares error analysis](https://netlib.org/lapack/lug/node83.html)
separates small backward error from sensitivity to geometry. Check
rank, condition, an independent solver and exact finite inequalities.
[Kiefer and Wolfowitz](https://doi.org/10.4153/CJM-1960-030-4), §2,
relate determinant and maximum prediction variance for a specified
linear design. A check excluded from the fit adds no design information
to the normal matrix. Its value here is testing a distinct location.
[CARTAN's earlier bound](../reference-loss/README.md) requires justified
input and approximation limits.

[Mao, Martin and Reich](https://arxiv.org/pdf/2006.15640v2), Lemma 1
and Theorems 1–2, rely on random locations or local infill with
regularity and continuity. [Lee, Barber and Willett](https://arxiv.org/pdf/2306.06342v4),
Definition 1 and Theorem 1, require exchangeability between groups and
within groups for marginal prediction on a new group. [Sen and Saha](https://arxiv.org/pdf/2610.10168),
Theorems 1 and 3, allow dependent sites through sequential whitening
under a centered continuous elliptical model with the right scatter,
and analyze misspecification. An input star covariance does not
establish that law for selected residuals after nonlinear matching.
None of these results alone controls false acceptance of an instrument
chosen after multiple tests.

The opportunity is to connect those established calculations to the
specific published decisions, actual repeated identities and raw
selection rules. No claim of priority or superiority follows.
