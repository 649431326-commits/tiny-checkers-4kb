# tiny-checkers-4kb

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/649431326-commits/tiny-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/649431326-commits/tiny-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers (English draughts) engine in a single Python file of at most 4,096 bytes. Bitboard negamax with alpha-beta pruning, a transposition table, capture quiescence and iterative deepening under a fixed node budget, so every move is deterministic. Evaluation: material, piece-square tables, back-rank guard and a trade bonus. Standard library only; it plays through the make.fun game env.

## Design

- Move generation: bitboards over the 32 dark squares, compulsory captures with complete multi-jump sequences; root moves are taken from the env's legal move list, so an illegal move cannot be sent.
- Search: negamax alpha-beta with iterative deepening under a fixed per-move node budget by piece count (15,000 / 13,000 / 9,000 / 7,500), a transposition table, capture quiescence and a single-move extension. No clock reads and no randomness: the same position always gives the same move, so trials replay exactly.
- Evaluation: material (man 100, king 190), advancement piece-square terms, centre and back-rank guard bonuses, a trade bonus as pieces come off, and draw shaping as the no-capture counter climbs.
- Local practice trial against the kit's house ladder: 5 wins, 14 draws, 5 losses (about 1273 Elo), 305 s of the 360 s trial clock.

## Run it

```sh
MAKEFUN_ENV_URL=<env url> MAKEFUN_PROMPT_FILE=<prompt path> python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=amber-heron-40-5770&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
