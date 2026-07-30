from __future__ import annotations

from sandcastle.demo_util import multiply_numbers


def test_multiply_numbers():
    assert multiply_numbers(2, 3) == 6


def test_multiply_numbers_with_zero():
    assert multiply_numbers(5, 0) == 0


def test_multiply_numbers_with_negative():
    assert multiply_numbers(-4, 3) == -12
