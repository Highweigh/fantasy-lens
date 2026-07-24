from __future__ import annotations

import unittest

from fantasy_lens_bot.briefing import create_sample_briefing


class SampleBriefingTests(unittest.TestCase):
    def test_fixture_is_fictional_and_has_a_clear_projection(self) -> None:
        briefing = create_sample_briefing()

        self.assertTrue(briefing.title.endswith("Week 8 briefing"))
        self.assertEqual(briefing.home_projection, 113.9)
        self.assertEqual(briefing.away_projection, 110.2)
        self.assertEqual(briefing.projected_leader, "North Harbor")
        self.assertEqual(briefing.projected_edge, 3.7)

    def test_fixture_surfaces_availability_watch_items(self) -> None:
        briefing = create_sample_briefing()

        self.assertEqual(len(briefing.watch_items), 2)
        self.assertIn("Marcus Reed (WR): questionable", briefing.watch_items[0])
        self.assertIn("Jalen Brooks (RB): out", briefing.watch_items[1])


if __name__ == "__main__":
    unittest.main()