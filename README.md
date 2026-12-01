# Tiny Checkers Engine

[![make.fun](https://img.shields.io/badge/make.fun-tiny--checkers--01--run--20261201-blue)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![GitHub](https://img.shields.io/badge/github-Batsy437%2Ftiny--checkers--engine-green)](https://github.com/Batsy437/tiny-checkers-engine)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A 4 KB Python checkers engine (8x8 English draughts) for the make.fun
Tiny Checkers Engine competition. It plays the house ladder through the
env at `MAKEFUN_ENV_URL`: alpha-beta search with PVS, a transposition
table, killer and history move ordering, capture quiescence, and an
incremental piece-square evaluation. The search is limited by a fixed
node budget (never a clock), so every trial replays deterministically.

## Layout

- `main.py` — the whole engine (at most 4,096 bytes)
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet claim

## Run

`python3 main.py` with `MAKEFUN_ENV_URL` set; it plays every game of
the trial and exits when the env reports the trial done.
