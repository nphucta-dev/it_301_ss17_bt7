from flash_sale import insert_sorted


def test_empty():
    board = []
    assert insert_sorted(board, 59) == 0
    assert board == [59]


def test_cheapest():
    board = [49, 79, 89, 99, 99, 99, 149]
    assert insert_sorted(board, 29) == 0
    assert board == [29, 49, 79, 89, 99, 99, 99, 149]


def test_most_expensive():
    board = [29, 49, 79, 89, 99, 99, 99, 149]
    assert insert_sorted(board, 199) == 8
    assert board == [29, 49, 79, 89, 99, 99, 99, 149, 199]


def test_equal_price():
    class Price(int):
        pass

    old1, old2, new = Price(99), Price(99), Price(99)
    board = [49, 79, 89, old1, old2, 149]
    assert insert_sorted(board, new) == 5
    assert board == [49, 79, 89, 99, 99, 99, 149]
    assert board[3] is old1 and board[4] is old2 and board[5] is new


def test_middle():
    board = [49, 79, 99, 99, 149]
    assert insert_sorted(board, 89) == 2
    assert board == [49, 79, 89, 99, 99, 149]
