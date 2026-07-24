from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

VALID_LOG_LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}


@dataclass(frozen=True, slots=True)
class Settings:
    discord_bot_token: str
    test_guild_id: int | None
    log_level: str

    @classmethod
    def from_env(cls) -> "Settings":
        load_dotenv()

        token = os.getenv("DISCORD_BOT_TOKEN", "").strip()
        if not token or token == "replace_with_your_bot_token":
            raise ValueError(
                "DISCORD_BOT_TOKEN is required. Copy .env.example to .env "
                "and provide your Discord bot token."
            )

        guild_id = _optional_snowflake(os.getenv("DISCORD_TEST_GUILD_ID"))
        log_level = os.getenv("LOG_LEVEL", "INFO").strip().upper()
        if log_level not in VALID_LOG_LEVELS:
            valid = ", ".join(sorted(VALID_LOG_LEVELS))
            raise ValueError(f"LOG_LEVEL must be one of: {valid}.")

        return cls(
            discord_bot_token=token,
            test_guild_id=guild_id,
            log_level=log_level,
        )


def _optional_snowflake(raw_value: str | None) -> int | None:
    if raw_value is None or not raw_value.strip():
        return None

    value = raw_value.strip()
    if not value.isdecimal():
        raise ValueError("DISCORD_TEST_GUILD_ID must be a Discord snowflake (digits only).")

    snowflake = int(value)
    if snowflake <= 0:
        raise ValueError("DISCORD_TEST_GUILD_ID must be greater than zero.")
    return snowflake
