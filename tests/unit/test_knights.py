import pytest

from chess_engine.core.constants import parse_square
from chess_engine.core.position import Position
from chess_engine.core.pieces import (
    Color,
    PieceType,
    make_piece,
)
from chess_engine.core.move import MoveFlag
from chess_engine.movegen.knights import generate_knight_moves


def move_set(moves):
    return {move.to_uci() for move in moves}


def empty_position():

    position = Position.starting_position()

    position.board.clear()

    position.board.set_piece(
        parse_square("e1"),
        make_piece(Color.WHITE, PieceType.KING),
    )

    position.board.set_piece(
        parse_square("e8"),
        make_piece(Color.BLACK, PieceType.KING),
    )

    return position


def test_white_knights_starting_position():

    position = Position.starting_position()

    moves = generate_knight_moves(position)

    assert len(moves) == 4

    assert move_set(moves) == {
        "b1a3",
        "b1c3",
        "g1f3",
        "g1h3",
    }


def test_black_knights_starting_position():

    position = Position.starting_position()

    position.side_to_move = Color.BLACK

    moves = generate_knight_moves(position)

    assert len(moves) == 4

    assert move_set(moves) == {
        "b8a6",
        "b8c6",
        "g8f6",
        "g8h6",
    }


def test_knight_has_eight_moves_from_center():

    position = empty_position()

    position.board.set_piece(
        parse_square("d4"),
        make_piece(Color.WHITE, PieceType.KNIGHT),
    )

    moves = generate_knight_moves(position)

    assert len(moves) == 8


def test_knight_can_jump_over_pieces():

    position = empty_position()

    position.board.set_piece(
        parse_square("d4"),
        make_piece(Color.WHITE, PieceType.KNIGHT),
    )

    position.board.set_piece(
        parse_square("d5"),
        make_piece(Color.WHITE, PieceType.PAWN),
    )

    position.board.set_piece(
        parse_square("e4"),
        make_piece(Color.BLACK, PieceType.PAWN),
    )

    moves = generate_knight_moves(position)

    assert len(moves) == 8


def test_knight_cannot_land_on_own_piece():

    position = empty_position()

    position.board.set_piece(
        parse_square("d4"),
        make_piece(Color.WHITE, PieceType.KNIGHT),
    )

    position.board.set_piece(
        parse_square("e6"),
        make_piece(Color.WHITE, PieceType.PAWN),
    )

    moves = generate_knight_moves(position)

    assert "d4e6" not in move_set(moves)


def test_knight_can_capture_enemy_piece():

    position = empty_position()

    position.board.set_piece(
        parse_square("d4"),
        make_piece(Color.WHITE, PieceType.KNIGHT),
    )

    position.board.set_piece(
        parse_square("e6"),
        make_piece(Color.BLACK, PieceType.PAWN),
    )

    moves = generate_knight_moves(position)

    target_move = next(
        move for move in moves
        if move.to_uci() == "d4e6"
    )

    assert target_move.flags & MoveFlag.CAPTURE
    assert target_move.is_capture


def test_knight_cannot_capture_king():

    position = empty_position()

    position.board.set_piece(
        parse_square("d4"),
        make_piece(Color.WHITE, PieceType.KNIGHT),
    )

    position.board.set_piece(
        parse_square("e6"),
        make_piece(Color.BLACK, PieceType.KING),
    )

    moves = generate_knight_moves(position)

    assert "d4e6" not in move_set(moves)


def test_knight_on_corner_has_two_moves():

    position = empty_position()

    position.board.set_piece(
        parse_square("a1"),
        make_piece(Color.WHITE, PieceType.KNIGHT),
    )

    moves = generate_knight_moves(position)

    assert len(moves) == 2

    assert move_set(moves) == {
        "a1b3",
        "a1c2",
    }


def test_knight_on_edge_has_four_moves():

    position = empty_position()

    position.board.set_piece(
        parse_square("a4"),
        make_piece(Color.WHITE, PieceType.KNIGHT),
    )

    moves = generate_knight_moves(position)

    assert len(moves) == 4

    assert move_set(moves) == {
        "a4b2",
        "a4c3",
        "a4c5",
        "a4b6",
    }


def test_black_knight_does_not_generate_white_moves():

    position = empty_position()

    position.board.set_piece(
        parse_square("d4"),
        make_piece(Color.BLACK, PieceType.KNIGHT),
    )

    moves = generate_knight_moves(position)

    assert moves == []