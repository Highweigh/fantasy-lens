from __future__ import annotations

import unittest

from fantasy_lens_bot.strategy import InMemoryStrategyStore, LineupStrategy


class StrategyStoreTests(unittest.TestCase):
    def test_uses_balanced_as_the_default(self) -> None:
        store = InMemoryStrategyStore()

        self.assertEqual(store.get(123), LineupStrategy.BALANCED)

    def test_keeps_a_strategy_per_discord_user(self) -> None:
        store = InMemoryStrategyStore()
        store.set(123, LineupStrategy.SAFE)

        self.assertEqual(store.get(123), LineupStrategy.SAFE)
        self.assertEqual(store.get(456), LineupStrategy.BALANCED)


if __name__ == "__main__":
    unittest.main()
