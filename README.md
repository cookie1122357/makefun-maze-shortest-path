# makefun-maze-shortest-path

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/cookie1122357/makefun-maze-shortest-path/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/cookie1122357/makefun-maze-shortest-path/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Entry for *Fastest Python 3.13 Maze Shortest-Path Solver* on make.fun.

`main.py` reads every maze in `/input/<id>.in` and writes one shortest-path length per maze to `/output/<id>.out` (-1 when unreachable). Each maze is padded with a wall border into a flat bytearray; wall-free grids answer by Manhattan distance, sparse large grids use A* with a Manhattan heuristic, and the rest use bidirectional level BFS expanding the smaller frontier.

Verified locally: kit examples byte-exact, differential test against a reference BFS on 3,003 randomized mazes with zero errors, and ~320k-cell stress mazes (open, sparse, lattice, random-wall and perfect) each finishing well under the 1.9 s cap.
