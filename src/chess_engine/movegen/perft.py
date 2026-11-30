"""Perft utility for validating legal move generation."""

from chess_engine.movegen.legality import generate_legal_moves


def perft(position, depth: int) -> int:
    """Count all legal positions reachable within the given depth."""

    if (
        isinstance(depth, bool)
        or not isinstance(depth, int)
        or depth < 0
    ):
        raise ValueError("Perft depth must be a non-negative integer.")

    if depth == 0:
        return 1

    moves = generate_legal_moves(position)

    if depth == 1:
        return len(moves)

    nodes = 0

    for move in moves:
        state = position.make_move(move)

        try:
            nodes += perft(position, depth - 1)

        finally:
            position.undo_move(move, state)

    return nodes