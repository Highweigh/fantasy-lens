from __future__ import annotations

from dataclasses import dataclass

from fantasy_lens_bot.strategy import LineupStrategy


@dataclass(frozen=True)
class FantasyPlayer:
    name: str
    eligible_positions: tuple[str, ...]
    projection: float
    availability: str = "Available"
    note: str | None = None
    safe_penalty: float = 0.0
    upside_bonus: float = 0.0

    @property
    def position_label(self) -> str:
        return "/".join(self.eligible_positions)


@dataclass(frozen=True)
class LineupSlot:
    label: str
    eligible_positions: tuple[str, ...]


@dataclass(frozen=True)
class LineupMove:
    slot: LineupSlot
    outgoing: FantasyPlayer
    incoming: FantasyPlayer

    @property
    def projection_difference(self) -> float:
        return round(self.incoming.projection - self.outgoing.projection, 1)


@dataclass(frozen=True)
class LineupAdvice:
    strategy: LineupStrategy
    current_lineup: tuple[FantasyPlayer, ...]
    recommended_lineup: tuple[FantasyPlayer, ...]
    slots: tuple[LineupSlot, ...]

    @property
    def current_projection(self) -> float:
        return round(sum(player.projection for player in self.current_lineup), 1)

    @property
    def recommended_projection(self) -> float:
        return round(sum(player.projection for player in self.recommended_lineup), 1)

    @property
    def projection_difference(self) -> float:
        return round(self.recommended_projection - self.current_projection, 1)

    @property
    def moves(self) -> tuple[LineupMove, ...]:
        return tuple(
            LineupMove(slot, current, recommended)
            for slot, current, recommended in zip(
                self.slots, self.current_lineup, self.recommended_lineup, strict=True
            )
            if current != recommended
        )

    @property
    def availability_watch(self) -> tuple[FantasyPlayer, ...]:
        relevant_players = (*self.current_lineup, *self.recommended_lineup)
        watched: dict[str, FantasyPlayer] = {}
        for player in relevant_players:
            if player.availability != "Available":
                watched[player.name] = player
        return tuple(watched.values())


def create_sample_advice(strategy: LineupStrategy) -> LineupAdvice:
    """Return a deterministic fictional lineup recommendation for Discord development."""
    slots = (
        LineupSlot("QB", ("QB",)),
        LineupSlot("RB", ("RB",)),
        LineupSlot("RB", ("RB",)),
        LineupSlot("WR", ("WR",)),
        LineupSlot("WR", ("WR",)),
        LineupSlot("TE", ("TE",)),
        LineupSlot("FLEX", ("RB", "WR", "TE")),
        LineupSlot("K", ("K",)),
        LineupSlot("DEF", ("DEF",)),
    )
    players = (
        FantasyPlayer("Cal Mercer", ("QB",), 20.8),
        FantasyPlayer("Jordan Vale", ("RB",), 16.1),
        FantasyPlayer("Theo Grant", ("RB",), 12.4),
        FantasyPlayer("Rocco Chen", ("RB",), 13.0, upside_bonus=0.4),
        FantasyPlayer("Eli Bennett", ("WR",), 17.3),
        FantasyPlayer(
            "Marcus Reed",
            ("WR",),
            13.5,
            availability="Questionable",
            note="Limited in fictional Thursday practice",
            safe_penalty=3.0,
            upside_bonus=1.4,
        ),
        FantasyPlayer("Dante Flores", ("WR",), 10.7),
        FantasyPlayer("Malik Reed", ("WR",), 14.1, upside_bonus=2.2),
        FantasyPlayer("Devin Cross", ("WR",), 11.6),
        FantasyPlayer("Noah Price", ("TE",), 9.2),
        FantasyPlayer("Owen Park", ("K",), 8.1),
        FantasyPlayer("Raleigh DEF", ("DEF",), 7.5),
    )
    current_names = (
        "Cal Mercer",
        "Jordan Vale",
        "Theo Grant",
        "Eli Bennett",
        "Marcus Reed",
        "Noah Price",
        "Dante Flores",
        "Owen Park",
        "Raleigh DEF",
    )
    by_name = {player.name: player for player in players}
    current_lineup = tuple(by_name[name] for name in current_names)
    recommended_lineup = _optimize_lineup(players, slots, strategy)
    return LineupAdvice(strategy, current_lineup, recommended_lineup, slots)


def is_legal_assignment(player: FantasyPlayer, slot: LineupSlot) -> bool:
    return bool(set(player.eligible_positions) & set(slot.eligible_positions))


def _optimize_lineup(
    players: tuple[FantasyPlayer, ...],
    slots: tuple[LineupSlot, ...],
    strategy: LineupStrategy,
) -> tuple[FantasyPlayer, ...]:
    candidates_by_slot = tuple(
        tuple(player for player in players if is_legal_assignment(player, slot)) for slot in slots
    )
    best_lineup: tuple[FantasyPlayer, ...] | None = None
    best_score = float("-inf")

    def search(
        slot_index: int,
        selected_names: frozenset[str],
        lineup: tuple[FantasyPlayer, ...],
        score: float,
    ) -> None:
        nonlocal best_lineup, best_score
        if slot_index == len(slots):
            if score > best_score:
                best_lineup = lineup
                best_score = score
            return

        for player in candidates_by_slot[slot_index]:
            if player.name in selected_names:
                continue
            search(
                slot_index + 1,
                selected_names | {player.name},
                (*lineup, player),
                score + _strategy_score(player, strategy),
            )

    search(0, frozenset(), (), 0.0)

    if best_lineup is None:
        raise ValueError("No legal lineup is available for the configured roster slots.")
    return best_lineup


def _strategy_score(player: FantasyPlayer, strategy: LineupStrategy) -> float:
    if player.availability == "Out":
        return float("-inf")
    if strategy is LineupStrategy.HIGHEST_PROJECTED:
        return player.projection
    if strategy is LineupStrategy.SAFE:
        return player.projection - player.safe_penalty
    if strategy is LineupStrategy.BALANCED:
        return player.projection - (player.safe_penalty * 0.5)
    if strategy is LineupStrategy.UPSIDE:
        return player.projection + player.upside_bonus
    raise ValueError(f"Unsupported strategy: {strategy}")
