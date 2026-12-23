from aoc.day05.solution import *

EXAMPLE = """\
[9] [*9] [/2] [1->9] [oct] [bksp]
"""


def test_parse() -> None:
    input = parse(EXAMPLE)
    assert input == [Append(9), Mult(9), Div(2), Substitute(1, 9), Octal(), Backspace()]


def test_apply() -> None:
    # Append
    assert apply(0, Append(3)) == 3
    assert apply(3, Append(3)) == 33
    # Mult
    assert apply(0, Mult(11)) == 0
    assert apply(123, Mult(11)) == 1353
    # Div
    assert apply(118, Div(7)) == 16
    assert apply(16, Div(7)) == 2
    # Substitute
    assert apply(101, Substitute(1, 8)) == 808
    assert apply(0, Substitute(0, 8)) == 8
    # Octal
    assert apply(123, Octal()) == 173
    assert apply(173, Octal()) == 255
    # Backspace
    assert apply(26, Backspace()) == 2
    assert apply(2, Backspace()) == 0
    assert apply(0, Backspace()) == 0


def test_part1() -> None:
    input = parse(EXAMPLE)
    assert part1(input) == 4268


def test_part2() -> None:
    input = parse(EXAMPLE)
    assert part2(input) == 35332647
