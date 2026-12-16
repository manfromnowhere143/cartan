# Observations after repair · source ledger

16 December 2026 · [Selection and timing](PROTOCOL.md) ·
[Search diagnostic](../../decisions/ADR-020.md)

## What changed on the telescope

[NASA's servicing chronology](https://science.nasa.gov/mission/hubble/observatory/missions-to-hubble/servicing-mission-4-timeline-non-interactive-full-text/)
places work on the Advanced Camera for Surveys on the third spacewalk.
[ACS Instrument Handbook §2.1](https://hst-docs.stsci.edu/acsihb/chapter-2-considerations-and-changes-after-sm4/2-1-sm4-repair-of-acs)
identifies the replacement electronics and low-voltage power supply on
16 May 2009 and the different outcomes of the two channels. It also
records earlier failures. The instrument was serviced in a mission that
changed other systems. No measured support displacement or independently
timed camera handover is provided by these sources.

The [calibration ledger](../calibration-transfer/SOURCES.md) fixes both
F606W models, the coefficient ordering, dates and direct file hashes.
Both tables are later reconstructions for different eras. Their difference
alone cannot identify a physical cause. The tabulated linear terms
are fixed. A fresh affine transformation absorbs changes of pointing,
orientation, scale and linear skew in the mapped coordinates. The
comparison tests what remains. We kept the full unaligned and delivered
transforms separately. The initial observing program is outside the
47 Tuc test in ACS ISR 2020-09. This does not establish independence
from every calibration input.

## Reconstructing the sample

We use NASA/ESA Hubble Space Telescope observations from program 11586,
PI Aaron Dotter, retrieved from the [European Hubble archive](https://hst.esac.esa.int/).
[STScI](https://archive.stsci.edu/publishing/mission-acknowledgements)
is operated by AURA under NASA contract NAS5-26555. No collaboration or
endorsement is implied.

Dotter, Sarajedini and Anderson (2011), [§2 and Table 1](https://arxiv.org/pdf/1106.4307#page=4),
give the target sequence and exposure times by filter. The article at
the journal landing page was unavailable to the reference reader. The
open paper supplied the observing log. We did not use the authors'
photometry to measure astrometric accuracy.

A preliminary archive search used the cuts in [program.sql](program.sql)
with the proposal line replaced by `and a.start_time_mjd>=53005 and
a.start_time_mjd<55927`. It returned 7,210 F606W product rows. We looked
for overlapping pointings and programs containing multiple clusters with
repeated exposures. The testing population is one deliberately chosen
program. We then submitted the retained query to [EHST TAP](https://hst.esac.esa.int/tap-server/tap/sync)
with REQUEST=doQuery, LANG=ADQL, FORMAT=csv and MAXREC=40000. The
[35 rows](frames.csv) match all F606W entries in Table 1. These do not
include the separate F814W observations. For each artifact request
[the product](https://hst.esac.esa.int/tap-server/data?RETRIEVAL_TYPE=PRODUCT&ARTIFACTID=jb1604kxq_flc.fits)
by replacing ARTIFACTID with the exact value in its row. Retain the
gzip transport bytes. Reductions or packaging can change.

We reused the post-repair empirical PSF, the unaligned solution definition,
and the midpoint motion and parallax convention from the
[previous image study](../exposure-replay/SOURCES.md). Release date,
processing date and exposure end answer three different questions.
A recent reduction may include a fit to Gaia EDR3. DR3 reuses that
astrometry. Even where the additional fit is excluded, the instrument
model, selection window and archive calibration can influence association.

## Separate reference fields

[Gaia DR3](https://www.cosmos.esa.int/gaia) is a European Space Agency
mission product processed by [DPAC](https://www.cosmos.esa.int/web/gaia/dpac/consortium)
with funding from national institutions, in particular participants in
the Gaia Multilateral Agreement. Six separate cones use each target's
first archived pointing as printed in [catalogs.json](catalogs.json).
The list contains the count and SHA-256 of each raw CSV. The 4,023
returned entries precede removal of duplicate-source flags and missing
parameters. Two HTTP 503 responses cleared on retry. Separate counts
matched all six queries.

At [Gaia TAP](https://gea.esac.esa.int/tap-server/tap/sync) request CSV
with MAXREC=30000, LANG=ADQL and REQUEST=doQuery. Substitute the two
decimal literals in place of RA0 and DEC0. For the count query replace
the select list including TOP with COUNT(*) and omit ORDER BY.

```sql
SELECT TOP 30000 source_id,ref_epoch,ra,dec,parallax,pmra,pmdec,ra_error,dec_error,parallax_error,pmra_error,pmdec_error,ra_dec_corr,ra_parallax_corr,ra_pmra_corr,ra_pmdec_corr,dec_parallax_corr,dec_pmra_corr,dec_pmdec_corr,parallax_pmra_corr,parallax_pmdec_corr,pmra_pmdec_corr,ruwe,phot_g_mean_mag,duplicated_source
FROM gaiadr3.gaia_source
WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',RA0,DEC0,0.064))
  AND phot_g_mean_mag BETWEEN 14 AND 20
  AND ruwe<1.4 AND pmra IS NOT NULL AND pmdec IS NOT NULL
ORDER BY source_id
```

Consult the [source columns and units](https://gea.esac.esa.int/archive/documentation/GDR3/Gaia_archive/chap_datamodel/sec_dm_main_source_catalogue/ssec_dm_gaia_source.html),
[DR3 §4.1.7 on error propagation](https://gea.esac.esa.int/archive/documentation/GDR3/Data_processing/chap_cu3ast/sec_cu3ast_intro/ssec_cu3ast_intro_tansforms.html)
and [§4.5.7 on correlations](https://gea.esac.esa.int/archive/documentation/GDR3/Data_processing/chap_cu3ast/sec_cu3ast_quality/ssec_cu3ast_quality_corr.html).
The first coordinate and its motion are local east components. Propagate
the ten within-source correlations along with the five variances using
J C Jᵀ. Our [reduced model](../../../backend/servicing/sky.py) omits
perspective acceleration, the Hubble orbital parallax baseline, chromatic
bias and possible common systematic offsets. It cannot supply the
independent bound needed for the [recovery guarantee](../reference-loss/README.md).

## Interpretation

Exposure timing belongs to these six visits. Detection and validation
also take time. Neither actual processor latency nor the availability
of an incumbent is observed. Measured positions are conditional on
association and quality. All uncertainties in the [perturbation test](INFERENCE.md)
are sensitivity scales. No independently established absolute sky truth,
intervention effect, customer obligation or physical CARTAN trial follows.
