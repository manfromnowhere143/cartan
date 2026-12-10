"""Reproduce the physical design screen, using SI units and no fitted hardware data.

Run from any directory: python3 research/foundations/physical-support/compare.py
Standard library only. Outputs deterministic JSON and SVG beside this file.
Analytical specification was committed before this implementation.
"""
from pathlib import Path
import hashlib
import json
import math

ROOT = Path(__file__).resolve().parent
K_COEFF = [0.07918, 1.0957, -0.07277, 0.08084, 0.02803,
           -0.09464, 0.04179, -0.00571, 0.0]
E_COEFF = [77.71221, 0.01030646, -0.0002924100, 0.00000089936,
           -0.0000000010709]
RHO = 2700.0
Q, COLD, HOT, N = 100.0, 285.0, 295.0, 4
LONG, SHORT = 0.5, 0.1


def polynomial(x, coeff):
    return sum(a * x**i for i, a in enumerate(coeff))


def conductivity(t):
    if not 4 <= t <= 300:
        raise ValueError('outside the NIST data range used here')
    return 10**polynomial(math.log10(t), K_COEFF)


def simpson(f, a, b, n=200):
    assert n > 0 and n % 2 == 0
    h = (b-a)/n
    return h/3*(f(a)+f(b)+sum((4 if i % 2 else 2)*f(a+i*h)
                              for i in range(1, n)))


def trapezoid(f, a, b, n=4000):
    # Separate quadrature and iteration pattern from Simpson integration.
    h = (b-a)/n
    y = [f(a+i*h) for i in range(n+1)]
    return sum((y[i]+y[i+1])*h/2 for i in range(n))


def solve(a, rhs):
    """Pivoted dense elimination; small independent nodal/stiffness solves."""
    n = len(rhs)
    m = [list(row)+[float(v)] for row, v in zip(a, rhs)]
    for j in range(n):
        p = max(range(j, n), key=lambda i: abs(m[i][j]))
        assert abs(m[p][j]) > 1e-16
        m[j], m[p] = m[p], m[j]
        d = m[j][j]
        m[j] = [v/d for v in m[j]]
        for i in range(n):
            if i == j:
                continue
            d = m[i][j]
            m[i] = [v-d*w for v, w in zip(m[i], m[j])]
    return [row[-1] for row in m]


def network(resistances, hot=HOT, cold=COLD):
    """Internal nodal heat balances; only endpoints have prescribed temperature."""
    n = len(resistances)-1
    a, rhs = [[0.0]*n for _ in range(n)], [0.0]*n
    for i in range(n):
        left, right = 1/resistances[i], 1/resistances[i+1]
        a[i][i] = left+right
        if i:
            a[i][i-1] = -left
        else:
            rhs[i] += left*hot
        if i < n-1:
            a[i][i+1] = -right
        else:
            rhs[i] += right*cold
    temperatures = [hot]+solve(a, rhs)+[cold]
    fluxes = [(temperatures[i]-temperatures[i+1])/r
              for i, r in enumerate(resistances)]
    return temperatures, fluxes


def beam_fem(length, elastic, inertia, force, elements=8):
    """Euler–Bernoulli element assembly, clamped at node zero."""
    h, size = length/elements, 2*(elements+1)
    a, rhs = [[0.0]*size for _ in range(size)], [0.0]*size
    template = [[12, 6*h, -12, 6*h], [6*h, 4*h*h, -6*h, 2*h*h],
                [-12, -6*h, 12, -6*h], [6*h, 2*h*h, -6*h, 4*h*h]]
    for e in range(elements):
        for i in range(4):
            for j in range(4):
                a[2*e+i][2*e+j] += elastic*inertia/h**3*template[i][j]
    rhs[-2] = force
    displacement = [0.0, 0.0]+solve([row[2:] for row in a[2:]], rhs[2:])
    reactions = [sum(x*y for x, y in zip(row, displacement))-f
                 for row, f in zip(a, rhs)]
    return displacement[-2], reactions[:2], max(abs(x) for x in reactions[2:])


def thermal_case(material, length, rc):
    if rc < 0 or rc >= (HOT-COLD)/Q:
        raise ValueError('no finite steady solid solution at this contact budget')
    if material == '6061-T6':
        theta = simpson(conductivity, COLD+Q*rc/2, HOT-Q*rc/2)
        density = RHO
    else:
        k, density = {'PGS-25um': (1600.0, 1900.0),
                      'PGS-10um': (1950.0, 2130.0)}[material]
        theta = k*(HOT-COLD-Q*rc)
    area = Q*length/theta
    return dict(material=material, length_m=length, contact_budget_K_W=rc,
                bulk_area_m2=area, bulk_mass_kg=density*length*area,
                stack_thickness_at_150mm_width_mm=area/0.15*1000,
                endpoint_integral_W_m=theta)


