from aoc.dayNN.solution import parse, part1, part2

EXAMPLE = """\
"""


def test_part1() -> None:
    input = parse(EXAMPLE)
    assert part1(input) == 0


def test_part2() -> None:
    input = parse(EXAMPLE)
    assert part2(input) == 0
