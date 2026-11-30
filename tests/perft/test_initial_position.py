import pytest

from chess_engine.core.position import Position
from chess_engine.movegen.perft import perft


@pytest.mark.parametrize(
    ("depth", "expected_nodes"),
    [
        (0, 1),
        (1, 20),
        (2, 400),
        (3, 8902),
    ],
)
def test_initial_position_perft(depth, expected_nodes):
    position = Position.starting_position()

    assert perft(position, depth) == expected_nodes


def test_perft_preserves_position():
    position = Position.starting_position()

    original_board = position.board.squares.copy()
    original_hash = position.zobrist_hash
    original_side = position.side_to_move

    perft(position, 3)

    assert position.board.squares == original_board
    assert position.zobrist_hash == original_hash
    assert position.side_to_move == original_side


@pytest.mark.parametrize("depth", [-1, 1.5, True, "3"])
def test_perft_rejects_invalid_depth(depth):
    position = Position.starting_position()

    with pytest.raises(ValueError):
        perft(position, depth)