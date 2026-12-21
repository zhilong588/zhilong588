"""Regression tests for China-focused node scoring."""
import unittest

from core.scoring import (
    ScoreInput,
    ScoringConfig,
    calculate_score_breakdown,
    jitter_score,
    speed_confidence_for_stages,
    speed_score,
)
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


    def test_short_speed_samples_have_lower_confidence(self):
        self.assertEqual(speed_confidence_for_stages(0), 0.0)
        self.assertEqual(speed_confidence_for_stages(1), 0.35)
        self.assertEqual(speed_confidence_for_stages(2), 0.75)
        self.assertEqual(speed_confidence_for_stages(3), 1.0)

        def score_for_confidence(confidence: float) -> dict[str, dict[str, float]]:
            data = ScoreInput(
                latency_ms=80.0,
                jitter_ms=10.0,
                tcp_latency_ms=80.0,
                protocol="vless",
                source="test",
                protocol_rates={"vless": 1.0},
                source_rates={"test": 1.0},
                speed_kbps=10240.0,
                speed_confidence=confidence,
            )
            return calculate_score_breakdown(data)

        short = score_for_confidence(0.35)
        sustained = score_for_confidence(1.0)
        self.assertLess(short["speed"]["score"], sustained["speed"]["score"])
        self.assertAlmostEqual(short["speed"]["score"], 0.35)
        self.assertAlmostEqual(sustained["speed"]["score"], 1.0)

    def test_speed_weight_is_primary_performance_factor(self):
        cfg = ScoringConfig()
        self.assertGreater(cfg.weights["speed"], cfg.weights["latency"])
        self.assertAlmostEqual(sum(cfg.weights.values()), 100.0)


if __name__ == "__main__":
    unittest.main()
