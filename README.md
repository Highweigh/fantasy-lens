# Fantasy Lens

Fantasy Lens is a private, Discord-first Yahoo Fantasy Football assistant.

The current MVP is a local Python bot built with `discord.py`. It provides
private slash commands and uses only fictional offline fixture data. There is
no web application or web dashboard.

## Current bot commands

- `/ping` confirms that the bot is connected to Discord.
- `/brief` displays a fictional weekly briefing for local testing.

## Run locally

```powershell
cd "C:\Users\Andrew\Documents\Fantasy Lens\discord-bot"
.\.venv\Scripts\python.exe -m fantasy_lens_bot
```

See the [Discord bot setup guide](./discord-bot/README.md) for Discord
application setup, local configuration, and troubleshooting.

## Data and scope

- The bot is private and Discord is its primary interface.
- Current briefing data is fictional and offline; no real Yahoo data is used.
- Future Yahoo access, if approved, will be user-authorized and read-only.
- Fantasy Lens will not change lineups, submit transactions, or alter leagues.
- Fantasy Lens does not support wagering, advertising, resale, or public
  redistribution of Yahoo data.

## Status

Yahoo Fantasy API approval is pending. New Yahoo features are intentionally on
hold while the Discord bot foundation is kept stable.

Fantasy Lens is independent and not affiliated with or endorsed by Yahoo.