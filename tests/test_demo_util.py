from __future__ import annotations

from sandcastle.demo_util import substract_numbers


def test_substract_numbers():
    assert substract_numbers(5, 3) == 2
    assert substract_numbers(3, 5) == -2
    assert substract_numbers(0, 0) == 0
