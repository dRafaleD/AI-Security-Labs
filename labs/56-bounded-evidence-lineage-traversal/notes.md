# Day 56 — Bounded Evidence Lineage Traversal

## Concept

Use an explicit DFS stack rather than recursive calls to trace citation roots. Separate active ancestors from completed nodes so a shared ancestor is not mistaken for a cycle. A visit budget limits unique nodes; for production also cap input edges, bytes and wall time. Root identity alone does not establish factual truth.

## Worked example

c cites a and b; b cites a. Budget 3 returns one root a, budget 2 abstains. No partial roots are returned after a budget failure.

## Local practice

Read the [implementation](lab.py), predict its output and run the tests.

```sh
python -m unittest -v test_lab.py
```

Inspect the [tests](test_lab.py); change one boundary value and record the expected result.

## Mini challenge

Add a separate edge-count limit and test a node containing many repeated references. Preserve the distinction between a cycle and exhaustion.

## Review

- What assumptions support the result?
- When should the system abstain?
- Which additional checks would production require?

Use synthetic local data only.

[Türkçe](notes.tr.md)
