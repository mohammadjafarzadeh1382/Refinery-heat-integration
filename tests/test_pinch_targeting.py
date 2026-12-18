import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "run_pinch_targeting.py"
SPEC = importlib.util.spec_from_file_location("pta", SCRIPT)
pta = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(pta)


class ProblemTableAlgorithmTests(unittest.TestCase):
    def setUp(self):
        self.balanced = [
            {"stream_id": "H1", "stream_type": "hot", "supply": 200.0, "target": 100.0, "cp": 1.0},
            {"stream_id": "C1", "stream_type": "cold", "supply": 50.0, "target": 150.0, "cp": 1.0},
        ]

    def test_balanced_case_zero_utility(self):
        result, intervals, cascade = pta.solve_pta(self.balanced, 0.0)
        self.assertAlmostEqual(result["hot_utility_min_kW"], 0.0, places=8)
        self.assertAlmostEqual(result["cold_utility_min_kW"], 0.0, places=8)
        self.assertAlmostEqual(result["maximum_heat_recovery_kW"], 100.0, places=8)
        self.assertAlmostEqual(result["energy_balance_residual_kW"], 0.0, places=8)
        self.assertTrue(all(x["cascade_after_hot_utility_kW"] >= -1e-8 for x in intervals))

    def test_hot_surplus_becomes_cold_utility(self):
        streams = [dict(self.balanced[0], cp=2.0), self.balanced[1]]
        result, _, _ = pta.solve_pta(streams, 0.0)
        self.assertAlmostEqual(result["hot_utility_min_kW"], 0.0, places=8)
        self.assertAlmostEqual(result["cold_utility_min_kW"], 100.0, places=8)
        self.assertAlmostEqual(result["maximum_heat_recovery_kW"], 100.0, places=8)
        self.assertAlmostEqual(result["energy_balance_residual_kW"], 0.0, places=8)

    def test_cold_deficit_becomes_hot_utility(self):
        streams = [self.balanced[0], dict(self.balanced[1], cp=2.0)]
        result, _, _ = pta.solve_pta(streams, 0.0)
        self.assertAlmostEqual(result["hot_utility_min_kW"], 100.0, places=8)
        self.assertAlmostEqual(result["cold_utility_min_kW"], 0.0, places=8)
        self.assertAlmostEqual(result["maximum_heat_recovery_kW"], 100.0, places=8)
        self.assertAlmostEqual(result["energy_balance_residual_kW"], 0.0, places=8)

    def test_nonnegative_cascade_after_utility(self):
        result, intervals, _ = pta.solve_pta(self.balanced, 20.0)
        self.assertAlmostEqual(result["energy_balance_residual_kW"], 0.0, places=8)
        self.assertTrue(all(x["cascade_after_hot_utility_kW"] >= -1e-8 for x in intervals))

    def test_invalid_stream_direction_rejected(self):
        bad = [dict(self.balanced[0], target=210.0), self.balanced[1]]
        with self.assertRaises(ValueError):
            pta.solve_pta(bad, 10.0)


if __name__ == "__main__":
    unittest.main()
