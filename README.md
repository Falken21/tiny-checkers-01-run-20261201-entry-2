# Tiny Checkers

A checkers engine in 4,083 bytes of Python (limit 4,096), written for the
make.fun tiny-checkers-01 competition. Negamax search with alpha-beta + PVS,
a transposition table, killer/history ordering and capture quiescence under a
fixed 12,500-node budget per move: deterministic, no clock reads. It speaks
the competition env protocol and plays complete forced-capture sequences.

MIT licensed.
