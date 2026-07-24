from __future__ import annotations

import unittest

from fantasy_lens_bot.advice import create_sample_advice, is_legal_assignment
from fantasy_lens_bot.strategy import LineupStrategy


class SampleAdviceTests(unittest.TestCase):
    def test_highest_projected_recommends_only_legal_moves(self) -> None:
        advice = create_sample_advice(LineupStrategy.HIGHEST_PROJECTED)

        self.assertGreater(advice.projection_difference, 0)
        self.assertTrue(
            all(
                is_legal_assignment(player, slot)
                for player, slot in zip(advice.recommended_lineup, advice.slots, strict=True)
            )
        )
        self.assertIn("Malik Reed", [move.incoming.name for move in advice.moves])

    def test_safe_strategy_avoids_a_questionable_player_when_a_healthy_option_is_available(self) -> None:
        advice = create_sample_advice(LineupStrategy.SAFE)

        self.assertNotIn("Marcus Reed", [player.name for player in advice.recommended_lineup])

    def test_advice_identifies_questionable_recommended_players(self) -> None:
        advice = create_sample_advice(LineupStrategy.HIGHEST_PROJECTED)

        self.assertEqual([player.name for player in advice.availability_watch], ["Marcus Reed"])


if __name__ == "__main__":
    unittest.main()
