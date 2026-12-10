# Design constraints to verify before ADR-014

Status: analytical work in progress, 10 December 2026. These are applications of
conservation, cuts and conventional fault tolerance. No mathematical originality
or independent review is claimed. Their purpose is to eliminate physically
insufficient layouts before selecting the demonstrator.

## 1. A removable shared connection is a physical boundary

Consider a boundary surrounding a required service load. During an intervention
of duration τ > 0, let p(t) be its required electrical input, u(t) the input
available across that boundary, e(t) usable energy inside it and ℓ(t) ≥ 0 losses.
There is no other internal generation or energy carrier in this restricted model:

    de/dt = u(t) − p(t) − ℓ(t),       0 ≤ e(t) ≤ Emax.

Suppose all supply paths cross a connection removed for the entire intervention.
Then u(t) = 0, regardless of how many sources are upstream. Integrating gives

    e(0) ≥ ∫₀ᵗ [p(s) + ℓ(s)] ds       for every t in [0, τ].

If e(0) = 0 and p(t) ≥ P > 0, continuous service is impossible for any positive
τ. A controller cannot remove this obstruction. With a usable reserve E and
constant demand P, the optimistic limit is τ ≤ E/P; losses and discharge limits
can only tighten it. This is a necessary bound, not a complete storage design.

The connection can be an output connector, a common return, distribution board,
control-power feed or other physical cut. A shared return must be included even
if a positive-rail drawing omits it. Stored energy or generation counts only if
it remains physically connected on the load side of the removed boundary.

**Design consequence:** to renew that connection, provide an independently
accessible attachment beyond it, adequate downstream reserve, an admissible
service interruption, or migration to another service provider. A fixed combiner
may be a useful first instrument, but it is an explicitly surviving anchor.

Counterexample to a careless generalization: if service is an output deadline
rather than uninterrupted electrical input, a precomputed result buffer might
permit a power gap. It does not meet an uninterrupted acquisition requirement.
Declare which function is protected before applying this bound.

## 2. Minimum number of full-capacity independent paths in a restricted class

Assume N complete parallel supply paths to one load, including their sources,
local controls, returns and connections. Each remaining path alone can support
the required service and intervention loads. During maintenance exactly one path
is withdrawn. Up to f additional paths may fail open or be independently isolated.
There is no common fault, downstream reserve or external support. Ideal commutation
has no interval of under-supply. These assumptions define an abstract class;
actual hardware has not yet established them.

Then continued supply during the intervention requires and, in this ideal class,
can be achieved with

    N ≥ f + 2.

Necessity: one withdrawal and min(f, N−1) additional losses can leave no provider
when N ≤ f+1. Sufficiency: with N = f+2, at least one full-capacity path remains.
Isolate the withdrawn path, replace it, commission its replacement using existing
support, and admit it only after it can carry the full obligation. Restore the
required path inventory before starting the next intervention. Repeating this
procedure can replace every initial provider identity without removing the load's
common attachment. The replacement supply, access and metrology remain external
assumptions; renewal durations and degraded survivors must remain admissible.

Thus two paths are sufficient only for the ideal planned-withdrawal case f=0.
Three attain the count bound for one withdrawal plus one additional path loss.
This is conventional redundancy, not evidence of an original architecture.
It is a bound on installed path count in this class, not minimum mass or money.
Relative to one installed path it requires f+1 additional paths. Shared resources,
storage and service migration belong to different design classes and must compete.

No claim covers arbitrary short circuits, stuck-on switches, common overvoltage,
misidentified connectors, cascading faults, common control failure or indefinite
accumulation of failures. These can invalidate path independence or commutation.
After a fault, maintaining current service does not automatically restore the
margin needed for the next intervention. The construction requires replenishment
and recommissioning before that next deadline.

## 3. Capacity, energy and information must be checked separately

For a maintenance path m and admitted fault set F, an optimistic necessary
instantaneous condition without buffer is

    Σ[j not in {m} ∪ F] Uj(t) ≥ p_required(t),

where Uj is an upper bound on physically deliverable power after shared bottlenecks
and intervention demand are accounted for. Violation rules out the candidate.
Passing it establishes no guarantee. A sufficient construction instead needs
validated lower delivery bounds, admissible voltage and thermal trajectories,
actual fault isolation and transfer response. Do not silently interchange upper
and lower capacities or sum individually rated paths through one undersized bus.

With storage, every prefix must satisfy the optimistic balance

    e(0) + ∫₀ᵗ [U(s) − p_required(s)] ds ≥ 0.

Finite storage also requires every subinterval's integrated deficit to be no
greater than Emax. A favorable total energy balance at the endpoint can conceal
an early deficit or energy that could not have been stored. Charge/discharge rate,
voltage, ESR, temperature, conversion loss and age constrain usable reserve.

A capacitor's ideal available energy is C(Vhigh²−Vlow²)/2; this does not include
ESR droop or converter dropout. The physical design must use its measured voltage
and usable-energy envelope, not nominal capacitance alone.

The renewal policy must use available observations. If two admitted physical
states produce the same observations but require incompatible isolation actions,
the proposed policy is not established. Command acknowledgement and an output
LED are not measurements of a disconnected, discharged interface. New support
must be commissioned before old support is released, and each terminal state
must admit the next required operation under the declared future/fault family.

## Verification still required

Review the quantifiers, shared cuts and fault model adversarially. Independently
enumerate small path/fault cases against the count bound if this helps expose a
counterexample; include f=0, equality, inadequate capacity and a shared return.
Use disclosed dimensionless mathematical controls, not fabricated spacecraft
parameters. A separate formulation in the same session is numerical verification,
not independent external review. Do not rerun ADR-013 to imply verification of
these new claims. Physical transfer and isolation require their own evidence.
