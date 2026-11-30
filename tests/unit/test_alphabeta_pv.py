from chess_engine.core.position import Position
from chess_engine.engine.alphabeta import alphabeta
from chess_engine.engine.iterative import iterative_deepening
from chess_engine.engine.transposition import TranspositionTable
from chess_engine.movegen.legality import generate_legal_moves
from chess_engine.notation.fen import generate_fen


def test_alphabeta_returns_principal_variation():
    position = Position.starting_position()

    result = alphabeta(position, 3)

    assert result.principal_variation
    assert result.principal_variation[0] == result.best_move


def test_principal_variation_contains_legal_moves():
    position = Position.starting_position()
    result = alphabeta(position, 3)

    states = []

    try:
        for move in result.principal_variation:
            legal_moves = generate_legal_moves(position)

            assert move in legal_moves

            state = position.make_move(move)
            states.append((move, state))

    finally:
        for move, state in reversed(states):
            position.undo_move(move, state)


def test_principal_variation_does_not_exceed_search_depth():
    position = Position.starting_position()

    result = alphabeta(position, 3)

    assert len(result.principal_variation) <= result.depth


def test_principal_variation_preserves_position():
    position = Position.starting_position()

    original_fen = generate_fen(position)
    original_hash = position.zobrist_hash

    alphabeta(position, 3)

    assert generate_fen(position) == original_fen
    assert position.zobrist_hash == original_hash


def test_depth_zero_search_returns_empty_principal_variation():
    position = Position.starting_position()

    result = alphabeta(position, 0)

    assert result.principal_variation == ()


def test_iterative_deepening_returns_principal_variation():
    position = Position.starting_position()

    result = iterative_deepening(position, 3)

    assert result.principal_variation
    assert result.principal_variation[0] == result.best_move
    assert len(result.principal_variation) <= result.depth


def test_iterative_deepening_preserves_position():
    position = Position.starting_position()

    original_fen = generate_fen(position)
    original_hash = position.zobrist_hash

    iterative_deepening(position, 3)

    assert generate_fen(position) == original_fen
    assert position.zobrist_hash == original_hash


def test_tt_cached_pv_is_a_legal_move():
    position = Position.starting_position()
    table = TranspositionTable()

    first_result = alphabeta(
        position,
        2,
        transposition_table=table,
    )

    second_result = alphabeta(
        position,
        2,
        transposition_table=table,
    )

    assert second_result.principal_variation
    assert second_result.principal_variation[0] == first_result.best_move
    assert second_result.principal_variation[0] in generate_legal_moves(position)