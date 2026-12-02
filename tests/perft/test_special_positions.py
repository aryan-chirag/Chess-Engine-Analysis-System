import pytest

from chess_engine.movegen.perft import perft
from chess_engine.notation.fen import parse_fen, generate_fen


KIWIPETE_FEN = (
    "r3k2r/p1ppqpb1/bn2pnp1/3PN3/"
    "1p2P3/2N2Q1p/PPPBBPPP/R3K2R w KQkq - 0 1"
)


@pytest.mark.parametrize(
    ("depth", "expected_nodes"),
    [
        (1, 48),
        (2, 2039),
        (3, 97862),
    ],
)
def test_kiwipete_perft(depth, expected_nodes):
    position = parse_fen(KIWIPETE_FEN)

    assert perft(position, depth) == expected_nodes


def test_kiwipete_perft_preserves_position():
    position = parse_fen(KIWIPETE_FEN)

    original_fen = generate_fen(position)
    original_hash = position.zobrist_hash

    perft(position, 3)

    assert generate_fen(position) == original_fen
    assert position.zobrist_hash == original_hash


POSITION_3_FEN = (
    "8/2p5/3p4/KP5r/1R3p1k/8/4P1P1/8 w - - 0 1"
)


@pytest.mark.parametrize(
    ("depth", "expected_nodes"),
    [
        (1, 14),
        (2, 191),
        (3, 2812),
        pytest.param(4, 43238, marks=pytest.mark.slow),
        pytest.param(5, 674624, marks=pytest.mark.slow),
    ],
)
def test_position_3_perft(depth, expected_nodes):
    position = parse_fen(POSITION_3_FEN)

    assert perft(position, depth) == expected_nodes


pytest.mark.slow
def test_position_3_perft_preserves_position():
    position = parse_fen(POSITION_3_FEN)

    original_fen = generate_fen(position)
    original_hash = position.zobrist_hash

    perft(position, 4)

    assert generate_fen(position) == original_fen
    assert position.zobrist_hash == original_hash


POSITION_4_FEN = (
    "r3k2r/Pppp1ppp/1b3nbN/nP6/"
    "BBP1P3/q4N2/Pp1P2PP/R2Q1RK1 w kq - 0 1"
)


@pytest.mark.parametrize(
    ("depth", "expected_nodes"),
    [
        (1, 6),
        (2, 264),
        (3, 9467),
        pytest.param(4, 422333, marks=pytest.mark.slow),
    ],
)
def test_position_4_perft(depth, expected_nodes):
    position = parse_fen(POSITION_4_FEN)

    assert perft(position, depth) == expected_nodes


pytest.mark.slow
def test_position_4_perft_preserves_position():
    position = parse_fen(POSITION_4_FEN)

    original_fen = generate_fen(position)
    original_hash = position.zobrist_hash

    perft(position, 3)

    assert generate_fen(position) == original_fen
    assert position.zobrist_hash == original_hash


POSITION_5_FEN = (
    "rnbq1k1r/pp1Pbppp/2p5/8/"
    "2B5/8/PPP1NnPP/RNBQK2R w KQ - 1 8"
)


@pytest.mark.parametrize(
    ("depth", "expected_nodes"),
    [
        (1, 44),
        (2, 1486),
        (3, 62379),
        pytest.param(4, 2103487, marks=pytest.mark.slow),
    ],
)
def test_position_5_perft(depth, expected_nodes):
    position = parse_fen(POSITION_5_FEN)

    assert perft(position, depth) == expected_nodes


pytest.mark.slow
def test_position_5_perft_preserves_position():
    position = parse_fen(POSITION_5_FEN)

    original_fen = generate_fen(position)
    original_hash = position.zobrist_hash

    perft(position, 3)

    assert generate_fen(position) == original_fen
    assert position.zobrist_hash == original_hash
