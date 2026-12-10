# What must overlap when support is renewed?

10 December 2026. Restricted analytical results, not physical validation or claimed
mathematical novelty. [ADR-014](../../decisions/ADR-014.md) records the design consequence.
The earlier [power bounds](bounds.md) remain necessary in their own models.

## 1. Preserve a service quantity, not every state coordinate

Let z be a local physical perturbation, y = H z + v an observation available before
an irreversible withdrawal, and s = A z the service quantity that must remain known.
Coordinates and noise are scaled in declared physical units. H and A are known
linear maps for this subcase; ||v||₂ ≤ ε. There is no finite prior bound on z, no
extra observation, and no informative dynamics during this decision. These strong
assumptions make the boundary exact; finite priors or motion can change it.

There exists an estimator of s with a finite uniform worst-case error **if and
only if** ker(H) is contained in ker(A).

Necessity: if H w = 0 but A w ≠ 0, all states z + αw give the same noiseless y while
their service quantities separate without bound. No causal rule using only y can
distinguish them. Sufficiency: with the inclusion, A = A H† H. The estimator
ŝ = A H† y has error A H† v and hence

    ||ŝ − s||₂ ≤ ε ||A H†||₂.                         (1)

This is also the minimax radius for this unbounded linear class. The maximizing
noise direction of A H† can be chosen in range(H). The two states
z = ±ε H†u, with cancelling noises ∓εu, both produce y = 0 and service separation
2ε||A H†||₂. No estimator can put both errors below half that separation. If A=0,
the radius is zero. † denotes the Moore–Penrose inverse; no Gaussian law or
independence assumption is used.

This is standard linear inverse-problem reasoning. It does not prove that the
controller can physically realize the estimated service or that a first-order
model remains accurate. For nonlinear systems, indistinguishable histories can
still give an impossibility witness; sufficiency requires additional analysis.
For bounded physical states, a missing mode does not imply infinite physical
error: compare the indistinguishable states with the allowed service tolerance.

**Design consequence:** complete pose observability can be unnecessary. If an
unobservable rotation changes neither the useful output nor the next required
operation, adding hardware to observe it has no justification from this bound.
If it changes pointing or tool placement, power continuity alone is insufficient.

## 2. A concrete rigid-frame transfer class

Assume n identified, stationary points pᵢ on a rigid carrier have known
correspondences in both frames. Measurements are full 3-D positions, not single
camera pixels, unlabeled features, bearings alone or inferred ranges. To first
order about the correct registration,

    δyᵢ = δt − [pᵢ]× δθ + vᵢ.                       (2)

Here δt is in metres, δθ in radians and [p]×a = p × a. If a combined pose norm is
used, choose and disclose a length ℓ and use z=(δt, ℓδθ), Hᵢ=[I, −[pᵢ]×/ℓ].
Never compare metres and radians in an unexplained Euclidean score.

A null motion satisfies δt = pᵢ × δθ for every i. Subtracting two equations gives
(pᵢ − pⱼ) × δθ = 0. Thus:

- One point leaves three rotations about that point unobservable: rank 3.
- Two distinct points, or any number on one line, leave rotation about the line
  unobservable: rank 5.
- Three noncollinear points force δθ=0 and then δt=0: rank 6. Additional points
  may improve precision or loss tolerance. Noncoplanarity is **not** required.

For exact noiseless rigid registration in SO(3), two independent point differences
and their cross product also construct the unique proper rotation; translation
then follows. This does not transfer to P3P global uniqueness, deformable carriers,
uncertain correspondence or measurements obtained at incompatible times.

Let qᵢ=pᵢ−p̄. Centering removes translation. The rotational Gram matrix is

    J = Σᵢ (||qᵢ||² I − qᵢqᵢᵀ),
    aᵀJa = Σᵢ ||qᵢ × a||².                           (3)

For each ||vᵢ||≤η, orthogonal centering cannot increase stacked noise norm, so the
linear least-squares rotation error obeys

    ||δθ_error|| ≤ √n η / √λ_min(J).                   (4)

