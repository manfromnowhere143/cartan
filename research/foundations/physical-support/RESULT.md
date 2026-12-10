# How much infrastructure can a shared renewal fixture afford?

10 December 2026 · foundations · analytical design screen, not hardware validation.

## 1. The physical question

Replace a payload's primary mechanical/utility carrier while that payload continues
to operate. Then restore primary support, renew the temporary fixture's wearing
parts, and carry out a second carrier exchange. Four bays share the fixture;
only one carrier is removed at a time. This is a finite service experiment with
named external boundaries, not a claim of indefinite spacecraft self-renewal.

The candidate has a 0.5 m removable cantilever fixture and a separate, detachable
0.1 m thermal shunt to an alternate local cold port. Its strongest fully dimensioned
comparator here is ordinary permanent local bypasses. A second candidate routes
heat along the long fixture; the calculation tests whether that apparently simple
multifunctional organization survives a thermal budget. Existing graphite straps
are included. A fluid loop, heat pipe or alternate payload can win and is not
subject to the solid-conduction bound.

The claimed contribution is a reproducible **architecture rejection and overhead
budget for this physical problem**, not new Fourier conduction, beam theory,
temporary support, robotic interfaces or recursive assembly. Whether a useful
original mechanism remains after this screen is unresolved.

## 2. Declared geometry and boundary conditions

All numbers in the first table are design requirements/choices unless explicitly
marked otherwise. They are not fitted measurements or uncertainty distributions.

| Quantity | Value and meaning |
|---|---|
| Bays | Four operating payloads, nominal 350 mm bay scale, 450 mm pitch. MOSAR's **ground** module scale motivates the envelope; its space concept uses 400 mm. |
| Thermal service | 100 W steady rejected heat per payload; alternate sink 285 K, hot attachment no warmer than 295 K. Heat generation is an imposed benchmark, not MOSAR electrical power interpreted as heat. |
| Alternate heat path | 100 mm free conducting length, 150 mm width; 30 mm clamp allowance at each end, 160 mm overall longitudinal envelope. Up to 10 mm sheet-stack space. Actual spreader/contact losses are included in the resistance budget. |
| Long co-routed alternative | 500 mm free heat path; a continuous graphite stack is optimistic because stock length, splices, bends and encapsulation are unresolved. |
| Shared mechanical member | 500 mm effective cantilever, 60 × 60 × 2 mm aluminum square tube; end fixtures not included in tube mass. |
| Permanent local member | One 100 mm cantilever per bay, 20 × 20 × 2 mm aluminum square tube. The initial 40 mm comparator is retained as an over-stiff baseline, not the primary comparison. A conventional comparator need not use a robot connector. |
| Disturbance | 400 N transverse end force; ideal tube deflection limit 1 mm. The force magnitude is informed by HOTDOCK's fluid-connection specification, not a measured load on this fixture. Other forces/moments must be qualified separately. |
| Thermal contacts | Sum of both contacts **plus spreading, seams and other unmodeled series losses** denoted R_c. Evaluate zero as an unattainable best case and 0.02 K/W as a required design target, not a measured interface property. |
| Material | 6061-T6 k(T) and E(293 K) from NIST; nominal density 2700 kg/m³. Graphite uses Panasonic's paired 25 µm reference values, 1600 W/(m K), 1900 kg/m³; assembled-stack performance is unestablished. |

The payload has separate primary and alternate attachment/heat ports. The alternate
sink and structural anchor lie outside the removable carrier. The primary carrier
withdraws through a 350 × 350 mm front opening; its payload stays in place. The
fixture and thermal shunt occupy a reserved side corridor, not that extraction
volume. The schematic fixes these distinct paths; it does not constitute detailed
collision checking, a latch design or a machining drawing. The 500 mm mechanical
span is an imposed access constraint. If a shorter support is available, redesign
the candidate and recompute; do not preserve an artificial disadvantage.

The 1 mm deflection criterion concerns this fixture's handling envelope. It does
not qualify imaging, pointing, metrology or vibration. Payload performance must
satisfy ADR-014's task-dependent reference requirements separately. The payload
must tolerate make-before-break electrical/data transfer through isolated paths;
retained common payload-side connectors are explicit remaining dependencies.

## 3. Solid-conduction bound

Take a one-dimensional steady conducting path of length L, positive area A(s),
constant density rho, no lateral heat loss, and conductivity k(T)>0. The useful
heat Q is the same through every section. Define the conductor's endpoint
temperatures T_a and T_b after contact losses, with T_b>T_a. Fourier's law gives
Equation (1):

```math
\Theta=\int_{T_a}^{T_b} k(T)\,dT
       =Q\int_0^L\frac{ds}{A(s)},\qquad
m=\rho\int_0^L A(s)\,ds.
```

Cauchy–Schwarz applied to sqrt(A) and 1/sqrt(A) gives Equation (2):

```math
m\geq\frac{\rho QL^2}{\Theta}.
```

Equality holds for uniform area in this ideal model. This is a constructive bulk
solution when the corresponding cross-section fits, not a certificate for real
interfaces. For constant k and aggregate contact resistance R_c, Equation (3) is

