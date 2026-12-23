from aoc.day06.solution import p2_generic, parse, part1

EXAMPLE = """\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""


def test_parse() -> None:
    g = parse(EXAMPLE)
    expected = {
        1: {3, 4, 6},
        2: {5, 9},
        3: {1, 8},
        4: {1, 9},
        5: {2, 6, 7},
        6: {1, 5, 8, 9},
        7: {5, 8},
        8: {3, 6, 7},
        9: {2, 4, 6},
    }
    assert g == expected


def test_part1() -> None:
    input = parse(EXAMPLE)
    assert part1(input) == 6


def test_part2() -> None:
    g = parse(EXAMPLE)
    assert p2_generic(g, (11, 20), (10, 22), (12, 20), 7) == (12, 22)
