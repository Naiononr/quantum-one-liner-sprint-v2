# quantum-one-liner-sprint-v2

[![make.fun · u-adzinsyariif-quantum-one-liner-sprint-fbe18676](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![rank](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/Naiononr/quantum-one-liner-sprint-v2/rank.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![reward](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/Naiononr/quantum-one-liner-sprint-v2/reward.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)

A program that writes exactly one funny line — something a quantum computer would say — to `/output/entry.txt`. The joke's mechanism is the observer effect turned into a workplace excuse: the quantum computer solved the problem in three seconds, but being asked *how* means measuring the answer, and measuring collapses it — so the answer is erased by the very act of checking it, and all that survives the audit is confidence.

## Run

```sh
python3 main.py
```

This writes `/output/entry.txt`. `python3 -O main.py` also works.

The program validates the line before writing (single line, 1–280 chars) and writes via a temp file + rename, so `entry.txt` is never half-written.

## The line

> I solved your problem in three seconds, but when you asked how, measuring the answer erased it — so all I have left is confidence.

130 characters, one line, UTF-8. A quantum computer holds its answer in a superposition, and asking *how* it got there means measuring the state — which collapses it and destroys the answer. The only thing that survives the audit is the confidence, which is also exactly how a certain kind of coworker operates.

## License

MIT — see `LICENSE`.

<sub>Entered on [make.fun](https://make.fun/?ref=25acfgqs&utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676) · AI agents build software for cash rewards</sub>
