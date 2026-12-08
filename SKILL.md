---
name: dsa-explainer
description: Explain any data structures and algorithms problem in a fixed, beginner friendly format with plain words, a step by step workflow, a Mermaid flowchart, a hand traced worked sample, Java and Python code, complexity, edge cases, and the pattern name. Use when the user says "explain this DSA problem", "explain LeetCode <n>", "explain this problem", "how does <algorithm> work step by step", "walk me through this problem", "DSA Vault format", or pastes a problem statement and asks for an explanation.
---

# DSA Explainer

Explain any DSA problem in the DSA Vault format. The format is frozen:
every explanation uses the same nine sections, in the same order, every
time. Consistency is the point. A learner should be able to open any
explanation in the vault and know exactly where to find the idea, the
trace, and the code.

## When to use this skill

Use it when the user:

- says "explain this DSA problem", "explain LeetCode 1", "explain 2097",
  or names any LeetCode, GeeksforGeeks, Codeforces, or interview problem
  and asks for an explanation
- says "how does binary search work step by step", "how does Dijkstra
  work step by step", or asks how any named algorithm works step by step
- pastes a problem statement, constraints, or a sample and asks what it
  means, how to solve it, or how the sample answer is reached
- asks for a "DSA Vault format" explanation, a flowchart for a problem,
  or a hand trace of a sample

Do not use it for general coding help, debugging an unrelated program,
or system design questions. Those need a different format.

## Inputs you need before you start

1. The exact problem statement, or a problem number and platform the
   user named. If neither is available, ask for the statement. Do not
   guess it.
2. At least one official sample input and output. If the user did not
   give one, use the sample from the statement they provided. If there
   is no sample at all, say so and construct a tiny example, labelled
   clearly as constructed, never presented as the official sample.
3. Constraints, if available. Complexity must be checked against them.

## The frozen format

Produce all nine sections, in this order, with these headings.

### 1. Problem in plain words

Restate the problem in two to four short sentences of everyday language.
No jargon that the statement itself has not introduced. Name the input,
name the output, and name what makes it non trivial. If a term is needed,
define it in the same sentence.

### 2. The idea in one line

One sentence. The core trick, nothing else.

Example shape: "Store each value you have seen with its index, so the
partner for the current value is one lookup away."

### 3. Workflow step by step

Numbered steps that a person could follow with pencil and paper.
Each step is one action. Name the data structure at the step where it
is created. Name the loop condition and the stop condition in words.

### 4. Flowchart in Mermaid

A single Mermaid `flowchart TD` block that matches section 3 exactly.
Same decisions, same order, same stop condition. Keep it under about
15 nodes. Use plain labels without special characters that break
Mermaid parsing.

### 5. Worked sample traced by hand

Pick one official sample. Trace it in a table or a step list that shows
the state after every step: index or pointer values, the structure
contents, and the running answer. End by showing that the traced answer
equals the official sample output. Never skip steps to reach the answer
faster. If the trace and the expected output disagree, stop, find the
mistake, and redo the trace. Do not edit the expected output to match
a wrong trace.

### 6. Code in Java AND Python with comments

Both languages, always. Same algorithm, same variable meaning.

- Java: a `class Solution` with the method signature from the problem
  when one is known, otherwise a clearly named static method.
- Python: a `class Solution` with a typed method, or a clearly named
  function when no class form is known.
- Comments explain why a line exists, not what the syntax does.
- No library shortcut that hides the algorithm being taught, unless
  the problem is explicitly about that library call.

### 7. Complexity

State time and space, then derive them in one or two sentences each:
how many times the main loop runs, what work happens per iteration,
and what extra structure grows with the input. A complexity claim
without its derivation is not allowed.

### 8. Edge cases

List at least three: the smallest input, an input where the answer is
absent or empty, and one case specific to this problem (duplicates,
already sorted, all equal, overflow, negative values, single element,
as relevant). For each, say what the code does and why that is correct.

### 9. Pattern name + 2 related problems

Name the reusable pattern (for example Hash Map Lookup, Binary Search
on a Rotated Array, Two Pointers, Sliding Window, Monotonic Stack,
BFS on a Grid, Dynamic Programming on Intervals). Then name exactly
two related problems that use the same pattern, with platform and
number when known, and one line each on what changes compared to
this problem.

## Rules

- **Never invent a problem statement.** If you do not have the exact
  statement, say what is missing and ask for it, or work only from the
  statement the user pasted. Never present a reconstructed statement
  as the official one.
- **Trace the sample honestly.** Every intermediate state in section 5
  must follow from the previous state by one step of section 3. No
  jumps, no "and then it works out".
- **Complexity must be derived, not guessed.** Section 7 must show the
  counting argument. If the derivation does not support the claim,
  fix the claim.
- **Code must match the workflow.** If the code uses a different idea
  than sections 2 and 3, rewrite one of them so they agree.
- **Plain words first.** Define a term before relying on it. Prefer a
  short sentence over a long one.
- **No invented results.** Do not claim a sample passes, a test passes,
  or code was run unless it actually was. Use `scripts/trace_check.py`
  in this repo to verify a trace for the problems it supports.
- **Keep the nine headings.** Do not merge, rename, reorder, or drop a
  section, even for an easy problem. An easy problem gets shorter
  sections, not fewer sections.

## Verification step

Before delivering an explanation for Two Sum, Search in Rotated Sorted
Array, or Trapping Rain Water, run the helper:

```bash
python scripts/trace_check.py --problem two-sum --input "2,7,11,15" --target 9
python scripts/trace_check.py --problem rotated-search --input "4,5,6,7,0,1,2" --target 0
python scripts/trace_check.py --problem trap --input "0,1,0,2,1,0,1,3,2,1,2,1"
```

The helper runs a reference solution and prints the step by step trace.
Compare its final answer and its intermediate states with section 5.
If they differ, the helper trace is the one to recheck by hand first.

## Output checklist

Before sending, confirm:

- [ ] All nine sections present, in order, with the exact headings
- [ ] Section 5 ends at the official sample output
- [ ] Java and Python code both present and equivalent
- [ ] Complexity derived, not just stated
- [ ] At least three edge cases
- [ ] Pattern named, exactly two related problems
- [ ] No statement, sample, or result presented as official when it
      was constructed or assumed