def member(length, width, wall):
    area = width**2-(width-2*wall)**2
    inertia = (width**4-(width-2*wall)**4)/12
    elastic = polynomial(293.0, E_COEFF)*1e9
    force = 400.0
    deflection = force*length**3/(3*elastic*inertia)
    fe, reactions, residual = beam_fem(length, elastic, inertia, force)
    assert math.isclose(fe, deflection, rel_tol=1e-9)
    assert math.isclose(reactions[0], -force, rel_tol=1e-9)
    assert math.isclose(reactions[1], -force*length, rel_tol=1e-9)
    return dict(length_m=length, width_m=width, wall_m=wall, mass_kg=RHO*area*length,
                area_m2=area, inertia_m4=inertia, elastic_modulus_Pa=elastic,
                tip_deflection_mm=deflection*1000,
                peak_bending_stress_MPa=force*length*width/(2*inertia)/1e6,
                root_moment_Nm=force*length, ideal_deflection_requirement_pass=deflection<=0.001,
                fem_tip_deflection_mm=fe*1000, fem_free_residual_N_or_Nm=residual)


def trade_svg(rows):
    # Numerical scientific figure, with the measured quantity still unknown.
    width, height = 1000, 600
    x0, y0, w, h = 110, 90, 780, 380
    xmin, xmax, ymin, ymax = 0.0, 0.08, -0.4, 2.0
    def xy(x, y):
        return x0+(x-xmin)/(xmax-xmin)*w, y0+h-(y-ymin)/(ymax-ymin)*h
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
         '<title id="title">Maximum extra mass that sharing can afford</title>',
         '<desc id="desc">Conditional calculated allowance for a shared short graphite shunt and 500 millimeter fixture compared with four permanent local bypasses. Contact resistance is a design requirement, not measured data.</desc>',
         '<rect width="100%" height="100%" fill="white"/>',
         '<g font-family="Arial,sans-serif" fill="#122c3a">',
         '<text x="48" y="36" font-size="25" font-weight="bold">Sharing must earn its deployment and renewal hardware</text>',
         '<text x="48" y="62" font-size="16">100 W · 10 K · four compact local brackets · 100 mm thermal shunt · no measurements</text>']
    fit = (HOT-COLD-Q*SHORT/(1600*0.15*0.01))/Q
    fit_x, _ = xy(fit, 0)
    s += [f'<rect x="{fit_x}" y="{y0}" width="{x0+w-fit_x}" height="{h}" fill="#f5e5dd"/>',
          f'<text x="{fit_x+10}" y="115" font-size="14">Exceeds 10 mm stack</text>']
    for y in [-0.4, 0, 0.4, 0.8, 1.2, 1.6, 2.0]:
        _, yy = xy(0, y)
        s += [f'<path d="M{x0} {yy}H{x0+w}" stroke="#d7e0e5"/>',
              f'<text x="95" y="{yy+5}" text-anchor="end" font-size="14">{y:.1f}</text>']
    for x in [0, 0.02, 0.04, 0.06, 0.08]:
        xx, _ = xy(x, 0)
        s += [f'<path d="M{xx} {y0}V{y0+h}" stroke="#e3e9ed"/>',
              f'<text x="{xx}" y="495" text-anchor="middle" font-size="14">{x:.2f}</text>']
    pts = ' '.join(f'{xy(r[0], r[1])[0]:.2f},{xy(r[0], r[1])[1]:.2f}' for r in rows)
    s += [f'<polyline points="{pts}" fill="none" stroke="#067a83" stroke-width="3"/>']
    selected = next(y for x, y in rows if abs(x-0.02)<1e-10)
    xx, yy = xy(0.02, selected)
    s += [f'<circle cx="{xx}" cy="{yy}" r="6" fill="#b94920"/>',
          f'<path d="M{xx+4} {yy-8}L{xx+18} {yy-55}" stroke="#b94920" fill="none"/>',
          f'<text x="{xx+18}" y="{yy-65}" font-size="17">Target R_c = 0.02 K/W: {selected:.3f} kg</text>',
          '<text x="500" y="535" text-anchor="middle" font-size="17">Aggregate contact + spreading resistance, R_c (K/W)</text>',
          '<text transform="translate(30 290) rotate(-90)" text-anchor="middle" font-size="17">Allowed H_shared − H_local (kg)</text>',
          '<text x="48" y="568" font-size="15">Higher resistance increases conductor mass in BOTH designs; it is not a reason to worsen an interface.</text>',
          '<text x="48" y="590" font-size="15">At R_c ≥ 0.10 K/W no finite conductor meets the requirement. Near-limit stacks may not fit.</text>',
          '</g></svg>']
    return '\n'.join(s)+'\n'


