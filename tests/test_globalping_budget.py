"""Regression tests for the GlobalPing China probe quota budget."""

import unittest

from core import globalping


class GlobalPingBudgetTests(unittest.TestCase):
    def test_one_china_probe_keeps_three_tcp_packets(self):
        # A single probe performs three TCP handshake samples. This avoids
        # spending three separate probe credits for every candidate node.
        self.assertEqual(globalping.CN_PROBE_LIMIT, 1)
        self.assertEqual(globalping.TCP_PING_PACKETS, 3)

    def test_anonymous_250_credit_budget_can_cover_200_candidates(self):
        budget = globalping.plan_budget(
            candidates=198,
            remaining=250,
            max_checks=200,
            reserve=20,
            per_target=globalping.CN_PROBE_LIMIT,
        )
        self.assertEqual(budget, 198)

    def test_budget_still_respects_remaining_quota_and_max_checks(self):
        self.assertEqual(
            globalping.plan_budget(500, 100, max_checks=200, reserve=20,
                                   per_target=globalping.CN_PROBE_LIMIT),
            80,
        )
        self.assertEqual(
            globalping.plan_budget(500, 500, max_checks=200, reserve=20,
                                   per_target=globalping.CN_PROBE_LIMIT),
            200,
        )


if __name__ == "__main__":
    unittest.main()
