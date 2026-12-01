# Tiny checkers engine

A 4 KB checkers engine for make.fun's tiny-checkers bounty: bitboard
alpha-beta with quiescence through forced captures, a transposition table
(cleared past 200,000 entries so a full trial stays well inside 512 MB),
killer-move ordering, and a material + piece-square evaluation (man 100,
king 130). Search is iterative deepening to a fixed node budget that grows
as pieces leave the board (6,000 at the start, up to 14,000 in the
endgame) — never clock-based, so replays play the same moves.

Run: `python3 -P -s main.py` with `MAKEFUN_ENV_URL` pointing at the env.
It plays every game of the trial through `POST /game` and `POST /move`.

MIT licensed, see LICENSE.