def main():
    shared, local = member(LONG, 0.06, 0.002), member(SHORT, 0.02, 0.002)
    oversized_local = member(SHORT, 0.04, 0.002)
    thermal = [thermal_case(mat, length, rc)
               for mat in ['6061-T6', 'PGS-25um', 'PGS-10um']
               for length in [SHORT, LONG] for rc in [0.0, 0.02]]
    simp = simpson(conductivity, COLD, HOT)
    trap = trapezoid(conductivity, COLD, HOT)
    assert math.isclose(simp, trap, rel_tol=1e-10)
    theta_contact = simpson(conductivity, 286.0, 294.0)
    assert math.isclose(theta_contact, trapezoid(conductivity, 286.0, 294.0), rel_tol=1e-10)
    # Independent nodal solve for the specified graphite cross-section, with contacts.
    chosen = thermal_case('PGS-25um', SHORT, 0.02)
    area = chosen['bulk_area_m2']
    rs = [0.01]+[SHORT/16/(1600*area)]*16+[0.01]
    temps, fluxes = network(rs)
    assert max(abs(f-Q) for f in fluxes) < 1e-8
    # Equal-volume nonuniform section cannot beat the uniform section.
    tapered_rs = [0.01]+[SHORT/16/(1600*area*(0.5 if i<8 else 1.5))
                        for i in range(16)]+[0.01]
    _, tapered_flux = network(tapered_rs)
    assert max(tapered_flux) < Q
    try:
        thermal_case('PGS-25um', SHORT, 0.1)
    except ValueError:
        contact_rejected = True
    else:
        raise AssertionError('contact limit incorrectly admitted')
    # Direct complete bulk comparison, plus the independently rearranged allowance.
    comparisons = []
    for mat in ['6061-T6', 'PGS-25um', 'PGS-10um']:
        for rc in [0.0, 0.02]:
            short = thermal_case(mat, SHORT, rc)['bulk_mass_kg']
            long = thermal_case(mat, LONG, rc)['bulk_mass_kg']
            fixed = N*(local['mass_kg']+short)
            separated = shared['mass_kg']+short
            allowance = (N-1)*short+N*local['mass_kg']-shared['mass_kg']
            assert math.isclose(fixed-separated, allowance, abs_tol=1e-12)
            assert math.isclose(long/(N*short), 6.25)
            comparisons.append(dict(material=mat, contact_budget_K_W=rc,
                                    fixed_bulk_kg=fixed, shared_short_bulk_kg=separated,
                                    shared_long_bulk_kg=shared['mass_kg']+long,
                                    maximum_extra_shared_overhead_kg=allowance))
    curve = [(i/1000, (N-1)*thermal_case('PGS-25um', SHORT, i/1000)['bulk_mass_kg']
              +N*local['mass_kg']-shared['mass_kg']) for i in range(81)]
    result = dict(
        evidence_class='Conditional analytical design comparison; no physical validation or calibrated uncertainty',
        requirements=dict(heat_W=Q, cold_K=COLD, hot_limit_K=HOT, bays=N,
                          fixture_force_N=400, fixture_ideal_tip_limit_mm=1),
        property_inputs=dict(nist_k_coefficients=K_COEFF, nist_E_coefficients=E_COEFF,
                             density_aluminum_kg_m3=RHO, k_at_290K_W_mK=conductivity(290),
                             integral_k_285_295_W_m=simp,
                             pgs_25um=dict(k_in_plane_W_mK=1600, density_kg_m3=1900),
                             pgs_10um=dict(k_in_plane_W_mK=1950, density_kg_m3=2130)),
        members=dict(shared=shared, local=local, initial_40mm_comparator=oversized_local), thermal_paths=thermal,
        co_routed_tube_ideal_heat_W=shared['area_m2']/LONG*simp,
        solid_60mm_envelope_ideal_heat_W=0.06**2/LONG*simp,
        comparisons=comparisons,
        required_graphite_25um_layers_at_rc002=math.ceil(area/(0.15*25e-6)),
        initial_40mm_comparator_allowance_kg=(N-1)*chosen['bulk_mass_kg']
            +N*oversized_local['mass_kg']-shared['mass_kg'],
        contact_limit_K_W=(HOT-COLD)/Q,
        fit_limit_contact_K_W=(HOT-COLD-Q*SHORT/(1600*0.15*0.01))/Q,
        curve_contact_K_W_and_overhead_kg=curve)
    output = (json.dumps(result, indent=2, sort_keys=True)+'\n').encode()
    (ROOT/'results.json').write_bytes(output)
    (ROOT/'overhead.svg').write_text(trade_svg(curve))
    verification = dict(
        result_sha256=hashlib.sha256(output).hexdigest(),
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        quadrature_relative_difference=abs(simp-trap)/simp,
        discrete_heat_flux_min_W=min(fluxes), discrete_heat_flux_max_W=max(fluxes),
        discrete_hot_cold_temperature_K=[temps[0], temps[-1]],
        nonuniform_equal_volume_heat_W=sum(tapered_flux)/len(tapered_flux),
        contact_limit_rejected=contact_rejected,
        beam_method='Assembled 8-element Euler-Bernoulli stiffness equations; clamped root; reaction equilibrium checked',
        physical_validation=False, randomized_inputs=False)
    (ROOT/'verification.json').write_text(json.dumps(verification, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'comparisons': comparisons, 'tube_heat_W':result['co_routed_tube_ideal_heat_W'],
                      'shared':shared, 'local':local, 'verification': verification}, indent=2))


if __name__ == '__main__':
    main()
