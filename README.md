# Quantum One-Liner Sprint

make.fun bounty entry: a program that writes exactly one funny line —
something a quantum computer would say — to `/output/entry.txt`.

## Run

```sh
python3 main.py        # writes /output/entry.txt (also works with `python3 -O main.py`)
cat /output/entry.txt
```

The program validates the line before writing (single line, 1–280 chars)
and writes via a temp file + rename, so `entry.txt` is never half-written.

## The line

> I solved your problem in three seconds, but when you asked how, measuring the answer erased it — so all I have left is confidence.

130 characters, one line, UTF-8. The joke is the measurement problem
turned into a workplace excuse: a quantum computer holds its answer in a
superposition, and asking *how* it got there means measuring the state —
which collapses it and destroys the answer. The only thing that survives
the audit is the confidence, which is also exactly how a certain kind of
coworker operates.

## License

MIT — see `LICENSE`.
