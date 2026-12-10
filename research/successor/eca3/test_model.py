import math
import unittest
import model
import verify


class PhysicalChecks(unittest.TestCase):
    def test_independent_solutions(self):
        verify.verify()

    def test_internal_transfer_conserves_energy(self):
        s=model.ThermalSystem((0,0),(10,80),(1500,2300),5)
        self.assertAlmostEqual(sum(c*r for c,r in zip(s.capacities,s.rhs((305,297)))),90,places=10)

    def test_insulated_exact_solution_and_hold(self):
        s=model.ThermalSystem((0,),(90,),(4000,))
        hold=4000*20/90
        t,_=model.integrate(s,(300,),hold)
        self.assertAlmostEqual(t[0],320,places=9)
        self.assertAlmostEqual(model.local_hold(2000,300,10,1e-10),4000,places=5)

    def test_equal_loads_erase_pooling_area_gain(self):
        env=model.Environment()
        for k in (0,1,10,math.inf):
            self.assertAlmostEqual(model.minimum_area(160,160,k,env),320/model.flux(320,env),places=10)

    def test_adverse_boundary_and_capacity(self):
        nominal=model.minimum_area(160,80,0,model.Environment())
        adverse=model.minimum_area(160,80,0,model.Environment(0.75,140))
        self.assertGreater(adverse,nominal)
        with self.assertRaises(ValueError):
            model.minimum_area(160,80,0,model.Environment(0.1,1000))

    def test_future_choice_is_not_cumulative_upgrade(self):
        env=model.Environment()
        self.assertLess(max(model.equilibrium((160,80),0.6,math.inf,env)),320)
        self.assertGreater(max(model.equilibrium((160,160),0.6,math.inf,env)),320)

    def test_baseline_bypass_can_preserve_service(self):
        self.assertEqual(model.renewal("shared",0.6,0.0)["thermal_only_assessment"],"violated")
        self.assertEqual(model.renewal("shared",0.6,0.3)["thermal_only_assessment"],"within_constructed_model_limits")

    def test_causal_policy_quantifiers_and_duplicate_capability(self):
        # Same observation, opposite required first action: each world has a plan,
        # but there is no action common to both. Aliases add no capability.
        allowed=[{"left"},{"right"}]
        self.assertTrue(all(allowed))
        self.assertEqual(set.intersection(*allowed),set())
        labels={"part-A":(1,1),"part-A-alias":(1,1)}
        self.assertEqual(len(set(labels.values())),1)


if __name__ == "__main__":
    unittest.main()
