import pytest
from app import calculate_sum


def test_sum_basic():
    assert calculate_sum(1) == 2
    assert calculate_sum(3) == 12
    assert calculate_sum(5) == 30


def test_sum_zero():
    assert calculate_sum(0) == 0


def test_sum_negative():
    with pytest.raises(ValueError):
        calculate_sum(-3)