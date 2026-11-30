from chess_engine.core.constants import parse_square
from chess_engine.core.move import Move
from chess_engine.engine.search_result import SearchResult


def test_search_result_stores_search_information():
    move = Move(
        parse_square("e2"),
        parse_square("e4"),
    )

    result = SearchResult(
        best_move=move,
        score=35,
        depth=4,
        nodes=1200,
        principal_variation=(move,),
    )

    assert result.best_move == move
    assert result.score == 35
    assert result.depth == 4
    assert result.nodes == 1200
    assert result.principal_variation == (move,)


def test_search_result_allows_no_best_move():
    result = SearchResult(
        best_move=None,
        score=0,
        depth=0,
        nodes=1,
    )

    assert result.best_move is None
    assert result.principal_variation == ()


def test_search_result_is_immutable():
    result = SearchResult(
        best_move=None,
        score=0,
        depth=1,
        nodes=1,
    )

    try:
        result.score = 100
        assert False, "SearchResult should be immutable."
    except AttributeError:
        pass