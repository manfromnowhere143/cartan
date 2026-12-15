# What if one reference is missing and another is wrong?

15 December 2026 · [Decision](../../decisions/ADR-018.md) ·
[Proof and sources](PROTOCOL.md) · [Engine and replay](../../../backend/reference_loss/README.md) ·
[Individual images](../exposure-replay/README.md)

**Nine references can be enough to reconstruct a quadratic field and still
leave a camera with no useful error guarantee.** The distinction matters
after a support change, when one feature leaves the field and another
appears to have been matched successfully.

Consider a synthetic calibration with nine equally spaced sites. One
report is missing. Of the eight that arrive, seven read 9 and one reads
1. One report may be wrong. Every other reading is exact.

![Synthetic square with a missing corner and seven nines plus one reported one. Two compatible fields predict nine and twelve at the target.](ambiguity.svg)

If the upper-right reading is wrong, a constant field of 9 works. If
the centre reading is wrong, a quadratic also fits. At the marked target
it gives 12. The [exact estimator](../../../backend/reference_loss/interval.py)
finds both extremes. No procedure using only these readings can guarantee
less than 1.5 error. These are arbitrary units.

Increase the difference between the exceptional report and the other
seven. The ambiguity grows in proportion. **One particular record can
have a finite range even though no fixed error limit works across all
possible records.** Two failed test expectations led to this
[worked example and correction](SUBSTITUTION.md#test-correction-before-later-images--2039-utc).

## Why an undetected error costs twice as much as a known loss

Two explanations must agree on which reports were missing. They may
disagree on which received report was wrong. With one of each, two
explanations of the same nine sites need only share six reliable readings.
Six can identify a two-dimensional quadratic. Six on two rows cannot.
A quadratic vanishing on both rows can move the field elsewhere.

Let ε bound the ordinary error of each good report. The following gains
multiply ε to give the smallest achievable worst error at an arbitrary
target, over the whole square. The field must belong to the indicated
family. The bound allows any estimator that returns a correction per
target. Ordinary least squares does not in general achieve it.

| Ideal locations and model | All good | One missing | One wrong | One missing and one wrong | Two wrong |
|---|---:|---:|---:|---:|---:|
| Original, affine | 1.33 | 2.11 | 2.67 | 3.67 | 6.33 |
| Wider, affine | 1.14 | 1.86 | 2.29 | 3.29 | 5.57 |
| Searched, affine | 1.87 | 2.57 | 3.03 | 4.35 | 7.19 |
| Original, quadratic | 2.56 | 8.78 | 13.22 | Unbounded | Unbounded |
| Wider, quadratic | 1.63 | 6.51 | 9.45 | Unbounded | Unbounded |
| Searched, quadratic | 6.03 | 14.01 | 20.18 | 108.61 | Unbounded |

The [search](pattern.json) used geometry alone. Its irregular pattern
establishes that nine sites **can** give a finite quadratic bound in the
one-missing, one-wrong case. The price is severe amplification, even with
all nine reports present. Two unknown wrong reports reduce the common
set to five. No arrangement of nine can then bound an unrestricted
quadratic throughout the square. An affine fit needs fewer independent
measurements, but it needs evidence that curvature can be neglected.

The [certificates](nominal.json) provide exact fractions and extremizing
fields. Rank checks and integer vertex enumeration cover every allowed
set of losses. An independent rational calculation reproduced the nominal
values. The [synthetic interval tests](intervals.json) attain all 22 finite
cases with zero or one unknown fault and show growing ambiguity in the two
remaining regular-grid cases at that fault budget.

## What happens at the positions we could actually obtain?

For each of the 60 later cases we applied the same eligibility and
nearest-star rules to three patterns. This calculation uses the rounded
reference positions alone. It can proceed without enough withheld stars
to score a fit, so its denominator differs from the 21 complete
[image comparisons](../exposure-replay/README.md).

| Pattern | All nine found | Median quadratic gain, all good | Median gain, one wrong | Median gain, one missing and one wrong | Largest gain in that last case |
|---|---:|---:|---:|---:|---:|
| Original | 51 / 60 | 3.43 | 15.46 | 697.72 | 13,373.56 |
| Wider | 36 / 60 | 2.59 | 13.08 | 354.89 | 32,800.37 |
| Searched | 51 / 60 | 5.93 | 21.99 | 518.45 | 368,639.95 |

Shifting the sites slightly can break an exact degeneracy. It can also
leave a field almost invisible. The worst searched layout on chip 1 of
jf5q02ykq has full rank after any three deletions. Yet the ambiguity
can exceed **368,000 times** the ordinary error allowance. This is a
conditional gain on rounded coordinates. Small changes of position may
change it sharply. It is not a measured image error.

The pattern medians describe different subsets. On the 34 cases with both
wider and searched layouts available, wider had the smaller gain in 23
and searched in 11. Against the original grid the search won 25 of 49.
The [exact records](later.json) retain every missing case and witness.
For comparison, the median affine gains with one missing and one wrong
were 3.89, 3.62 and 4.54 respectively. A measured limit on remaining
curvature could change the preferred correction family.

## Can we improve a layout after seeing which stars are available?

[After the engineering sample](SUBSTITUTION.md), we allowed one
substitution starting from the wider nine. Screen alternatives using only
reference positions. Accept the first shortlisted replacement that lowers
the exact one-missing, one-wrong gain while preserving or improving the
other three quadratic guarantees. This protects a conditional mathematical
bound. It does not optimize measured errors.

The [sealed later choices](later-choices.json) screen 29,286 single
substitutions. Of 60 planned cases, 24 lacked a starting layout. The
procedure retained 33 and changed three. **Only one change had the
coverage needed for the original image comparison.** In that case, chip
1 of jfdp02w3q, the gain fell from 1,162.32 to 113.62. The measured
maximum fell by 0.01905 detector pixel and the 90th percentile by 0.00565.
Across all 21 complete cases the median change was zero on both measures.
See the [measured comparison](later-exchange.json).

In the [earlier six exposures](engineering-exchange.json) two changes
helped the measured maximum but worsened the 90th percentile. Both were
on the same chip of a repeated pointing. The [engineering geometry](engineering.json)
and its [choice ledger](engineering-choices.json) stay separate from the
later test. One improved later example is insufficient to recommend
operational selection by this rule.

## Consequence for an evolving spacecraft

A commissioning record needs more than a star count. Preserve the
positions, which reports were lost, the credible number of unrecognized
bad reports and an independent bound on the rest. If ordinary errors or
unmodelled curvature are unknown, the appropriate answer is **unqualified**.
A second channel, independent reference, another acquisition or continued
service by the incumbent may still meet the obligation. The archive
cannot choose among them without timing, coverage and cost evidence.
