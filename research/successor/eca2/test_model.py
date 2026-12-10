"""Conservation and independent integration checks; no physical evidence."""

from dataclasses import replace
from itertools import product
import math
import unittest
import model as m


def rk4(theta, q, g, c, duration, steps=2000):
    step = duration / steps
    def derivative(x):
        return (q - g * x) / c
    for _ in range(steps):
        a = derivative(theta)
        b = derivative(theta + step * a / 2)
        d = derivative(theta + step * b / 2)
        e = derivative(theta + step * d)
        theta += step * (a + 2*b + 2*d + e) / 6
    return theta


class PhysicalChecks(unittest.TestCase):
    def test_analytic_against_separate_integrator(self):
        for q, g, duration in product((0.0, 2.0, 4.0), (0.0, 0.2, 1.0), (1.0, 60.0, 160.0)):
            self.assertAlmostEqual(m.flow(9.5, q, g, 100.0, duration), rk4(9.5, q, g, 100, duration), places=9)

    def test_insulated_energy_balance_and_published_control(self):
        for c, q, duration in product((80, 100, 120), (0, 2, 5), (1, 60)):
            end = m.flow(9.5, q, 0, c, duration)
            self.assertAlmostEqual(c * (end - 9.5), q * duration, places=10)
        check = m.source_consistency_check()
        self.assertEqual(check["energy_balance_T_next_K"], "15001/50")
        self.assertEqual(check["printed_update_T_next_K"], "7501/25")

    def test_heat_loss_quadrature_balance(self):
        # Numerical integration of rejected heat, independent of propagator formula.
        q, g, c, duration = 2.0, 0.4, 100.0, 60.0
        n = 4000; dt = duration/n; theta = 9.5; rejected = 0.0
        for _ in range(n):
            nxt = rk4(theta, q, g, c, dt, steps=1)
            rejected += g * (theta+nxt)/2 * dt
            theta = nxt
        self.assertAlmostEqual(c*(theta-9.5), q*duration-rejected, places=6)

    def test_box_upper_encloses_independent_parameter_samples(self):
        b = replace(m.Bounds(), capacity_low=80, capacity_high=120, heat_low=1.5, heat_high=2.5,
                    initial_low=9.2, initial_high=9.8)
        for gmin in (0, 0.16, 0.32, 0.64, 1.0):
            for c, q, theta, factor in product((80,100,120),(1.5,2,2.5),(9.2,9.5,9.8),(1,1.1,1.25)):
                actual = rk4(theta,q,gmin*factor,c,60,steps=100)
                self.assertLessEqual(actual, m.upper_flow(b.initial_high,b,gmin,60)+1e-7)

    def test_abort_reserve_changes_preparation(self):
        b = m.Bounds()
        self.assertGreater(m.preparation(b,0),m.preparation(replace(b,abort_seconds=0),0))
        result = m.assess(b,0)
        self.assertLessEqual(result["temperature_upper_K"]["abort_end"],10+m.TOL)
        self.assertGreater(result["abort_seconds_total"],80)

    def test_commissioning_cooldown_is_charged(self):
        result = m.assess(m.Bounds(),0.2)
        self.assertGreater(result["cooldown_seconds"],0)
        self.assertGreater(result["completion_seconds"],80)
        self.assertFalse(result["limits"]["buffer"])

    def test_more_thermal_path_does_not_repair_energy_deficit(self):
        b = replace(m.Bounds(),available_energy=20)
        for g in (0,0.2,0.4,0.8,1,1000):
            result = m.assess(b,g)
            self.assertEqual(result["assessment"],"unresolved")
            self.assertFalse(result["limits"]["energy"])

    def test_no_abort_availability_is_not_assumed(self):
        self.assertEqual(m.assess(m.Bounds(),1,abort_return_available=False)["assessment"],"unresolved")

    def test_zero_rates_and_invalid_inputs(self):
        self.assertTrue(math.isinf(m.resource_limit(120,0)))
        with self.assertRaises(ValueError):
            m.assess(replace(m.Bounds(),capacity_low=0),0.2)
        with self.assertRaises(ValueError):
            m.assess(m.Bounds(),float('nan'))

    def test_stable_mode_maximum_and_target_cooldown(self):
        for q, g in product((0,2,5),(0.2,1)):
            end=m.flow(9.5,q,g,100,60)
            for t in (0,5,20,40,60):
                val=m.flow(9.5,q,g,100,t)
                self.assertLessEqual(val,max(9.5,end)+m.TOL)
                self.assertGreaterEqual(val,min(9.5,end)-m.TOL)
        duration=m.cooldown(9.5,8,2,1,100)
        self.assertAlmostEqual(rk4(9.5,2,1,100,duration),8,places=10)


if __name__ == "__main__":
    unittest.main()
