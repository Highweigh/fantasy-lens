from __future__ import annotations

import os
import unittest
from unittest.mock import patch

from fantasy_lens_bot.config import Settings, _optional_snowflake


class SnowflakeTests(unittest.TestCase):
    def test_empty_value_is_optional(self) -> None:
        self.assertIsNone(_optional_snowflake(None))
        self.assertIsNone(_optional_snowflake("  "))

    def test_numeric_value_is_parsed(self) -> None:
        self.assertEqual(_optional_snowflake("123456789"), 123456789)

    def test_non_numeric_value_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "digits only"):
            _optional_snowflake("my-server")


class SettingsTests(unittest.TestCase):
    @patch.dict(
        os.environ,
        {
            "DISCORD_BOT_TOKEN": "test-token",
            "DISCORD_TEST_GUILD_ID": "123456789",
            "LOG_LEVEL": "warning",
        },
        clear=True,
    )
    def test_settings_load_from_environment(self) -> None:
        settings = Settings.from_env()

        self.assertEqual(settings.discord_bot_token, "test-token")
        self.assertEqual(settings.test_guild_id, 123456789)
        self.assertEqual(settings.log_level, "WARNING")

    @patch("fantasy_lens_bot.config.load_dotenv")
    @patch.dict(os.environ, {}, clear=True)
    def test_missing_token_is_rejected(self, _load_dotenv: object) -> None:
        with self.assertRaisesRegex(ValueError, "DISCORD_BOT_TOKEN is required"):
            Settings.from_env()


if __name__ == "__main__":
    unittest.main()