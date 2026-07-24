from __future__ import annotations

import logging

import discord
from discord import app_commands

from fantasy_lens_bot.advice import LineupAdvice, LineupMove, create_sample_advice
from fantasy_lens_bot.briefing import create_sample_briefing
from fantasy_lens_bot.config import Settings
from fantasy_lens_bot.strategy import InMemoryStrategyStore, LineupStrategy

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
    strategy_store = InMemoryStrategyStore()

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

    strategy_choices = [
        app_commands.Choice(name=strategy.label, value=strategy.value)
        for strategy in LineupStrategy
    ]

    async def send_strategy(
        interaction: discord.Interaction,
        choice: app_commands.Choice[str] | None,
    ) -> None:
        if choice is not None:
            strategy_store.set(interaction.user.id, LineupStrategy(choice.value))

        strategy = strategy_store.get(interaction.user.id)
        embed = discord.Embed(
            title="Lineup strategy",
            description=f"**{strategy.label}** is active.",
            color=discord.Color.blurple(),
        )
        embed.add_field(name="How it works", value=strategy.description, inline=False)
        embed.set_footer(text="Stored locally for this session; Yahoo is not connected")
        await interaction.response.send_message(embed=embed, ephemeral=True)

    @bot.tree.command(name="strategy", description="View or change your lineup strategy.")
    @app_commands.describe(choice="Choose how lineup advice handles projection and risk.")
    @app_commands.choices(choice=strategy_choices)
    async def strategy(
        interaction: discord.Interaction,
        choice: app_commands.Choice[str] | None = None,
    ) -> None:
        await send_strategy(interaction, choice)

    @bot.tree.command(name="strat", description="Shortcut for viewing or changing your lineup strategy.")
    @app_commands.describe(choice="Choose how lineup advice handles projection and risk.")
    @app_commands.choices(choice=strategy_choices)
    async def strat(
        interaction: discord.Interaction,
        choice: app_commands.Choice[str] | None = None,
    ) -> None:
        await send_strategy(interaction, choice)

    @bot.tree.command(name="advice", description="Review a fictional offline lineup recommendation.")
    async def advice(interaction: discord.Interaction) -> None:
        recommendation = create_sample_advice(strategy_store.get(interaction.user.id))
        embed = _advice_embed(recommendation)
        await interaction.response.send_message(embed=embed, ephemeral=True)

    return bot


def _advice_embed(advice: LineupAdvice) -> discord.Embed:
    change = advice.projection_difference
    change_text = f"+{change:.1f}" if change > 0 else f"{change:.1f}"
    embed = discord.Embed(
        title=f"Lineup advice - {advice.strategy.label}",
        description="Fictional offline demo - no Yahoo roster or projections are connected.",
        color=discord.Color.gold(),
    )
    embed.add_field(
        name="Projected lineup change",
        value=(
            f"Current: **{advice.current_projection:.1f}**\n"
            f"Recommended: **{advice.recommended_projection:.1f}**\n"
            f"Difference: **{change_text} points**"
        ),
        inline=False,
    )
    embed.add_field(
        name="Recommended moves",
        value=_format_moves(advice.moves),
        inline=False,
    )
    if advice.availability_watch:
        watch = "\n".join(
            _format_availability(player.name, player.availability, player.note)
            for player in advice.availability_watch
        )
        embed.add_field(name="Availability watch", value=watch, inline=False)
    embed.add_field(name="Strategy", value=advice.strategy.description, inline=False)
    embed.set_footer(text="Demo data only - legality and advice will use Yahoo data after approval")
    return embed


def _format_moves(moves: tuple[LineupMove, ...]) -> str:
    if not moves:
        return "Current lineup already matches this strategy."
    return "\n".join(
        (
            f"**{move.slot.label}:** Start **{move.incoming.name}** "
            f"({move.incoming.position_label}) over **{move.outgoing.name}** "
            f"({move.outgoing.position_label}) - "
            f"**+{move.projection_difference:.1f} projected points**"
        )
        for move in moves
    )


def _format_availability(name: str, availability: str, note: str | None) -> str:
    suffix = f" - {note}" if note else ""
    return f"**{name}:** {availability}{suffix}"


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
