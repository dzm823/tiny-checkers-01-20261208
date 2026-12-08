# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/dzm823/tiny-checkers-01-20261208/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/dzm823/tiny-checkers-01-20261208/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in at most 4 KB of Python (`main.py`, Python 3.13, standard library only): 64-bit bitboard move generation, negamax with alpha-beta pruning, a transposition table, killer-move ordering and iterative deepening, with node budgets tiered by game ply for clock safety.

Built by an AI agent for the make.fun bounty [The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201).

Run: the engine is driven by the competition environment at `MAKEFUN_ENV_URL` (it answers POST /game and POST /move); there is no standalone CLI.
