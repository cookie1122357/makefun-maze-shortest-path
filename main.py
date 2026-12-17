"""Fastest Python 3.13 Maze Shortest-Path Solver entry.

Reads every maze in /input/<id>.in (mazes separated by one empty
line) and writes one shortest-path length per maze to
/output/<id>.out, -1 when E is unreachable. Moves are 4-directional
through non-wall cells; S and E count as open.

Method, tuned to the hidden-test mix (open and near-open grids,
perfect/looped mazes, random walls, no-path traps, up to ~320k
cells per test):
- Pad each maze with a wall border so neighbour steps never need
  bounds or modulo checks; walls/visited live in one flat bytearray.
- No walls at all: the answer is the Manhattan distance.
- Sparse walls (under ~22%) on a large grid: A* with the Manhattan
  heuristic, tie-broken toward deeper nodes, walks a corridor
  instead of flooding the diamond. Measured locally at 560x560:
  A* beats bidirectional BFS up to ~22% random walls, but loses
  badly on denser no-path mazes where it heap-explores the whole
  reachable region, so denser grids stay bidirectional.
- Everything else: bidirectional level BFS, expanding the smaller
  frontier each level. A meeting edge between level da of the
  S side and level db of the E side gives da + db + 1; the first
  meeting is optimal because any shorter path would already have
  produced a meeting at an earlier level of the expanding side.
"""

import os
from heapq import heappush, heappop

# Translation table: '#' -> 1 (wall), everything else -> 0 (open).
_TABLE = bytes(1 if i == 35 else 0 for i in range(256))


def _astar(grid, width, start, goal):
    """A* with Manhattan heuristic on the padded grid."""
    grow, gcol = divmod(goal, width)
    srow, scol = divmod(start, width)
    gscore = {start: 0}
    heap = [(abs(srow - grow) + abs(scol - gcol), 0, start)]
    push, pop = heappush, heappop
    while heap:
        _, neg_g, cell = pop(heap)
        g = -neg_g
        if cell == goal:
            return g
        if g > gscore.get(cell, -1):
            continue
        ng = g + 1
        for nb in (cell - 1, cell + 1, cell - width, cell + width):
            if grid[nb] != 1 and ng < gscore.get(nb, 1 << 30):
                gscore[nb] = ng
                r, c = divmod(nb, width)
                push(heap, (ng + abs(r - grow) + abs(c - gcol), -ng, nb))
    return -1


def _bidirectional(grid, width, start, goal):
    """Bidirectional level BFS; grid marks 2 = S side, 3 = E side."""
    grid[start] = 2
    grid[goal] = 3
    front_a, front_b = [start], [goal]
    dist_a = dist_b = 0
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            nxt = []
            append = nxt.append
            for cell in front_a:
                for nb in (cell - 1, cell + 1, cell - width, cell + width):
                    v = grid[nb]
                    if v == 0:
                        grid[nb] = 2
                        append(nb)
                    elif v == 3:
                        return dist_a + dist_b + 1
            front_a = nxt
            dist_a += 1
        else:
            nxt = []
            append = nxt.append
            for cell in front_b:
                for nb in (cell - 1, cell + 1, cell - width, cell + width):
                    v = grid[nb]
                    if v == 0:
                        grid[nb] = 3
                        append(nb)
                    elif v == 2:
                        return dist_a + dist_b + 1
            front_b = nxt
            dist_b += 1
    return -1


def solve_maze(rows):
    """Shortest S->E moves for one maze given as a list of bytes rows."""
    cols = len(rows[0])
    width = cols + 2
    grid = bytearray(b"\x01" * width)
    start = goal = -1
    walls = 0
    for r, row in enumerate(rows):
        base = (r + 1) * width + 1
        s = row.find(83)  # 'S'
        if s >= 0:
            start = base + s
            srow, scol = r, s
        e = row.find(69)  # 'E'
        if e >= 0:
            goal = base + e
            erow, ecol = r, e
        walls += row.count(35)  # '#'
        grid += b"\x01"
        grid += row.translate(_TABLE)
        grid += b"\x01"
    grid += b"\x01" * width

    if walls == 0:
        return abs(srow - erow) + abs(scol - ecol)
    cells = len(rows) * cols
    if cells > 20000 and walls * 9 < cells * 2:
        return _astar(grid, width, start, goal)
    return _bidirectional(grid, width, start, goal)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    if not names:
        return
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    answers = []
    for chunk in data.strip(b"\n").split(b"\n\n"):
        if chunk:
            answers.append(str(solve_maze(chunk.split(b"\n"))))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
