"""Material-based chess position evaluation."""

from chess_engine.core.pieces import (
    Color,
    EMPTY,
    piece_color,
    piece_type,
)
from chess_engine.engine.evaluation_terms import MATERIAL_VALUES


def evaluate(position) -> int:
    """Evaluate a position from the side-to-move perspective.

    Positive scores favor the side to move.
    Negative scores favor the opponent.
    """

    score = 0

    for square in position.board.iter_squares():
        piece = position.board.get_piece(square)

        if piece == EMPTY:
            continue

        value = MATERIAL_VALUES[piece_type(piece)]

        if piece_color(piece) == position.side_to_move:
            score += value
        else:
            score -= value

    return score