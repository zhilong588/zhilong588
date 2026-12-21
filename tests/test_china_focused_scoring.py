"""Regression tests for China-focused node scoring."""
import unittest

from core.scoring import ScoringConfig, jitter_score, speed_score
from core.tester import has_required_204_probe


class ChinaFocusedScoringTests(unittest.TestCase):
    def test_speed_score_uses_logarithmic_curve(self):
        cfg = ScoringConfig()
        self.assertEqual(speed_score(0, cfg), 0.0)
        self.assertEqual(speed_score(cfg.bad_speed_kbps, cfg), 0.0)
        self.assertGreater(speed_score(512, cfg), 0.0)
        self.assertGreater(speed_score(2048, cfg), speed_score(512, cfg))
        self.assertEqual(speed_score(cfg.excellent_speed_kbps, cfg), 1.0)

    def test_missing_jitter_does_not_receive_zero_jitter_full_score(self):
        cfg = ScoringConfig()
        self.assertEqual(jitter_score(None, cfg), cfg.missing_jitter_score)
        self.assertEqual(jitter_score(0.0, cfg), 1.0)

    def test_one_successful_204_target_is_enough_for_connectivity(self):
        self.assertTrue(has_required_204_probe([("204-youtube", 180.0)]))
        self.assertTrue(has_required_204_probe([("204-google", 220.0)]))
        self.assertFalse(has_required_204_probe([("cn-block", 80.0), ("geo", 100.0)]))

    def test_speed_weight_is_primary_performance_factor(self):
        cfg = ScoringConfig()
        self.assertGreater(cfg.weights["speed"], cfg.weights["latency"])
        self.assertAlmostEqual(sum(cfg.weights.values()), 100.0)


if __name__ == "__main__":
    unittest.main()
