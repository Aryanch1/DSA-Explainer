import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from trace_check import (
    parse_ints,
    run_problem,
    solve_rotated_search,
    solve_trap,
    solve_two_sum,
    verify,
)


# Two Sum
def test_two_sum_sample():
    answer, steps = solve_two_sum([2, 7, 11, 15], 9)
    assert answer == [0, 1]
    assert any("need=7" in s for s in steps)


def test_two_sum_later_pair():
    answer, _ = solve_two_sum([3, 2, 4], 6)
    assert answer == [1, 2]


def test_two_sum_no_pair():
    answer, _ = solve_two_sum([1, 2, 3], 99)
    assert answer == []


def test_two_sum_verify_true_and_false():
    assert verify("two-sum", [2, 7, 11, 15], [0, 1], target=9) is True
    assert verify("two-sum", [2, 7, 11, 15], [0, 2], target=9) is False


# Search in Rotated Sorted Array
def test_rotated_sample():
    answer, steps = solve_rotated_search([4, 5, 6, 7, 0, 1, 2], 0)
    assert answer == 4
    assert steps[-1] == "found target at mid=4"


def test_rotated_not_found():
    answer, _ = solve_rotated_search([4, 5, 6, 7, 0, 1, 2], 3)
    assert answer == -1


def test_rotated_single_element():
    assert solve_rotated_search([1], 1)[0] == 0
    assert solve_rotated_search([1], 0)[0] == -1


def test_rotated_not_rotated():
    assert solve_rotated_search([1, 2, 3, 4, 5], 3)[0] == 2


# Trapping Rain Water
def test_trap_sample():
    answer, _ = solve_trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1])
    assert answer == 6


def test_trap_second_sample():
    answer, _ = solve_trap([4, 2, 0, 3, 2, 5])
    assert answer == 9


def test_trap_flat_and_empty():
    assert solve_trap([])[0] == 0
    assert solve_trap([3, 3, 3])[0] == 0
    assert solve_trap([5])[0] == 0


# Helpers
def test_parse_ints():
    assert parse_ints("2,7,11,15") == [2, 7, 11, 15]
    assert parse_ints("") == []
    assert parse_ints(" -1, 0 , 3 ") == [-1, 0, 3]


def test_run_problem_dispatch():
    assert run_problem("trap", [4, 2, 0, 3, 2, 5])[0] == 9
    assert run_problem("rotated-search", [4, 5, 6, 7, 0, 1, 2], 0)[0] == 4