```math
m\geq\frac{\rho QL^2}{k(\Delta T-QR_c)},
\qquad R_c<\frac{\Delta T}{Q}.
```

If R_c is at least Delta T/Q, no finite positive-length solid conductor can carry
Q within the temperature limit. Increasing bulk cross-section cannot fix that
contact failure. Variable k is treated by Equation (1), with the explicit contact
temperature drops. The numerical comparison splits the declared R_c equally
between hot and cold ends; that split matters for temperature-dependent k.

For independent parallel branches, the same constant-property bound holds using
the shortest allowed branch length as L: each branch carrying Q_j requires at
least rho Q_j L_j²/(k Delta T), and summing cannot beat rho Q L_min²/(k Delta T).
It does **not** constrain a different shorter path, a transported fluid, a heat
pipe, deliberate radiation or temporary storage. It assumes this path must carry
the specified steady heat. For a short transient, heat capacity must be modeled.

With the same material and contact budget, one long shared path and N short local
paths have ideal bulk-mass ratio L²/(N l²). Sharing does not remove a long-path
penalty. This is an application of established conduction and inequality results;
it is not a universal renewability threshold.

## 4. Mechanical and complete-mass comparison

For a square tube with outer width b and wall t, under the stated ideal clamped
end-force case, Equation (4) gives

```math
A=b^2-(b-2t)^2,\quad I=\frac{b^4-(b-2t)^4}{12},\quad
m_b=\rho AL,\quad
\delta=\frac{FL^3}{3EI},\quad
\sigma_{\max}=\frac{FLb}{2I}.
```

Joint compliance, local buckling, fatigue, torsion, preload, six-degree-of-freedom
constraint and launch restraint are not certified by this calculation. Report the
computed stress without importing an unverified allowable. The 200 N m reaction
of the shared fixture is below the DDF's 250 N m simulated HOTDOCK bending value;
this is a scale check, not a qualification margin or permission to apply the load.

Let B_S and B_D be the shared and per-bay local member masses; let G(l) be the
short thermal bulk mass. Everything else is charged to H: end fittings, thermal
clamps/encapsulation, adapters, alternate ports, harnesses, transfer actuators,
stowage/launch restraint, sensors, spares, helper renewal and recovery provisions
over the same finite mission. Common hardware cancels only if the two architectures
really use the same quantities and service requirements. Equation (5) is exact
for those complete mass accounts:

```math
M_S=B_S+G(l)+H_S,\qquad
M_D=N[B_D+G(l)]+H_D,
```

```math
M_S\lt M_D\quad\Longleftrightarrow\quad
H_S-H_D\lt (N-1)G(l)+NB_D-B_S.
```

This comparison uses constructive ideal cross-sections on both sides. Comparing
two lower bounds alone cannot prove which real assembly is lighter. The right
side is an allowance to be measured, not a predicted saving. If extra sharing
overhead exceeds it, reject sharing on mass for this geometry. If it is below it,
mass alone remains insufficient: timing, service, failure, energy, heat rejection
and the next operation must also pass.

For uncertain physically established intervals, a robust mass claim needs
sup(M_S−M_D)<0 over the jointly credible parameter set. One-at-a-time intervals
or an assumed probability distribution cannot supply this. No such measured set
exists here; sensitivity curves show requirements, not confidence intervals.

## 5. Resource and renewal conditions

Neither sharing nor permanence creates heat rejection. The alternate port must
reject Q during the full exchange, commissioning and abort interval. If a thermal
store substitutes for rejection, its usable enthalpy must cover the integral of
unrejected heat and be restored before its next use. Temperature alone does not
determine the remaining latent capacity of a partially melted store. PCM use
during spacecraft transfer is prior art; it is not an original CARTAN mechanism.

An existing pumped alternative instead satisfies Q=mass-flow × c_p × fluid
temperature-rise and pump input at least pressure-drop × volume-flow / efficiency.
Its complete comparison must include lines, connectors, coolant, pump, electrical
supply, cold plate, leakage/isolation and support renewal. HOTDOCK's thermal option
is a **fluid connector**, not a dry conductor with a stated W/K conductance.
Do not use its 2.5 kW design specification to evade either loop closure or contact
measurements. Heat pipes likewise require their own transport/capillary limits.

For job j let tau_j include travel, attachment, verified handover, removal,
installation, commissioning, retreat and recovery reserve. A single shared helper
must have an executable calendar including its own inspection/renewal jobs. A
sum of average workloads below available time is necessary, not sufficient;
the retained scheduling obstruction still applies. Finite spares/consumables must
be charged and cannot prove indefinite service. No invented failure probability
turns a mass saving into a reliability advantage.

## 6. Verification obligations before interpreting numbers

Implement one bounded, standard-library calculation. Check the conductivity
integral with independent Simpson/trapezoidal quadratures; verify the thermal
relation by solving a discrete nodal-resistance network and checking conservation;
verify tube deflection using an assembled Euler–Bernoulli stiffness system, not
another transcription of Equation (4). Include a nonuniform conductor that must
be worse than the uniform bound, zero/contact-limit cases, and both graphite and
aluminum. These verify analytical computations, not physical realizability.

