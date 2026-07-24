# Yahoo Fantasy Football Discord Bot

A private, read-only Yahoo Fantasy Football assistant with Discord as its main
interface.

Phase 1 provides a minimal Discord bot and `/ping` slash command. Yahoo OAuth,
SQLite storage, roster analysis, CSV projections, strategies, and scheduled
alerts are intentionally reserved for later phases.

## Phase 1 features

- Python and `discord.py`
- Discord slash commands: `/ping` and `/brief`
- Embed response showing bot latency
- Environment-based configuration
- Development-guild command sync for fast local iteration
- Source layout that can later be packaged for an always-on host
- No credentials or tokens stored in source control

## Requirements

- Python 3.11 or newer
- A private Discord server where you can install a bot
- A Discord application and bot token

## 1. Create the Discord application

1. Open the [Discord Developer Portal](https://discord.com/developers/applications).
2. Select **New Application**, name it, and open its **Bot** page.
3. Select **Reset Token**, copy the token, and keep it private.
4. Under **Installation**, enable the `bot` and `applications.commands` scopes.
5. Give the bot the minimum permissions needed for phase 1:
   - View Channels
   - Send Messages
   - Embed Links
6. Use the generated installation link to add the bot to your private server.

No privileged gateway intents are required for `/ping`.

## 2. Find your test server ID

In Discord, enable **User Settings Ã¢â€ â€™ Advanced Ã¢â€ â€™ Developer Mode**. Right-click
your private server, select **Copy Server ID**, and save it for the next step.

## 3. Set up locally on Windows PowerShell

```powershell
cd "C:\Users\Andrew\Documents\Codex\Projects\yahoo-fantasy-discord-bot"
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e .
Copy-Item .env.example .env
```

Edit `.env` and replace:

- `DISCORD_BOT_TOKEN` with the bot token from the Developer Portal.
- `DISCORD_TEST_GUILD_ID` with your private Discord server ID.

The `.env` file is ignored by Git. Never paste its contents into chat, commit
it, or include the token in screenshots or logs.

## 4. Run the bot

```powershell
python -m fantasy_lens_bot
```

Expected terminal output includes:

```text
Synced 1 command(s) to development guild ...
Connected to Discord as ...
```

In the configured Discord server, run `/ping` to check the connection or `/brief` to view the fictional offline weekly briefing. The `/ping` command returns a green
embed containing `Pong!` and the current gateway latency.

Stop the bot with `Ctrl+C`.

## Local checks without connecting to Discord

```powershell
python -m unittest discover -s tests -v
python -m compileall -q src
```

## Configuration

| Variable | Required | Purpose |
|---|---:|---|
| `DISCORD_BOT_TOKEN` | Yes | Authenticates the bot with Discord |
| `DISCORD_TEST_GUILD_ID` | No | Syncs commands instantly to one development server |
| `LOG_LEVEL` | No | Controls application log verbosity; defaults to `INFO` |

If `DISCORD_TEST_GUILD_ID` is omitted, commands are synced globally and may take
longer to appear.

## Planned architecture

Later phases will add separate interfaces and implementations for:

- Yahoo OAuth and fantasy data access
- SQLite repositories for configuration, tokens, and alert state
- CSV and future live projection providers
- Lineup evaluation strategies and legal-swap validation
- Discord commands, embeds, and scheduled notification delivery

The Yahoo integration will begin read-only. No lineup, waiver, trade, or other
Yahoo mutation endpoints will be implemented unless that scope is explicitly
approved in a later phase.

## Troubleshooting

- **`DISCORD_BOT_TOKEN is required`**: create `.env` from `.env.example` and
  provide the bot token.
- **`DISCORD_TEST_GUILD_ID must be a Discord snowflake`**: copy the numeric
  server ID again; do not use a server name or channel ID.
- **Bot is online but `/ping` is missing**: confirm the bot was installed with
  `applications.commands` and that the test guild ID is correct.
- **Bot cannot respond with an embed**: confirm it has View Channels, Send
  Messages, and Embed Links in that channel.
