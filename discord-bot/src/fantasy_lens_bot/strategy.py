from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum


class LineupStrategy(StrEnum):
    HIGHEST_PROJECTED = "highest-projected"
    SAFE = "safe"
    BALANCED = "balanced"
    UPSIDE = "upside"

    @property
    def label(self) -> str:
        return {
            LineupStrategy.HIGHEST_PROJECTED: "Highest projected",
            LineupStrategy.SAFE: "Safe",
            LineupStrategy.BALANCED: "Balanced",
            LineupStrategy.UPSIDE: "Upside",
        }[self]

    @property
    def description(self) -> str:
        return {
            LineupStrategy.HIGHEST_PROJECTED: "Follows the highest projected legal lineup.",
            LineupStrategy.SAFE: "Penalizes availability risk and volatile outcomes.",
            LineupStrategy.BALANCED: "Follows projections unless availability risk is meaningful.",
            LineupStrategy.UPSIDE: "Favors ceiling when the underlying projections are close.",
        }[self]


@dataclass
class InMemoryStrategyStore:
    """Temporary per-user preferences until SQLite storage is introduced."""

    default: LineupStrategy = LineupStrategy.BALANCED
    _strategies: dict[int, LineupStrategy] = field(default_factory=dict)

    def get(self, user_id: int) -> LineupStrategy:
        return self._strategies.get(user_id, self.default)

    def set(self, user_id: int, strategy: LineupStrategy) -> None:
        self._strategies[user_id] = strategy
