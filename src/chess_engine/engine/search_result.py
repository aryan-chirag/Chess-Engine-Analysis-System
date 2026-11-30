"""Stores the result and statistics of a chess search."""

from dataclasses import dataclass

from chess_engine.core.move import Move


@dataclass(frozen=True, slots=True)
class SearchResult:
    """Contains the result of a completed chess search."""

    best_move: Move | None
    score: int
    depth: int
    nodes: int
    principal_variation: tuple[Move, ...] = ()
