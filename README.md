# tiny-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/joeangks/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/joeangks/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in one 4 KB Python file: alpha-beta search with iterative deepening to a fixed node budget, transposition table, killer moves, capture quiescence, and a material plus piece-square evaluation. It plays the house ladder through the make.fun env.

## Design

- **Search:** negamax alpha-beta, iterative deepening to a fixed 20,000-node budget per move (never a clock, so replays match), with a transposition table, killer-move and TT-move ordering, and capture quiescence.
- **Evaluation:** man 100, king 175, plus piece-square terms for advancement, centre and back-rank guard, with a term that grows the leader's edge as pieces come off.
- **Endings:** the search tracks plies since the last capture, so a position 40 plies from a draw is scored as a draw — the engine pushes for a capture when ahead and for the draw when behind.
- **Determinism:** no wall clock, no unseeded randomness; the same position always gets the same move.

## Run it

```sh
MAKEFUN_ENV_URL=<env-url> python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
