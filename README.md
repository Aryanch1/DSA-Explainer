# DSA Explainer

A Claude skill that explains any data structures and algorithms problem
in one fixed, learner friendly format: plain words, a step by step
workflow, a Mermaid flowchart, a hand traced worked sample, Java and
Python code, derived complexity, edge cases, and the reusable pattern
behind the problem.

Built for learners who can read a problem statement and still not see
how the sample answer is reached. The format never changes, so the
learner always knows where the idea, the trace, and the code live.

## Who it helps

- Students preparing for coding interviews who need a problem explained
  slowly, with the sample worked by hand, not just final code
- Learners building a personal problem vault who want every entry in
  the same structure
- Anyone returning to a problem weeks later who needs the idea in one
  line and the full trace on the same page

## The format

Every explanation has nine sections, in this order:

1. Problem in plain words
2. The idea in one line
3. Workflow step by step
4. Flowchart in Mermaid
5. Worked sample traced by hand
6. Code in Java AND Python with comments
7. Complexity, derived not guessed
8. Edge cases (at least three)
9. Pattern name + 2 related problems

Three rules keep explanations honest: never invent a problem statement,
trace the sample honestly with no skipped steps, and derive the
complexity from a counting argument instead of guessing it.

## Install and use

Copy the skill into your Claude skills folder:

```bash
mkdir -p ~/workspace/custom-skills/dsa-explainer
cp SKILL.md ~/workspace/custom-skills/dsa-explainer/SKILL.md
```

Then ask in any of these ways:

- "explain this DSA problem" and paste the statement
- "explain LeetCode 1"
- "how does binary search on a rotated array work step by step"

## Real example output (excerpt)

From `examples/two-sum.md`, section 5, for `nums = [2, 7, 11, 15]`,
`target = 9`:

| Step | i | value | need | Map before lookup | Result |
|---|---|---|---|---|---|
| 1 | 0 | 2 | 7 | {} | 7 not in map, store 2 at 0 |
| 2 | 1 | 7 | 2 | {2: 0} | 2 is in map at index 0, answer found |

Answer from the trace: `[0, 1]`, which equals the expected output.

Full worked examples in this repo:

- `examples/two-sum.md` — LeetCode 1, Hash Map Lookup
- `examples/search-in-rotated-sorted-array.md` — LeetCode 33,
  Binary Search on a Rotated Array

## Verify a trace

`scripts/trace_check.py` runs a reference solution and prints the step
by step state, so a hand trace can be checked before it is trusted:

```bash
python scripts/trace_check.py --problem two-sum --input "2,7,11,15" --target 9
python scripts/trace_check.py --problem rotated-search --input "4,5,6,7,0,1,2" --target 0
python scripts/trace_check.py --problem trap --input "0,1,0,2,1,0,1,3,2,1,2,1"
# expected output for the three commands: [0, 1], 4, and 6
```

Add `--expect "6"` (or the relevant answer) to get a MATCH or MISMATCH
verdict and a non zero exit code on a mismatch.

## Tests

```bash
python -m pytest tests/ -q
```

The suite covers the reference solvers for Two Sum, Search in Rotated
Sorted Array, and Trapping Rain Water, plus the input parser and the
verify helper.

## Repo structure

```text
dsa-explainer/
  SKILL.md                                  the skill itself
  README.md                                 this file
  LICENSE                                   MIT license
  examples/
    two-sum.md                              complete worked explanation
    search-in-rotated-sorted-array.md     complete worked explanation
  scripts/
    trace_check.py                          reference solvers + trace printer
  tests/
    test_trace_check.py                     tests for the helper
```

## Tech

Markdown skill format (SKILL.md with YAML frontmatter), Python 3 for
the trace checker, pytest for tests, Mermaid for flowcharts. No API
keys, no network calls, no dependencies beyond pytest for testing.

## License

MIT License. Copyright (c) 2026 Aryanmouli Cherupalli. See `LICENSE`.
