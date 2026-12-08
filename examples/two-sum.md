# Two Sum — LeetCode 1

## 1. Problem in plain words

You are given a list of numbers and one target number. Find the positions
of the two numbers in the list that add up exactly to the target. Each
input is guaranteed to have exactly one pair that works, and the same
element cannot be used twice. Return the two positions, called indices.

## 2. The idea in one line

Store each value you have seen with its index, so the partner for the
current value is one lookup away.

## 3. Workflow step by step

1. Create an empty map from value to index.
2. Walk the list from left to right, keeping the current index `i` and
   the current value `value`.
3. Compute the partner you need: `need = target - value`.
4. Look up `need` in the map. If it is there, its stored index and `i`
   are the answer. Stop.
5. If it is not there, store `value` with index `i` in the map.
6. Move to the next element and repeat from step 3.
7. If the walk ends, there is no pair. Under the problem guarantee this
   does not happen for valid inputs.

## 4. Flowchart in Mermaid

```mermaid
flowchart TD
    A[Start with empty map] --> B[Take next value at index i]
    B --> C[Compute need equals target minus value]
    C --> D{Is need in the map}
    D -->|Yes| E[Return stored index and i]
    D -->|No| F[Store value with index i]
    F --> G{More elements}
    G -->|Yes| B
    G -->|No| H[Return empty result]
    E --> I[End]
    H --> I
```

## 5. Worked sample traced by hand

Sample: `nums = [2, 7, 11, 15]`, `target = 9`. Expected output: `[0, 1]`.

| Step | i | value | need | Map before lookup | Result |
|---|---|---|---|---|---|
| 1 | 0 | 2 | 7 | {} | 7 not in map, store 2 at 0 |
| 2 | 1 | 7 | 2 | {2: 0} | 2 is in map at index 0, answer found |

Map after step 1: `{2: 0}`.
Answer from the trace: `[0, 1]`. This equals the expected output `[0, 1]`.

## 6. Code in Java AND Python with comments

Java:

```java
import java.util.HashMap;
import java.util.Map;

class Solution {
    public int[] twoSum(int[] nums, int target) {
        // Value seen so far -> its index.
        Map<Integer, Integer> seen = new HashMap<>();
        for (int i = 0; i < nums.length; i++) {
            int need = target - nums[i];
            // The partner was stored when we passed it.
            if (seen.containsKey(need)) {
                return new int[] { seen.get(need), i };
            }
            seen.put(nums[i], i);
        }
        return new int[0];
    }
}
```

Python:

```python
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen: dict[int, int] = {}  # value seen so far -> its index
        for i, value in enumerate(nums):
            need = target - value
            # The partner was stored when we passed it.
            if need in seen:
                return [seen[need], i]
            seen[value] = i
        return []
```

## 7. Complexity

Time: O(n). The loop visits each of the n elements once, and each map
lookup and insert costs constant time on average, so total work grows
in direct proportion to n.

Space: O(n). The map stores at most one entry per element visited
before the answer is found, which is at most n entries.

## 8. Edge cases

- Smallest useful input, two elements, for example `[3, 3]` with target
  6: the first 3 is stored, the second 3 finds it, answer `[0, 1]`.
  Correct, and it shows the same value can be used from two positions.
- No pair present, for example `[1, 2, 3]` with target 99: the walk ends
  and the code returns an empty result instead of a wrong pair. The
  problem guarantees this does not occur, but the code stays safe.
- Negative values, for example `[-1, 5]` with target 4: need for 5 is
  -1, which is in the map, answer `[0, 1]`. Subtraction handles the sign
  with no special case.
- Duplicate partner later in the list, for example `[3, 2, 4]` with
  target 6: 3 is stored, 2 finds no 4, then 4 finds 2, answer `[1, 2]`.

## 9. Pattern name + 2 related problems

Pattern: **Hash Map Lookup** — trade one pass and a map for the second
scan a brute force pair check would need.

Related problems:

- LeetCode 217, Contains Duplicate: same one pass map or set idea, but
  the question is whether a value repeats, not which pair sums to a
  target.
- LeetCode 560, Subarray Sum Equals K: the map stores prefix sums and
  their counts instead of single values and indices, and the lookup
  counts how many earlier prefixes make the target.
