# Challenge to the fixed-wall comparison

15 December 2026 · Exploratory extension after the first [specified](SPEC.md)
calculation. The 22 mm local witness and the 60 mm shared member changed order
at a ratio of 2.15 mm. That is a result for two sections. It could be misleading
to use it to choose an architecture. The following test is added before computing
the extension. Keep every fixed-wall result.

## Equal opportunity to change the wall

Allow **both** alternatives to redistribute a fixed bulk mass. Use the inherited
outer-width ceilings of 60 mm shared and 40 mm local, and the same spans and
shunts. These widths define the design family for this challenge. They are
unverified access allowances. Require the 1 mm handling check. No buckling,
manufacturable gauge, local fastening strength, shear or clearance qualification
is implied. A thinner box is a generous conventional comparator, not a drawing.

For a square tube of area A at outer width b, the inner width squared is b²−A.
Consequently I = A(2b²−A)/12. At fixed area the widest permitted tube maximizes
bending stiffness for **both** end loads. At fixed width it increases with area
until the section is solid. Using the maximum width for each side therefore
gives each its best planar member at the assigned mass. All four local members
must meet the same bound at every bay. Equal allocation maximizes the smallest
stiffness because the smallest area cannot exceed the average.

Use S and D for shared and local areas per member, G for one short shunt mass,
N for bay count and ρ for tube density. Equal ideal mass implies

```math
D=\alpha S-\beta,\qquad \alpha=\frac{L_S}{N L_D},\qquad
\beta=\frac{(N-1)G}{N\rho L_D}.
```

Compare the **continuous** mass interval from the lightest shared tube satisfying
handling at full width through the original 60 × 2 mm tube. Use a rational
bracket on the lower endpoint and verify handling on the feasible side. Check
each local endpoint for positive area, fit and handling. No assertion extends
to a larger budget. The common shunt assumptions are held fixed.

Let k = I_D / I_S. For u positive, local projected error is no greater than
shared error at the same mass if and only if

```math
k \ge \frac{A(L_D)+e B(L_D)}{A(L_S)+e B(L_S)},\qquad e=v/u.
```

Here A(L) is the force numerator in the study contract, distinct from metal
area. The right side increases with e because the shorter member has a larger
ratio of couple sensitivity to force sensitivity. At zero force compare the
couple coefficients alone.

Test monotonicity in mass instead of trusting a sample plot. For a positive
hollow section define g(x,b) = 1/x − 1/(2b²−x), the decreasing logarithmic
derivative of I with respect to metal area. Then

```math
\frac{d\log k}{dS}=\alpha g(D,b_D)-g(S,b_S)
\ge \alpha g(D_{max},b_D)-g(S_{min},b_S).
```

Use an outward bracket for the minimum in this lower bound. If it is positive,
the two endpoints enclose all crossover ratios in the interval. For a given
e below the smaller crossover, the conventional comparator is at least as
good throughout. Above the larger crossover the shared member is better
throughout. In between, the ranking depends on mass. Check for absence of
a crossing or an infeasible section before making any such statement.

This ideal envelope removes a built-in gauge preference. It does not remove
dependence on packaging. Compare its predicted walls against actual joint,
stability and thermal evidence before inferring feasibility. All other limits
in ADR-015 remain in force. Reuse its implementation and resource boundaries.
