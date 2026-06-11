from cart import total, average


def test_total_with_discount():
    assert total([10, 20], discount=5) == 25


def test_total_no_discount():
    assert total([10, 20]) == 30


def test_average():
    assert average([10, 20]) == 15
