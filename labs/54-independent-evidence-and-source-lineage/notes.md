# Day 54 — Independent Evidence and Source Lineage

## Core concept

Two citations may be copies of one upstream document. Group authorized, normalized evidence by trusted lineage identifiers, not citation count. Conflicting values require abstention, even if one value has more sources. Missing lineage is insufficient corroboration.

## Worked example

Three sources cite the value 7, but all share root A: only one independent root exists. A second permitted root B reporting 7 provides corroboration; B reporting 8 creates conflict.

## Practice

From this directory, run:

```sh
python lineage.py
python -m unittest -v test_lab.py
```

Read [the implementation](lineage.py) and [the tests](test_lab.py). Predict outcomes before execution. Record which assumptions make the result valid and distinguish rejected inputs from missing evidence.

## Mini challenge

Add an unauthorized source with a different value and explain why it cannot change a permitted conclusion.

## Limitations

All data are local synthetic examples. The implementation is a deliberately narrow teaching model, not a production control or an empirical claim about real systems.
