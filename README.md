[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/risman8/checkers-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/risman8/checkers-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# Checkers Engine (4 KB)

Entry for make.fun's "The strongest checkers engine in 4 KB of Python" — $250, deadline 8 December 2026.

`main.py` (3,952 bytes) is the whole engine: 8x8 English draughts as OpenSpiel plays it, talking to the env at `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`). No model calls, no clock, no randomness.

## How it searches

- Negamax alpha-beta with iterative deepening to a **fixed node budget of 36,000 nodes per move** (never a wall clock), so replays play the same moves.
- Transposition table with exact/lower/upper bounds, killer-move ordering, captures ordered first, quiescence on captures only.
- Evaluation: material (man 100, king 300) plus piece-square tables for advancement and king centralisation, plus a +4 tempo bonus for the side to move.
- Move generation: mandatory captures, multi-jumps with the same piece, crowning ends the move, kings move one square in all four diagonals, 40-ply no-capture draw respected in search.

## Practice results (kit trial-0, local harness, 2 trials per version)

| version | Elo trial 1 | Elo trial 2 | think time / trial |
|---|---|---|---|
| starter (greedy) | 168 | 251 | ~0.5 s |
| v1, 6k nodes | 841 | 844 | ~50 s |
| v2, 36k nodes | 946 | 974 | ~215 s |
| v3, 42k + killers/TT | 1100 | 1140 | ~324 s |
| v5, 36k + killers/TT | 1123 | 1047 | ~251/300 s |
| v6, 40k + back-rank guard | 1050 | 975 | ~291/256 s |
| v7, 40k only | 996 | 963 | ~278/324 s |
| v8 (this entry), 36k + tempo bonus | 1066 | 1053 | ~260/264 s |

The shipped version is v8: it beats the house depth-4 level (rated 911) and draws regularly with depth-6 (1087) and depth-8 (1235). Whether it beats the checkers-lite baseline (a depth-7 fixed engine) is not certain — the baseline is graded as an entry of its own, so there is no fixed Elo bar to compare against; this engine sits around its level. The 40k variants (v6, v7) were tried and reverted: both averaged lower than v5/v8 and v7 ran too close to the 360 s trial limit (324 s in one trial), so the budget stayed at 36k. The back-rank guard tried in v6 was also reverted. Practice Elo is noisy (±~150 per run — the house seed is redrawn every trial), so v8's 1066/1053 is statistically tied with v5's 1123/1047, but more consistent across trials.

## Run it

```
MAKEFUN_ENV_URL=http://127.0.0.1:PORT python3 main.py
```

## License

MIT, 2026, Risman Nur Hakim — see `LICENSE`.
