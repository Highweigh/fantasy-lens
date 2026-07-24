from __future__ import annotations

import logging

import discord
from discord import app_commands

from fantasy_lens_bot.briefing import create_sample_briefing
from fantasy_lens_bot.config import Settings

logger = logging.getLogger(__name__)


class FantasyLensBot(discord.Client):
    def __init__(self, settings: Settings) -> None:
        super().__init__(intents=discord.Intents.none())
        self.settings = settings
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self) -> None:
        if self.settings.test_guild_id is not None:
            guild = discord.Object(id=self.settings.test_guild_id)
            self.tree.copy_global_to(guild=guild)
            synced = await self.tree.sync(guild=guild)
            logger.info("Synced %d command(s) to development guild %s.", len(synced), guild.id)
            return

        synced = await self.tree.sync()
        logger.info("Synced %d global command(s).", len(synced))

    async def on_ready(self) -> None:
        if self.user is not None:
            logger.info("Connected to Discord as %s (ID: %s).", self.user, self.user.id)


def create_bot(settings: Settings) -> FantasyLensBot:
    bot = FantasyLensBot(settings)

    @bot.tree.command(name="ping", description="Check whether the bot is online.")
    async def ping(interaction: discord.Interaction) -> None:
        latency_ms = round(bot.latency * 1000)
        embed = discord.Embed(
            title="Pong!",
            description="Fantasy Lens is online and responding.",
            color=discord.Color.green(),
        )
        embed.add_field(name="Gateway latency", value=f"{latency_ms} ms", inline=True)
        embed.set_footer(text="Phase 1 connection check")
        await interaction.response.send_message(embed=embed, ephemeral=True)

    @bot.tree.command(
        name="brief",
        description="Show this week's fictional Fantasy Lens briefing.",
    )
    async def briefing(interaction: discord.Interaction) -> None:
        weekly = create_sample_briefing()
        embed = discord.Embed(
            title=weekly.title,
            description=f"**{weekly.headline}**\n{weekly.summary}",
            color=discord.Color.teal(),
        )
        embed.add_field(
            name="Projected matchup",
            value=(
                f"{weekly.home_team}: **{weekly.home_projection:.1f}**\n"
                f"{weekly.away_team}: **{weekly.away_projection:.1f}**\n"
                f"Edge: **{weekly.projected_leader} +{weekly.projected_edge:.1f}**"
            ),
            inline=False,
        )
        embed.add_field(
            name="Watch this week",
            value="\n".join(f"- {item}" for item in weekly.watch_items),
            inline=False,
        )
        embed.add_field(name="Scoring context", value=weekly.scoring_context, inline=False)
        embed.set_footer(text="Fictional offline fixture - no Yahoo data used")
        await interaction.response.send_message(embed=embed, ephemeral=True)

    return bot


def configure_logging(level: str) -> None:
    logging.basicConfig(
        level=getattr(logging, level),
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )


def run() -> None:
    settings = Settings.from_env()
    configure_logging(settings.log_level)
    bot = create_bot(settings)
    bot.run(settings.discord_bot_token, log_handler=None)