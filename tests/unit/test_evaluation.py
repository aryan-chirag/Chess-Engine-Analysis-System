from chess_engine.core.board import Board
from chess_engine.core.constants import parse_square
from chess_engine.core.pieces import Color, PieceType, make_piece
from chess_engine.core.position import Position
from chess_engine.engine.evaluation import evaluate


def create_position(pieces, side_to_move=Color.WHITE):
    board = Board()

    for square, color, kind in pieces:
        board.set_piece(
            parse_square(square),
            make_piece(color, kind),
        )

    return Position(
        board=board,
        side_to_move=side_to_move,
    )


def test_equal_material_has_zero_score():
    position = Position.starting_position()

    assert evaluate(position) == 0


def test_white_material_advantage():
    position = create_position([
        ("e1", Color.WHITE, PieceType.KING),
        ("e8", Color.BLACK, PieceType.KING),
        ("a1", Color.WHITE, PieceType.ROOK),
    ])

    assert evaluate(position) == 500


def test_black_material_advantage():
    position = create_position([
        ("e1", Color.WHITE, PieceType.KING),
        ("e8", Color.BLACK, PieceType.KING),
        ("a8", Color.BLACK, PieceType.QUEEN),
    ])

    assert evaluate(position) == -900


def test_score_changes_with_side_to_move():
    pieces = [
        ("e1", Color.WHITE, PieceType.KING),
        ("e8", Color.BLACK, PieceType.KING),
        ("a1", Color.WHITE, PieceType.ROOK),
    ]

    white_position = create_position(
        pieces,
        Color.WHITE,
    )

    black_position = create_position(
        pieces,
        Color.BLACK,
    )

    assert evaluate(white_position) == 500
    assert evaluate(black_position) == -500


def test_material_evaluation_counts_multiple_pieces():
    position = create_position([
        ("e1", Color.WHITE, PieceType.KING),
        ("e8", Color.BLACK, PieceType.KING),
        ("a1", Color.WHITE, PieceType.ROOK),
        ("b1", Color.WHITE, PieceType.KNIGHT),
        ("a8", Color.BLACK, PieceType.PAWN),
    ])

    assert evaluate(position) == 500 + 320 - 100