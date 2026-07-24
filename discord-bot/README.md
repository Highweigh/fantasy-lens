# Yahoo Fantasy Football Discord Bot

A private, read-only Yahoo Fantasy Football assistant with Discord as its main
interface.

The current MVP uses fictional offline fixtures to test Discord interactions.
Yahoo OAuth, SQLite storage, real rosters, CSV projections, and scheduled
alerts remain intentionally reserved for later phases.

## Phase 1 features

- Python and `discord.py`
- Discord slash commands: `/ping`, `/brief`, `/advice`, `/strategy`, and `/strat`
- Embed response showing bot latency
- Fictional, legal lineup recommendations with projected-point differences
- Per-user in-memory strategy preference: Highest projected, Safe, Balanced, or Upside
- Environment-based configuration
- Development-guild command sync for fast local iteration
- Source layout that can later be packaged for an always-on host
- No credentials or tokens stored in source control

## Available slash commands

| Command | What it does | Data source |
|---|---|---|
| `/ping` | Confirms the bot is online and shows Discord gateway latency. | Live Discord connection only |
| `/brief` | Shows a sample weekly matchup briefing. | Fictional offline fixture |
| `/advice` | Recommends only legal fictional lineup swaps and shows projected-point changes. | Fictional offline roster and projections |
| `/strategy` | Views or changes your recommendation strategy. | In-memory session preference |
| `/strat` | Shorthand for `/strategy`. | In-memory session preference |

Available strategies are **Highest projected**, **Safe**, **Balanced**, and
**Upside**. Preferences are specific to your Discord user, but reset whenever
the bot restarts until SQLite storage is added.

When adding or changing a slash command, update this table and the root
[`README.md`](../README.md) in the same change.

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

In Discord, enable **User Settings > Advanced > Developer Mode**. Right-click
your private server, select **Copy Server ID**, and save it for the next step.

## 3. Set up locally on Windows PowerShell

```powershell
cd "C:\Users\Andrew\Documents\Fantasy Lens\discord-bot"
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
Synced command(s) to development guild ...
Connected to Discord as ...
```

In the configured Discord server, run `/ping` to check the connection or `/brief`
to view the fictional offline weekly briefing. Use `/advice` to view an offline
lineup recommendation, and `/strategy` (or `/strat`) to select a strategy. The
`/ping` command returns a green embed containing `Pong!` and the current gateway
latency.

`/advice` uses fictional roster, availability, and projection data. It does not
read Yahoo data, and each response states that clearly. Strategy preferences are
held in memory for the current bot process and reset when the bot restarts.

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
