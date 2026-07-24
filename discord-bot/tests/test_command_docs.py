from __future__ import annotations

from pathlib import Path
import unittest

from fantasy_lens_bot.bot import create_bot
from fantasy_lens_bot.config import Settings


class CommandDocumentationTests(unittest.TestCase):
    def test_every_registered_command_is_listed_in_both_readmes(self) -> None:
        bot_root = Path(__file__).resolve().parents[1]
        root_readme = (bot_root.parent / "README.md").read_text(encoding="utf-8")
        bot_readme = (bot_root / "README.md").read_text(encoding="utf-8")
        bot = create_bot(Settings("offline-test-token", 123456789, "INFO"))

        for command in bot.tree.get_commands():
            with self.subTest(command=command.name):
                self.assertIn(f"`/{command.name}`", root_readme)
                self.assertIn(f"`/{command.name}`", bot_readme)


if __name__ == "__main__":
    unittest.main()
