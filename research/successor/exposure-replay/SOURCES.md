# Exposure replay · sources and provenance

15 December 2026 · [Decision and eligibility correction](../../decisions/ADR-017.md)
· [Protocol](PROTOCOL.md)

## Selection and product identity

We used NASA/ESA Hubble Space Telescope observations from programs 16525,
16973, 17336, 17656 and 17979. STScI, operated by AURA under NASA contract
NAS5-26555, provides the calibrated products. We retrieved them through the
[European Hubble Space Telescope archive](https://hst.esac.esa.int/).
See [mission credits](https://archive.stsci.edu/publishing/mission-acknowledgements).
No affiliation or endorsement is implied.

We sent ADQL to the [EHST TAP endpoint](https://hst.esac.esa.int/tap-server/tap/sync)
with request=doQuery, lang=ADQL and format=csv. The first observation query
used the same sky, time, instrument, filter and observation cuts below,
without the artifact join. Of 200 rows, 16 were public individual 30-second
entries. [All 16](exposures.csv) lack the required product. Here is the
corrected inventory query used for [products.csv](products.csv).

```sql
select a.observation_id,a.proposal_id,a.target_name,a.ra,a.dec,a.exposure_duration,a.start_time_mjd,a.release_date,a.members_number,a.calibration_level,f.artifact_id,f.size_uncompr
from ehst.archive as a
join ehst.artifact as f on a.observation_id=f.observation_id
where a.instrument_name='ACS/WFC'
  and 1=contains(point('ICRS',a.ra,a.dec),circle('ICRS',6.023625,-72.081283,0.4))
  and a.start_time_mjd>=59215
  and a.filter='F606W'
  and a.obs_type='HST'
  and f.archive_class='science'
  and (f.artifact_id like '%_flc.fits' or f.artifact_id like '%_flt.fits')
order by a.start_time_mjd,a.observation_id,f.artifact_id
```

Keep individual entries with empty members_number, released by 15 December,
whose artifact_id is exactly observation_id plus `_flc.fits`. The shortest
positive duration gives [frames.csv](frames.csv). Zero-second entries
cannot answer the imaging question. In archive order the two exposures with
the same first six identifier characters and identical pointing are a pair.
Request each named artifact once, resuming interrupted transfers by range,
using [the ESA product service](https://hst.esac.esa.int/tap-server/data?RETRIEVAL_TYPE=PRODUCT&ARTIFACTID=jelr02v5q_flc.fits)
as in [Astroquery's ESA adapter](https://github.com/astropy/astroquery/blob/main/astroquery/esa/hubble/core.py).
The service delivers gzip bytes. The manifest pins both transport and
unpacked FITS bytes. A later archive reduction needs its own identity.

The [ACS file description](https://hst-docs.stsci.edu/acsdhb/chapter-2-acs-data-structure/2-2-acs-file-structure)
and [ACS astrometry chapter](https://hst-docs.stsci.edu/acsdhb/chapter-5-acs-data-analysis/5-2-astrometry)
inform image, uncertainty, data quality, chip and distortion handling.
[DrizzlePac §4.5, especially Table 4.5](https://hst-docs.stsci.edu/drizzpac/chapter-4-astrometric-information-in-the-header/4-5-absolute-astrometry)
distinguishes the unaligned IDC solution from guide-star and fitted solutions.
The first engineering header contains both an unaligned distortion solution
and a relative fit to Gaia EDR3. OPUS lacks the required distortion correction.
Use the [full Astropy WCS transforms](https://docs.astropy.org/en/stable/api/astropy.wcs.WCS.html)
including lookup arrays. The [calibration ledger](../calibration-transfer/SOURCES.md)
documents shared 47 Tuc and Gaia work in ACS ISR 2020-09.

## Image model

[STScI ACS PSF library](https://www.stsci.edu/hst/instrumentation/acs/data-analysis/psf),
[post-SM4 F606W file](https://www.stsci.edu/files/live/sites/www/files/home/hst/instrumentation/acs/data-analysis/psf/_documents/STDPSF_ACSWFC_F606W_SM4.fits),
dated 13 March 2013 in its header. SHA-256
`6f0438f15faa7d6abe3924cc3b43073d8e46047a27abe96fbce6d2553c70a1d4`.
Bellini, Anderson and Grogin, [ACS ISR 2018-08](https://www.stsci.edu/files/live/sites/www/files/home/hst/instrumentation/acs/documentation/instrument-science-reports-isrs/_documents/isr1808.pdf),
§1 and Fig. 1, explain fourfold sampling, interpolation across position and
the limitations of a fixed library when focus changes. Anderson,
[ACS ISR 2022-02](https://www.stsci.edu/files/live/sites/www/files/home/hst/instrumentation/acs/documentation/instrument-science-reports-isrs/_documents/isr2202.pdf),
§4.1, describes fitting unsaturated sources in a small aperture and
assessing shape residuals. Our estimator fits a constant background jointly
and uses the supplied ERR plane. We did not run hst1pass. Cross-checked
grid indexing, the two halves and header coordinates against
[Photutils model_io](https://github.com/astropy/photutils/blob/main/photutils/psf/model_io.py)
(source inspected at SHA-256
`e464379a239e9059bd183031607b9d85a8b49771f414eed59cd6ef95f60d71ec`).

## Gaia

We use [ESA Gaia](https://www.cosmos.esa.int/gaia) DR3, processed by
[DPAC](https://www.cosmos.esa.int/web/gaia/dpac/consortium), funded by
national institutions including participants in the Gaia Multilateral
Agreement. [Gaia Collaboration, DR3 summary](https://www.aanda.org/articles/aa/pdf/forth/aa43940-22.pdf#page=7)
explains why DR3 and EDR3 astrometry cannot provide independent checks of
each other. [DR3 gaia_source definitions](https://gea.esac.esa.int/archive/documentation/GDR3/Gaia_archive/chap_datamodel/sec_dm_main_source_catalogue/ssec_dm_gaia_source.html)
specify epoch, proper motion convention and units. The COSMOS landing pages
were unavailable to the reference reader. The data model, summary and actual
archive responses were available.

[ESA Gaia TAP](https://gea.esac.esa.int/tap-server/tap/sync), REQUEST=doQuery,
LANG=ADQL, FORMAT=csv, MAXREC=50000. A separate count with the same WHERE
clause agrees with 15,246 distinct returned identifiers. The raw CSV has
SHA-256 `7be98503accc86b7b032f2e3fa196411933274490cd3f6f9895ac73c9637d530`.

```sql
SELECT TOP 50000 source_id,ref_epoch,ra,dec,ra_error,dec_error,parallax,pmra,pmdec,pmra_error,pmdec_error,ruwe,phot_g_mean_mag,duplicated_source
FROM gaiadr3.gaia_source
WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',5.70,-72.06,0.105))
  AND phot_g_mean_mag BETWEEN 14 AND 20
  AND ruwe<1.4 AND pmra IS NOT NULL AND pmdec IS NOT NULL
ORDER BY source_id
```

Source IDs are release-specific 64-bit integers. Retain derived measurements,
not a copy of either survey. Query responses can change. Replaying the
retained matched table is separate from re-extracting it from pinned inputs.
