from aoc.day08.solution import (
    Problem,
    generate_to_len,
    get_bounds,
    part1,
    part2,
    resolve_seed_idx,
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


def test_reverse() -> None:
    p = Problem("abcde", 0, 100)
    bounds = get_bounds(p, 19)
    assert 0 == resolve_seed_idx(p, 0, bounds)
    assert 0 == resolve_seed_idx(p, 5, bounds)
    assert 0 == resolve_seed_idx(p, 12, bounds)
    assert 0 == resolve_seed_idx(p, 18, bounds)

    assert 1 == resolve_seed_idx(p, 1, bounds)
    assert 1 == resolve_seed_idx(p, 7, bounds)
    assert 1 == resolve_seed_idx(p, 16, bounds)

    assert 2 == resolve_seed_idx(p, 2, bounds)
    assert 2 == resolve_seed_idx(p, 6, bounds)
    assert 2 == resolve_seed_idx(p, 10, bounds)
    assert 2 == resolve_seed_idx(p, 11, bounds)
    assert 2 == resolve_seed_idx(p, 17, bounds)

    assert 3 == resolve_seed_idx(p, 3, bounds)
    assert 3 == resolve_seed_idx(p, 9, bounds)
    assert 3 == resolve_seed_idx(p, 14, bounds)

    assert 4 == resolve_seed_idx(p, 4, bounds)
    assert 4 == resolve_seed_idx(p, 8, bounds)
    assert 4 == resolve_seed_idx(p, 13, bounds)
    assert 4 == resolve_seed_idx(p, 15, bounds)
    assert 4 == resolve_seed_idx(p, 19, bounds)


def test_part2() -> None:
    p = Problem("abcde", 60, 8)
    assert part2(p) == "edebcaac"
