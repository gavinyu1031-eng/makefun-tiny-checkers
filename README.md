# makefun-tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/gavinyu1031-eng/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/gavinyu1031-eng/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A bitboard English-draughts engine in 4,088 bytes of Python. Negamax alpha-beta with a persistent transposition table, iterative deepening under a fixed 7,500-node budget (never a clock, so trials replay move-for-move), capture-only quiescence, and an evaluation blending material (man 100, king 225), a piece-square table and king centrality, with the 40-ply no-capture draw modelled inside the search. Local grade: Elo ~1,050 against the house ladder (house baseline 226).

## Run it

```sh
MAKEFUN_ENV_URL=<env-server-url> python3 main.py
```

The engine reads its brief from `MAKEFUN_PROMPT_FILE` (or `/input/prompt.txt`) and plays every game through the env server in `MAKEFUN_ENV_URL`.

---
<sub>Entered on [make.fun](https://make.fun/?ref=wd4r8r3h&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