This is a conditional local bound, not a nonlinear confidence interval. An
installation/deformation error not included in η invalidates its use. A small
λ_min can make a formally observable layout useless. Repeating biased measurements
does not justify replacing √nη by an independent-noise averaging formula.

## 3. Minimum point overlap under a declared loss model

During withdrawal of one independently removable point, admit up to f additional
point erasures. Demand full pose observability from simultaneous remaining 3-D
correspondences alone. No dynamics, inertial prior, external reference or stored
pose accuracy is credited. Then

    n ≥ f + 4                                         (5)

is necessary and attainable in the geometric class: at least three points must
remain, and any three must be noncollinear. A finite set on a planar parabola gives
a construction. This establishes rank, not a positive accuracy margin for a
particular footprint, sensor or uncertainty level. Margin is checked after each
allowed loss through (3)–(4), or through the actual service map (1).

Equation (5) counts **points**, not spacecraft, full-capacity power providers or
robots. The earlier n_power≥f+2 counts different objects under different assumptions.
Several points on a single withdrawn carrier disappear together. The correct
condition is, for each admitted withdrawal/failure set D,

    ker(H_remaining(D)) ⊆ ker(A),                     (6)

plus the required error bound. A camera, fiducial carrier, power rail, timing source
or processing fault can be a shared loss domain. Missing measurements are not
adversarial outliers. Neither (5) nor a graph connectivity proof covers those faults.

## 4. Counterexamples that change the physical design

**Unlimited redundancy along one line.** Put any number of perfectly powered
reference points along the x-axis. Rotate the new frame about that axis. All point
positions remain identical while a tool tip or target off the axis moves. Equal
power, connectivity and point count do not imply equal renewal feasibility. A
service measuring only an on-axis point is invariant and survives this ambiguity.

**Rank without usable accuracy.** Points (0,0,0), (1,0,0), (0,a,0), a>0, give rank 6.
A 90° x-rotation changes only the third observation, by norm √2 a, but moves a
unit off-axis service point by √2. Two cancelling error vectors of norm a/√2 make
the observations identical. Arbitrarily small measurement errors can therefore
hide a large service change as a→0. These are dimensionless mathematical witnesses,
not a proposed spacecraft motion or measurement specification.

**Fresh hardware with old uncertainty.** In a scalar reference-handover subcase,
eₖ₊₁=eₖ+δₖ, |e₀|≤E₀, |δₖ|≤ε. If the admitted errors may share a sign, the tight
worst-case bound is Eₖ=E₀+kε. For ε>0 and required Eₖ≤E_max, at most
floor((E_max−E₀)/ε) transfers are guaranteed when E_max≥E₀. This is an error-budget
limit, not a prediction of measured drift. Hardware renewal does not reset an
inherited reference. Periodic independently bounded reference acquisition, a
validated contraction eₖ₊₁=ρeₖ+δₖ with |ρ|<1, or an invariant service changes this
result. Relative-only loop closure cannot remove an unobservable global gauge.

Do not conflate this accumulated reference error with lattice manufacturing error:
elastic averaging, global adjustment and correlated geometry can behave differently.
The NASA lattice-precision study explicitly studies a different physical model.

## 5. Consequence and limits

The next construction must overlap the particular resources **and observations**
needed by its service and next operation. Spatially separated reference carriers,
functional migration and external references are competing ways to do so. No
result here requires all six pose coordinates for every mission, an immutable
internal component, or a permanent external fixture. None proves closed material
or energy autonomy, indefinite life or lower lifecycle cost.

The candidate contribution remains a jointly realizable architecture and measured
trade under successive renewals. These bounds constrain that search; they do not
establish originality. See [the prior-art ledger](continuation-sources.md),
[architecture comparison](architecture-comparison.md), and the retained exact
[verification](verification.json), produced by [verify_overlap.py](verify_overlap.py).
