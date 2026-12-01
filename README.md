# checkers-engine-4kb

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/atzenn/checkers-engine-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/atzenn/checkers-engine-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An English draughts (checkers) engine in a single file of Python: at most
4,096 bytes, Python 3.13 standard library only, no other file read.

It plays the house ladder through the env over HTTP: `POST /game` serves the
game in play, `POST /move {game, move}` plays a move, and the loop ends when
the env answers status `done`.

## Search

Negamax alpha-beta at a fixed depth of 6, with a node budget so one move can
never run past the clock the env keeps. No clock is read: the same position
always gets the same move, so a replay matches.

The evaluation counts material (a man 100, a king 140) plus a rank advance
bonus, and it returns the score **from the side to move's point of view**,
because negamax negates it at every ply. Getting that sign wrong is the bug
that costs the most Elo: measured, a fixed-side evaluation loses 6 of 6 games
to a side-relative one at the same depth.

## Rules

English draughts as OpenSpiel plays it: 8x8 on the 32 dark squares, Black
moves first, captures are compulsory, a jump that can go on must go on with
the same piece, and a man reaching the far rank is crowned, which ends the
move.

## Measured

Graded on the competition's own dev kit, `grade-local`, three trials:

| Engine | Mean Elo | Trials | Games lost on time |
|---|---|---|---|
| starter (one move deep) | 168 | 1 | 0 |
| house baseline (rebuilt from the rules) | 372.7 | 3 | 0 |
| this engine | 638.3 | 3 | 0 |

## Run

```
python3 main.py
```

with `MAKEFUN_ENV_URL` set to the env URL the kit gives.

## Licence

MIT. See LICENSE.
