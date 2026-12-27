import pytest

from aoc.day08.solution import (
    Problem,
    generate_to_len,
    get_bounds,
    part1,
    part2,
    reverse,
    which_generation,
)


def test_generate() -> None:
    assert generate_to_len("abcde", 6) == "abcdea"
    assert generate_to_len("abcde", 8) == "abcdeacb"
    assert generate_to_len("abcde", 11) == "abcdeacbedc"
    assert (
        generate_to_len("abcde", 70)
        == "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc"
    )


def test_part1() -> None:
    p = Problem("abcde", 60, 8)
    assert part1(p) == "dceacbed"


def test_get_bounds() -> None:
    p = Problem("abcde", 60, 8)
    result = get_bounds(p, 15)
    assert result == [5, 6, 8, 11, 15, 20]


def test_which_generation() -> None:
    p = Problem("abcde", 60, 8)
    bounds = get_bounds(p, 19)
    assert 5 == which_generation(19, bounds, len(bounds) - 1)
    assert 5 == which_generation(18, bounds, len(bounds) - 1)
    assert 5 == which_generation(17, bounds, len(bounds) - 1)
    assert 5 == which_generation(16, bounds, len(bounds) - 1)
    assert 5 == which_generation(15, bounds, len(bounds) - 1)
    assert 4 == which_generation(14, bounds, len(bounds) - 1)
    assert 4 == which_generation(13, bounds, len(bounds) - 1)
    assert 4 == which_generation(12, bounds, len(bounds) - 1)
    assert 4 == which_generation(11, bounds, len(bounds) - 1)
    assert 3 == which_generation(10, bounds, len(bounds) - 1)
    assert 3 == which_generation(9, bounds, len(bounds) - 1)
    assert 3 == which_generation(8, bounds, len(bounds) - 1)
    assert 2 == which_generation(7, bounds, len(bounds) - 1)
    assert 2 == which_generation(6, bounds, len(bounds) - 1)
    assert 1 == which_generation(5, bounds, len(bounds) - 1)
    assert 0 == which_generation(4, bounds, len(bounds) - 1)
    assert 0 == which_generation(3, bounds, len(bounds) - 1)
    assert 0 == which_generation(2, bounds, len(bounds) - 1)
    assert 0 == which_generation(1, bounds, len(bounds) - 1)
    assert 0 == which_generation(0, bounds, len(bounds) - 1)


def test_reverse() -> None:
    p = Problem("abcde", 0, 100)
    bounds = get_bounds(p, 19)
    assert 0 == reverse(p, 0, bounds, len(bounds) - 1)
    assert 0 == reverse(p, 5, bounds, len(bounds) - 1)
    assert 0 == reverse(p, 12, bounds, len(bounds) - 1)
    assert 0 == reverse(p, 18, bounds, len(bounds) - 1)

    assert 1 == reverse(p, 1, bounds, len(bounds) - 1)
    assert 1 == reverse(p, 7, bounds, len(bounds) - 1)
    assert 1 == reverse(p, 16, bounds, len(bounds) - 1)

    assert 2 == reverse(p, 2, bounds, len(bounds) - 1)
    assert 2 == reverse(p, 6, bounds, len(bounds) - 1)
    assert 2 == reverse(p, 10, bounds, len(bounds) - 1)
    assert 2 == reverse(p, 11, bounds, len(bounds) - 1)
    assert 2 == reverse(p, 17, bounds, len(bounds) - 1)

    assert 3 == reverse(p, 3, bounds, len(bounds) - 1)
    assert 3 == reverse(p, 9, bounds, len(bounds) - 1)
    assert 3 == reverse(p, 14, bounds, len(bounds) - 1)

    assert 4 == reverse(p, 4, bounds, len(bounds) - 1)
    assert 4 == reverse(p, 8, bounds, len(bounds) - 1)
    assert 4 == reverse(p, 13, bounds, len(bounds) - 1)
    assert 4 == reverse(p, 15, bounds, len(bounds) - 1)
    assert 4 == reverse(p, 19, bounds, len(bounds) - 1)


@pytest.mark.skip(reason="Long-running test")
def test_part2() -> None:
    p = Problem("abcde", 60, 8)
    assert part2(p) == "edebcaac"
