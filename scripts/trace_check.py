"""Verify a hand trace against a reference solution.

Usage:
    python scripts/trace_check.py --problem two-sum --input "2,7,11,15" --target 9
    python scripts/trace_check.py --problem rotated-search --input "4,5,6,7,0,1,2" --target 0
    python scripts/trace_check.py --problem trap --input "0,1,0,2,1,0,1,3,2,1,2,1"

Each solver returns (answer, steps) where steps is a list of human
readable state lines. verify() compares a claimed answer with the
reference answer so a worked sample in an explanation can be checked
before it is published.
"""
from __future__ import annotations

import argparse
import sys


def solve_two_sum(nums: list[int], target: int):
    seen: dict[int, int] = {}
    steps: list[str] = []
    for i, value in enumerate(nums):
        need = target - value
        steps.append(f"i={i} value={value} need={need} seen={dict(seen)}")
        if need in seen:
            answer = [seen[need], i]
            steps.append(f"found need {need} at index {seen[need]} -> answer {answer}")
            return answer, steps
        seen[value] = i
    steps.append("no pair found -> answer []")
    return [], steps


def solve_rotated_search(nums: list[int], target: int):
    lo, hi = 0, len(nums) - 1
    steps: list[str] = []
    while lo <= hi:
        mid = (lo + hi) // 2
        steps.append(
            f"lo={lo} hi={hi} mid={mid} nums[mid]={nums[mid]} "
            f"nums[lo]={nums[lo]} target={target}"
        )
        if nums[mid] == target:
            steps.append(f"found target at mid={mid}")
            return mid, steps
        if nums[lo] <= nums[mid]:  # left half is sorted
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:  # right half is sorted
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    steps.append("range empty -> answer -1")
    return -1, steps


def solve_trap(height: list[int]):
    lo, hi = 0, len(height) - 1
    left_max, right_max, water = 0, 0, 0
    steps: list[str] = []
    while lo < hi:
        steps.append(
            f"lo={lo} hi={hi} height[lo]={height[lo]} height[hi]={height[hi]} "
            f"left_max={left_max} right_max={right_max} water={water}"
        )
        if height[lo] < height[hi]:
            left_max = max(left_max, height[lo])
            water += left_max - height[lo]
            lo += 1
        else:
            right_max = max(right_max, height[hi])
            water += right_max - height[hi]
            hi -= 1
    steps.append(f"pointers met -> water={water}")
    return water, steps


SOLVERS = {
    "two-sum": solve_two_sum,
    "rotated-search": solve_rotated_search,
    "trap": solve_trap,
}


def parse_ints(text: str) -> list[int]:
    text = text.strip()
    if not text:
        return []
    return [int(part.strip()) for part in text.split(",") if part.strip() != ""]


def run_problem(problem: str, nums: list[int], target: int | None = None):
    if problem == "two-sum":
        if target is None:
            raise ValueError("two-sum requires --target")
        return solve_two_sum(nums, target)
    if problem == "rotated-search":
        if target is None:
            raise ValueError("rotated-search requires --target")
        return solve_rotated_search(nums, target)
    if problem == "trap":
        return solve_trap(nums)
    raise ValueError(f"unknown problem: {problem}")


def verify(problem: str, nums: list[int], claimed, target: int | None = None) -> bool:
    """Return True when claimed equals the reference answer."""
    answer, _steps = run_problem(problem, nums, target)
    return claimed == answer


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check a DSA worked sample trace.")
    parser.add_argument("--problem", required=True, choices=sorted(SOLVERS))
    parser.add_argument("--input", required=True, help="comma separated integers")
    parser.add_argument("--target", type=int, default=None)
    parser.add_argument("--expect", default=None,
                        help="optional expected answer, e.g. '[0, 1]', '4', or '6'")
    args = parser.parse_args(argv)

    nums = parse_ints(args.input)
    answer, steps = run_problem(args.problem, nums, args.target)
    for line in steps:
        print(line)
    print(f"answer: {answer}")

    if args.expect is not None:
        claimed_text = args.expect.strip()
        try:
            claimed = eval(claimed_text, {"__builtins__": {}}, {})  # noqa: S307 - local CLI check
        except Exception:
            claimed = claimed_text
        ok = claimed == answer
        print(f"expected: {claimed} -> {'MATCH' if ok else 'MISMATCH'}")
        return 0 if ok else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
