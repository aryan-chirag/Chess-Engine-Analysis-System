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