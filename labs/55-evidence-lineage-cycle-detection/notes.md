# Day 55 — Evidence Lineage Cycle Detection

## Concept

Resolve provenance roots in a small synthetic graph. Shared ancestors do not count as independent sources; missing nodes and cycles require abstention. The recursive implementation is limited to small graphs.

## Worked example

a is a source, b cites a, c cites a and b. c has one root. If a cites c, the graph is cyclic and the result is None.

## Local practice

1. Read [the implementation](lab.py); predict the example's outcome.
2. In this directory run:

```sh
python -m unittest -v test_lab.py
```

3. Review [the regression tests](test_lab.py) and identify each boundary condition.
4. Change one synthetic input and record expected versus observed results.

## Mini challenge

Implement bounded iterative traversal and compare it against the reference.

## Review

- Which assumptions are needed for the result?
- Which boundary case changes the decision?
- What does this model not establish about a real system?

Use synthetic local data only; no external service is required.

[🇹🇷 Türkçe](notes.tr.md)