Numerical results, the executable handover/recovery protocol, primary-source
limitations and the proposed decisive experiment will be retained alongside this
derivation before selecting any architectural conclusion.

## 7. Computed comparison and architectural decision

The [retained run](results.json) and [independent-formulation checks](verification.json)
give the following conditional results. Masses below include ideal tube and
conductor material only; H remains unknown. They are not weighed assemblies.

| Design at R_c = 0.02 K/W | Aluminum conductor | 25 µm graphite reference | 10 µm graphite reference |
|---|---:|---:|---:|
| Four permanent short bypasses | 8.927 kg | 0.749 kg | 0.702 kg |
| Shared fixture, short thermal shunt | 2.819 kg | 0.775 kg | 0.763 kg |
| Shared fixture, long thermal path | 55.447 kg | 4.337 kg | 4.040 kg |
| Allowed extra H for shared short path | 6.108 kg | **−0.0256 kg** | **−0.0613 kg** |

The shared tube weighs 0.626 kg, with ideal deflection 0.909 mm and bending stress
23.0 MPa. Each compact local tube weighs 0.0389 kg, with ideal deflection 0.241 mm
and stress 50.8 MPa. Neither constitutes a qualified mechanical assembly. Strength
allowables, local connections and other load directions still require verification.
In particular, the shared tube leaves only 0.091 mm of the stated displacement
allowance for connection motion and omitted shear deformation; a compliant
connector can reject it immediately.

The shared aluminum tube itself transfers only **1.43 W** at the 10 K limit,
even without contact resistance. Even a solid 60 mm square aluminum member
would carry only **11.1 W**. Reject using that member as the sole 100 W steady
thermal path. Increasing its life cannot remove this heat-flow obstruction.

Using graphite does not erase the long-path penalty: the ideal long conductor
alone weighs 3.711 kg versus 0.594 kg for all four short conductors. The required
150 mm-wide long graphite stack is 26.0 mm thick at the declared contact target,
so it also violates the selected 10 mm stack envelope. Shortening the heat path
changes the attainable design; merely sharing a long one does not.

The short 25 µm construction needs 5.21 mm of ideal graphite, or 209 nominal
sheets rounded upward. Discrete rounding adds less than 0.5 g to one shunt;
adhesives, gaps, clamps and effective contact/spreading resistance can dominate
that rounding. Nominal sheet conductivity is not an assembled-stack guarantee.
The 10 µm reference is a stronger material sensitivity, with 428 nominal sheets;
more interfaces and handling do not follow a simple bulk-material scaling.

At perfect contacts, the extra-H allowance falls to −0.115 kg for 25 µm graphite
and −0.143 kg for 10 µm graphite. These endpoints and the 0.02 K/W target are
**requirements comparisons, not a confidence interval**. Worsening contact makes
all thermal hardware heavier; the apparent increase in sharing allowance is not
a reason to accept a poor interface. At R_c ≥ 0.10 K/W there is no finite steady
solution; the 10 mm short-stack envelope already fails above approximately
0.0583 K/W for the 25 µm reference.

![Calculated extra-overhead allowance; contact resistance is not measured](overhead.svg)

**Adversarial correction:** the first comparison used 40 × 40 × 2 mm local tubes,
which had far more bending stiffness than required. It produced a 0.147 kg
allowance with the 25 µm reference. The compact 20 mm tubes also satisfy the
declared ideal deflection requirement and remove that apparent bulk advantage.
Their higher stress and attachment requirements remain explicit. This is not an
optimized global design, but it is enough to invalidate a robust sharing claim
based on the larger comparator. The initial result remains in `results.json`.

**Decision:** reject the selected tube-as-cooler and long solid-path organization
for the declared service/envelope. Do not select the shared short-shunt design
as a mass winner. An aluminum-only comparison would have made its allowance
appear over 6 kg. With graphite and compact conventional supports, the shared
design is already 26–61 g heavier in the ideal bulk account at the stated contact
target. It must save at least that much in **net other hardware**, rather than
affording extra hardware, just to break even. Complete fittings can change this
small difference in either direction. Retain the side access and renew its own
wear parts before accepting any complete design.
Existing active interfaces have kilogram-scale published masses; using even one
additional head is a serious burden, but net comparison still includes the
baseline's eliminated hardware and any truly common manipulator. We do not
subtract a robot from only one side or count a specification as a measured mass.

This decision is about the declared designs. It does not establish the best
possible tube section, truss, bay arrangement, thermal material, heat pipe, fluid
loop or spacecraft. Shorter mechanical spans, different cross-sections, larger
allowed motion, more bays, unequal loads, or an existing manipulator can change
the result. Existing engineering may resolve all of those options without new
mathematics. No original mechanism or overall architectural advantage is yet
established. [The physical protocol](PHYSICAL-PROTOCOL.md) specifies the narrow
measurements that can now decide whether this candidate deserves further work.
