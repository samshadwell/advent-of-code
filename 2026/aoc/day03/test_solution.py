from textwrap import dedent

import pytest

from aoc.day03.solution import parse, part1, part2

p1_testdata = [
    ("", 0),
    (
        dedent("""\
        ##
        ##
    """),
        1,
    ),
    (
        dedent("""\
        #...#
        .....
        .....
        .....
        #...#
    """),
        1,
    ),
    (
        dedent("""\
        #.###
        .##.#
        ##.##
        .#.#.
        .##.#
    """),
        1,
    ),
    (
        dedent("""\
        .##..
        .##.#
        .....
        #.##.
        ..##.
    """),
        2,
    ),
    (
        dedent("""\
        #.#.#
        .....
        #.#.#
        .....
        #.#.#
    """),
        5,
    ),
    (
        dedent("""\
        #####
        #####
        #####
        #####
        #####
    """),
        30,
    ),
]


@pytest.mark.parametrize("input,expected", p1_testdata)
def test_part1(input: str, expected: int) -> None:
    result = part1(parse(input))
    assert result == expected


p2_testdata = [
    ("", 0),
    (
        dedent("""\
        ##
        ##
    """),
        1,
    ),
    (
        dedent("""\
        .#...
        ....#
        .....
        #....
        ...#.
    """),
        1,
    ),
    (
        dedent("""\
        ....#..
        .......
        #......
        .......
        ......#
        .......
        ..#....
    """),
        1,
    ),
    (
        dedent("""\
        #..#..#
        .......
        .......
        #..#..#
        .......
        .......
        #..#..#
    """),
        6,
    ),
    (
        dedent("""\
        ..#....
        ....#..
        .#....#
        ...#...
        #....#.
        ..#....
        ....#..
    """),
        6,
    ),
    (
        dedent("""\
        #.###
        .##.#
        ##.##
        .#.#.
        .##.#
    """),
        5,
    ),
    (
        dedent("""\
        #######
        #######
        #######
        #######
        #######
        #######
        #######
    """),
        196,
    ),
]


@pytest.mark.parametrize("input,expected", p2_testdata)
def test_part2(input: str, expected: int) -> None:
    result = part2(parse(input))
    assert result == expected
