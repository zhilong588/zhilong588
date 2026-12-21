"""Regression tests for output preservation when verification infrastructure fails."""

from __future__ import annotations

import unittest

from core.parser import Node
from core.tester import has_required_204_probe, select_probe_targets
from main import MAX_PRESERVED_STREAK, build_candidate_nodes, build_http_nodes, decide_output_action, is_plaintext_proxy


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

    def test_candidate_contains_only_china_unknown_overseas_passes(self) -> None:
        reachable = Node("vless", "reachable", "reachable.example", 443, {"uuid": "a"})
        unreachable = Node("vless", "unreachable", "unreachable.example", 443, {"uuid": "b"})
        unknown = Node("vless", "unknown", "unknown.example", 443, {"uuid": "c"})
        unsampled = Node("vless", "unsampled", "unsampled.example", 443, {"uuid": "d"})
        overseas = [(reachable, 20.0, 1.0), (unreachable, 30.0, 2.0),
                    (unknown, 40.0, 3.0), (unsampled, 50.0, 4.0)]
        china_map = {
            reachable.fingerprint(): True,
            unreachable.fingerprint(): False,
            unknown.fingerprint(): None,
        }

        candidates = build_candidate_nodes(overseas, china_map, {}, top_n=10)
        self.assertEqual(
            {node.server for node in candidates},
            {"unknown.example", "unsampled.example"},
        )

    def test_candidate_includes_all_overseas_passes_when_china_probe_unavailable(self) -> None:
        nodes = [
            (Node("vless", f"n{i}", f"n{i}.example", 443, {"uuid": str(i)}), 20.0, 1.0)
            for i in range(3)
        ]
        self.assertEqual(len(build_candidate_nodes(nodes, {}, {}, top_n=10)), 3)

    def test_lightweight_probe_has_independent_fallback_204_targets(self) -> None:
        self.assertEqual(
            [kind for _, kind in select_probe_targets()],
            ["204-youtube", "204-google"],
        )
        self.assertTrue(has_required_204_probe([("204-google", 42.0)]))
        self.assertFalse(has_required_204_probe([("cn-block", 42.0)]))

    def test_http_subscription_keeps_real_test_passes_including_plaintext(self) -> None:
        plain_http = Node("http", "plain-http", "plain.example", 8080, {})
        tls_http = Node("http", "tls-http", "tls.example", 443, {"tls": {"enabled": True}})
        vless = Node("vless", "vless", "vless.example", 443, {"uuid": "test"})
        scored = [
            (plain_http, 20.0, 1.0, 90.0, "source", {}, None, 0.0),
            (tls_http, 30.0, 2.0, 80.0, "source", {}, None, 0.0),
            (vless, 10.0, 1.0, 99.0, "source", {}, None, 0.0),
        ]
        nodes = build_http_nodes(scored, {})
        self.assertEqual({node.server for node in nodes}, {"plain.example", "tls.example"})

    def test_plaintext_http_and_socks_are_excluded_but_tls_is_kept(self) -> None:
        plain_http = Node("http", "plain-http", "example.com", 8080, {})
        plain_socks = Node("socks", "plain-socks", "example.com", 1080, {})
        tls_http = Node(
            "http", "tls-http", "example.com", 443, {"tls": {"enabled": True}}
        )
        tls_socks = Node(
            "socks", "tls-socks", "example.com", 443, {"tls": {"enabled": True}}
        )
        vless = Node("vless", "vless", "example.com", 443, {"uuid": "test"})

        self.assertTrue(is_plaintext_proxy(plain_http))
        self.assertTrue(is_plaintext_proxy(plain_socks))
        self.assertFalse(is_plaintext_proxy(tls_http))
        self.assertFalse(is_plaintext_proxy(tls_socks))
        self.assertFalse(is_plaintext_proxy(vless))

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
