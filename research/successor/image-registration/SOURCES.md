# What the reference systems actually establish

Reviewed 15 December 2026. These are published design references, operational
reports and methods. No outside team has assessed CARTAN. No private data,
flight results, failure rates or endorsements transfer to this study.

| Source and inspected location | Evidence and consequence | Limit |
|---|---|---|
| Choate, Rengarajan, Storey and Lubke, [Landsat 9 geometric commissioning](https://doi.org/10.3390/rs15143524), 12 July 2023, [article PDF](https://mdpi-res.com/d_attachment/remotesensing/remotesensing-15-03524/article_deploy/remotesensing-15-03524-v2.pdf?version=1689221043), band registration discussion and Tables 5–6 | The inter-instrument requirement is 30 m LE90 on processed imagery. The authors used 427 scenes and report 16.23 m line and 15.92 m sample LE90. Registration includes terrain correction and thermal image resampling. Give conventional processing that opportunity. | The 4.5 m within-OLI requirement is different. The observed percentiles give neither a deterministic residual nor a spare error allocation for CARTAN. |
| USGS [acquisition schedule](https://www.usgs.gov/faqs/what-are-acquisition-schedules-landsat-satellites?items_per_=&items_per_page=6&page=1) and [November 2021 underfly account](https://www.usgs.gov/centers/eros/news/underfly-positions-landsat-9-below-landsat-8-simultaneous-scenes) | 705 km nominal orbit, 16-day individual repeat, eight-day combined revisit. Near-simultaneous cross-calibration during underflight required special geometry and simultaneous ground support. | A second satellite eight days away cannot supply the same exposure. A 16-day repeat is neither continuous viewing nor a promise of clear imagery. |
| [NuSTAR Observatory Guide](https://heasarc.gsfc.nasa.gov/docs/nustar/nustar_obsguide.pdf), v3.2, June 2016, §8.2, and [NuSTAR mission team](https://nustar.caltech.edu/news/nustar261002), 2 October 2026 | Relative motion of two benches is tracked in processing. Standard processing excludes intervals outside the metrology calibration. The later account documents laser aging, an engineering-unit test and coordinated changes to flight and ground software. | Correcting flexure is established practice. An independent optical witness itself needs a lifetime, usable range and compatible processing. X-ray performance is inapplicable to this Earth-imaging case. |
| SpaceX, [Starlink Progress 2025](https://starlink.com/public-files/starlinkProgressReport_2025.pdf#page=53), Beam Switching | The operator describes using obstacle history and multiple visible providers to change serving satellite. Include whole-service migration wherever overlapping coverage exists. | Communications handover does not demonstrate calibrated simultaneous imaging. An alternate provider needs the right field, band, time and reference. No service rate is imported. |
| A. Slocum, MIT, [Error Modeling](https://web.mit.edu/course/2/2.70/Lecture%20Materials/Documents/Week%2004/PMD%20Error%20Modeling%202016.05.23.pdf#page=4), slide 2-4, dated 21 February 2017 | Inspected the two cantilever diagrams and equations for displacement and angle under end force and couple. Distinguish attachment stiffness from member stiffness. | Standard linear beam formulas. No evidence for joint rigidity, allowable loads or a particular optical arrangement. |
| NIST [6061-T6 table](https://trc.nist.gov/cryogenics/materials/6061%20Aluminum/6061_T6Aluminum_rev.htm), Young's modulus rows a–e, GPa, 2–295 K equation range | Checked the polynomial against the [retained coefficients](../../foundations/physical-support/results.json) at 293 K. Geometry, density, graphite pairings and thermal budget follow the [prior ledger](../../foundations/physical-support/SOURCES.md). | The stated 1% fit error relative to data is not a manufacturing tolerance or a bound on an assembled support. The retained 400 N transverse design case is an assumption. |
| Nisayon public revision [9b2ac78](https://github.com/manfromnowhere143/nisayon/tree/9b2ac7812728e14d3a976ca4706048a64db66d52), [research direction](https://github.com/manfromnowhere143/nisayon/blob/9b2ac7812728e14d3a976ca4706048a64db66d52/docs/EDPI_RESEARCH.md), [Lift decision](https://github.com/manfromnowhere143/nisayon/blob/9b2ac7812728e14d3a976ca4706048a64db66d52/examples/qualification/lift_threshold/decision.py) and [Hold review](https://github.com/manfromnowhere143/nisayon/blob/9b2ac7812728e14d3a976ca4706048a64db66d52/docs/reviews/hold-2026-12-15/check.py) | Reviewed the direct-trial input boundary and the independent endpoint enumeration. Bind evidence to exact inputs, preserve an unresolved decision and test the shortcut against a separate calculation. | Software practice only. No sibling package, process, threshold or scientific result is used. The projects remain independent. |

The MIT download was 7,684,099 bytes, SHA-256
`f9f297159fa0c101ce594d6f181d280c6425ade5b923eae5b69f69804d5d946b`.
The other original records were read through public web or GitHub views at
the locations above. Local requests for NIST, the commissioning paper and
[USGS Q2 2026](https://pubs.usgs.gov/publication/ofr20261033/full) returned
403. The separate long download was stopped after the web methods were
available. No finding depends on the inaccessible quarterly report. No
full-text patent, standards or novelty review is claimed.

## A challenge to the member comparison

Additional review after the first calculation, 15 December 2026. This evidence
motivates the [reference check](REFERENCE.md).

* [USGS, 17 December 2014](https://www.usgs.gov/landsat-missions/december-17-2014-landsat-8-processing-resumed)
  describes the 9–13 December Landsat 8 TIRS operating-mode test. The scene
  selector drifted. Updated calibration preserved measured geometric alignment
  while radiometric accuracy declined slightly. A moving frame alone is poor
  evidence of a failed image product. This report gives no worst-case bound.
* Úbeda, Kozhurina-Platais and Bedin, [STScI ACS ISR 2013-03](https://www.stsci.edu/files/live/sites/www/files/home/hst/instrumentation/acs/documentation/instrument-science-reports-isrs/_documents/isr1303.pdf),
  26 August 2013, §§1–2, Figure 3 and §6. The authors compared stellar
  positions to a catalogue, fitted six transformation parameters and examined
  drift before and after Hubble's fourth numbered servicing mission. Reassess
  the calibration across changes. The chronology alone cannot identify a
  cause. Their method and data do not validate a two-point Earth-image model.
* [NIST DLMF §3.3(i), equations 3.3.4–5](https://dlmf.nist.gov/3.3#i)
  gives the Lagrange interpolation remainder for real nodes including
  extrapolation when the derivative exists and is continuous across the entire
  interval. The two-point calculation below applies this established formula.
  NIST supplies no field curvature or error bounds for CARTAN.
