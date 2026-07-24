from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class PlayerSignal:
    name: str
    position: str
    projection: float
    availability: str = "Available"
    note: str | None = None


@dataclass(frozen=True)
class WeeklyBriefing:
    league_name: str
    week: int
    home_team: str
    away_team: str
    home_projection: float
    away_projection: float
    headline: str
    summary: str
    watch_items: tuple[str, ...]
    scoring_context: str

    @property
    def title(self) -> str:
        return f"{self.league_name} - Week {self.week} briefing"

    @property
    def projected_edge(self) -> float:
        return round(abs(self.home_projection - self.away_projection), 1)

    @property
    def projected_leader(self) -> str:
        return self.home_team if self.home_projection >= self.away_projection else self.away_team


def create_sample_briefing() -> WeeklyBriefing:
    """Return a deterministic, entirely fictional briefing for Discord development."""
    north_harbor = (
        PlayerSignal("Cal Mercer", "QB", 20.8),
        PlayerSignal("Jordan Vale", "RB", 16.1),
        PlayerSignal("Theo Grant", "RB", 12.4),
        PlayerSignal("Eli Bennett", "WR", 17.3),
        PlayerSignal("Marcus Reed", "WR", 11.8, "Questionable", "Limited in Thursday practice"),
        PlayerSignal("Noah Price", "TE", 9.2),
        PlayerSignal("Dante Flores", "WR", 10.7),
        PlayerSignal("Owen Park", "K", 8.1),
        PlayerSignal("Raleigh DEF", "DEF", 7.5),
    )
    sunday_club = (
        PlayerSignal("Miles Carter", "QB", 19.6),
        PlayerSignal("Andre Knox", "RB", 15.7),
        PlayerSignal("Jalen Brooks", "RB", 11.1, "Out", "Ruled out - hamstring"),
        PlayerSignal("Isaiah Cole", "WR", 18.4),
        PlayerSignal("Parker Dunn", "WR", 12.6),
        PlayerSignal("Gavin Ross", "TE", 8.3),
        PlayerSignal("Kieran Moss", "WR", 9.8),
        PlayerSignal("Luca Stone", "K", 7.8),
        PlayerSignal("Phoenix DEF", "DEF", 6.9),
    )
    home_projection = sum(player.projection for player in north_harbor)
    away_projection = sum(player.projection for player in sunday_club)
    leader = "North Harbor" if home_projection >= away_projection else "Sunday Club"
    edge = abs(home_projection - away_projection)
    watch_items = tuple(
        f"{player.name} ({player.position}): {player.availability.lower()} - {player.note}."
        for player in (*north_harbor, *sunday_club)
        if player.availability != "Available"
    )

    return WeeklyBriefing(
        league_name="Harbor City Friends",
        week=8,
        home_team="North Harbor",
        away_team="Sunday Club",
        home_projection=home_projection,
        away_projection=away_projection,
        headline=f"{leader} has a {edge:.1f}-point projected edge.",
        summary=(
            "This is a close matchup. Availability is the key swing factor, so review "
            "inactive news before kickoff."
        ),
        watch_items=watch_items,
        scoring_context="Full PPR: 1 point per reception; 4 points per passing touchdown.",
    )