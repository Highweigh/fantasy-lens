# Fantasy Lens

Fantasy Lens is an early-stage, read-only Yahoo Fantasy Football analytics and Discord assistant. It is designed to turn authorized league context into focused matchup signals, roster analysis, and private weekly briefings.

**Project page:** [highweigh.github.io/fantasy-lens](https://highweigh.github.io/fantasy-lens/)

## Current status

The project is in foundation development. The initial Yahoo integration will request read-only access through OAuth 2.0 and will not edit lineups, submit transactions, or alter leagues.

Planned inputs include:

- League and scoring settings
- Teams and authorized-user rosters
- Matchups and standings
- Transactions and player availability

Planned outputs include:

- League-aware matchup summaries
- Roster and availability signals
- Private weekly briefings
- Opt-in Discord delivery

## Data practices

- Yahoo access is explicitly authorized by each user through OAuth.
- Initial API access is read-only.
- Data is used only for private fantasy-football analysis.
- Fantasy Lens does not support wagering, advertising, resale, or public redistribution of Yahoo data.
- Credentials will be encrypted, and operational caching will be kept to the minimum needed for low-volume use.
- Users will be able to disconnect their Yahoo account and revoke access.

## Development

Fantasy Lens is being built as a Discord-first assistant. The current bot lives
in [`discord-bot`](./discord-bot) and provides private `/ping` and `/brief`
slash commands using an entirely fictional offline fixture.

See the [Discord bot setup guide](./discord-bot/README.md) to configure the
bot token locally and start it. The public website is only a project landing
page; it is not required to use the bot.

No Yahoo credentials or real league data are used by the current MVP.

## Attribution

Fantasy data provided by [Yahoo Fantasy](https://football.fantasysports.yahoo.com/).

Fantasy Lens is an independent project and is not affiliated with or endorsed by Yahoo.
