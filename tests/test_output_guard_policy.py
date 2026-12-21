"""Regression tests for output preservation when verification infrastructure fails."""

from __future__ import annotations

import unittest

from main import MAX_PRESERVED_STREAK, decide_output_action


class OutputGuardPolicyTests(unittest.TestCase):
    def test_china_probe_failure_preserves_previous_verified_snapshot(self) -> None:
        for streak in (0, 1, MAX_PRESERVED_STREAK, MAX_PRESERVED_STREAK + 10):
            with self.subTest(preserved_streak=streak):
                self.assertEqual(
                    decide_output_action(
                        proposed_count=0,
                        previous_count=75,
                        min_retain_ratio=0.5,
                        preserved_streak=streak,
                        china_check_failed=True,
                    ),
                    ("preserve", "china_check_failed"),
                )

    def test_china_probe_failure_without_previous_snapshot_stays_empty(self) -> None:
        self.assertEqual(
            decide_output_action(
                proposed_count=0,
                previous_count=0,
                min_retain_ratio=0.5,
                preserved_streak=0,
                china_check_failed=True,
            ),
            ("empty", "china_check_failed"),
        )

    def test_abnormal_shrink_guard_is_bounded_to_three_preserved_runs(self) -> None:
        self.assertEqual(MAX_PRESERVED_STREAK, 3)
        for streak in range(MAX_PRESERVED_STREAK):
            with self.subTest(preserved_streak=streak):
                self.assertEqual(
                    decide_output_action(10, 100, 0.5, streak),
                    ("preserve", "min_retain_ratio"),
                )
        self.assertEqual(
            decide_output_action(10, 100, 0.5, MAX_PRESERVED_STREAK),
            ("write", None),
        )


if __name__ == "__main__":
    unittest.main()
