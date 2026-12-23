from aoc.day07.solution import Between, Fixed, Location, Relative, parse, part1, part2

EXAMPLE = """\
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""


def test_parse() -> None:
    result = parse(EXAMPLE)
    expected = {
        "A": Fixed(Location(10606, 13707)),
        "B": Relative("A", Location(17, -161)),
        "C": Relative("D", Location(-91, 60)),
        "E": Fixed(Location(10379, 13888)),
        "G": Relative("H", Location(0, 0)),
        "SHOVEL": Between("F", "C"),
        "F": Fixed(Location(9960, 13817)),
        "D": Between("E", "B"),
    }
    assert result == expected


def test_part1() -> None:
    input = parse(EXAMPLE)
    assert part1(input) == Location(10185, 13797)


def test_part2() -> None:
    input = parse(EXAMPLE)
    assert part2(input) == 0
