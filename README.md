[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Falken21/tiny-checkers-01-run-20261201-entry-2/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Falken21/tiny-checkers-01-run-20261201-entry-2/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers

A checkers engine in 4,083 bytes of Python (limit 4,096), written for the
make.fun tiny-checkers-01 competition. Negamax search with alpha-beta + PVS,
a transposition table, killer/history ordering and capture quiescence under a
fixed 12,500-node budget per move: deterministic, no clock reads. It speaks
the competition env protocol and plays complete forced-capture sequences.

MIT licensed.
