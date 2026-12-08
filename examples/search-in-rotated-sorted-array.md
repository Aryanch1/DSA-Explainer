# Search in Rotated Sorted Array — LeetCode 33

## 1. Problem in plain words

You are given a list that was sorted in increasing order and then
rotated at an unknown point, so a suffix of the sorted list now sits at
the front. For example, `[0, 1, 2, 4, 5, 6, 7]` rotated becomes
`[4, 5, 6, 7, 0, 1, 2]`. Find the index of a given target value, or
return -1 if the target is not in the list. The solution must run in
logarithmic time.

## 2. The idea in one line

At every midpoint, one of the two halves is still fully sorted, so check
whether the target lies inside that sorted half and discard the other.

## 3. Workflow step by step

1. Set `lo` to the first index and `hi` to the last index.
2. While `lo` is at or before `hi`, compute `mid` as the middle index.
3. If the value at `mid` equals the target, return `mid`. Stop.
4. Check whether the left half, from `lo` to `mid`, is sorted by
   comparing the value at `lo` with the value at `mid`.
5. If the left half is sorted: if the target lies between those two
   values, discard the right half by moving `hi` to `mid - 1`.
   Otherwise discard the left half by moving `lo` to `mid + 1`.
6. If the left half is not sorted, the right half must be sorted: if
   the target lies between the value at `mid` and the value at `hi`,
   discard the left half. Otherwise discard the right half.
7. Repeat from step 2. If the range becomes empty, return -1.

## 4. Flowchart in Mermaid

```mermaid
flowchart TD
    A[Set lo to first index and hi to last] --> B{lo at or before hi}
    B -->|No| C[Return minus 1]
    B -->|Yes| D[Compute mid]
    D --> E{Value at mid equals target}
    E -->|Yes| F[Return mid]
    E -->|No| G{Left half is sorted}
    G -->|Yes| H{Target inside left half}
    G -->|No| I{Target inside right half}
    H -->|Yes| J[Move hi to mid minus 1]
    H -->|No| K[Move lo to mid plus 1]
    I -->|Yes| K
    I -->|No| J
    J --> B
    K --> B
```

## 5. Worked sample traced by hand

Sample: `nums = [4, 5, 6, 7, 0, 1, 2]`, `target = 0`.
Expected output: `4`.

| Step | lo | hi | mid | nums[mid] | What happens |
|---|---|---|---|---|---|
| 1 | 0 | 6 | 3 | 7 | Not the target. Left half [4, 5, 6, 7] is sorted. 0 is not between 4 and 7, so discard the left half. lo becomes 4. |
| 2 | 4 | 6 | 5 | 1 | Not the target. Left half [0, 1] is sorted. The check `nums[lo] <= target < nums[mid]` is `0 <= 0 < 1`, true, so discard the right half. hi becomes 4. |
| 3 | 4 | 4 | 4 | 0 | Equals the target. Return 4. |

Answer from the trace: `4`. This equals the expected output `4`.

Note on step 2 wording: the sorted half check uses the values at `lo`
and `mid`. With `lo = 4`, `nums[lo] = 0`, `mid = 5`, `nums[mid] = 1`,
the target 0 satisfies `0 <= 0 < 1`, so the search keeps the left side
and moves `hi` down to `mid - 1 = 4`, which is exactly where the target
sits.

## 6. Code in Java AND Python with comments

Java:

```java
class Solution {
    public int search(int[] nums, int target) {
        int lo = 0;
        int hi = nums.length - 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2; // overflow safe midpoint
            if (nums[mid] == target) {
                return mid;
            }
            if (nums[lo] <= nums[mid]) {
                // Left half is sorted, test membership in it.
                if (nums[lo] <= target && target < nums[mid]) {
                    hi = mid - 1;
                } else {
                    lo = mid + 1;
                }
            } else {
                // Right half is sorted, test membership in it.
                if (nums[mid] < target && target <= nums[hi]) {
                    lo = mid + 1;
                } else {
                    hi = mid - 1;
                }
            }
        }
        return -1;
    }
}
```

Python:

```python
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] == target:
                return mid
            if nums[lo] <= nums[mid]:
                # Left half is sorted, test membership in it.
                if nums[lo] <= target < nums[mid]:
                    hi = mid - 1
                else:
                    lo = mid + 1
            else:
                # Right half is sorted, test membership in it.
                if nums[mid] < target <= nums[hi]:
                    lo = mid + 1
                else:
                    hi = mid - 1
        return -1
```

## 7. Complexity

Time: O(log n). Each iteration picks a midpoint and discards one half
of the remaining range, so the range size goes n, n/2, n/4, and so on,
which reaches 1 after about log2(n) iterations. Each iteration does
constant work: a few comparisons and one midpoint calculation.

Space: O(1). Only the three index variables `lo`, `hi`, and `mid` are
kept, no matter how large the input is.

## 8. Edge cases

- Single element, `[1]` with target 1: `lo` and `hi` and `mid` are all
  0, the value matches, answer 0. With target 0, the range empties and
  the answer is -1.
- Target absent, `[4, 5, 6, 7, 0, 1, 2]` with target 3: the range
  shrinks to empty without a match and the code returns -1, as the
  statement requires.
- No rotation at all, `[1, 2, 3, 4, 5]` with target 3: the left half is
  sorted at every step, so the search behaves like ordinary binary
  search and returns 2.
- Target at the rotation point, the smallest value: in the sample the
  target 0 is exactly the first element of the second sorted run, and
  the sorted half membership test includes the `lo` endpoint, so it is
  found instead of being discarded.

## 9. Pattern name + 2 related problems

Pattern: **Binary Search on a Rotated Array** — ordinary binary search
plus one extra test per step that identifies which half stayed sorted.

Related problems:

- LeetCode 153, Find Minimum in Rotated Sorted Array: same rotated
  structure, but instead of looking up a target you compare the
  midpoint with the right end to walk toward the smallest value.
- LeetCode 81, Search in Rotated Sorted Array II: the same search with
  duplicates allowed, which can make both halves look equal at the
  midpoint, so equal endpoints must be shrunk before the sorted half
  test is trusted.
