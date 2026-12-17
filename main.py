"""Fastest Python 3.13 Maze Shortest-Path Solver entry (v1).

Reads every maze in /input/<id>.in (mazes separated by one empty
line) and writes one shortest-path length per maze to
/output/<id>.out, -1 when E is unreachable. Moves are 4-directional
through non-wall cells; S and E count as open.

v1: pad each maze with a wall border so neighbour steps never need
bounds or modulo checks, then plain level BFS over a flat bytearray
with an int list as the queue.
"""

import os
import sys

# Translation table: '#' -> 1 (wall), everything else -> 0 (open).
_TABLE = bytes(1 if i == 35 else 0 for i in range(256))


def solve_maze(rows):
    """Shortest S->E moves for one maze given as a list of bytes rows."""
    cols = len(rows[0])
    width = cols + 2
    grid = bytearray(b"\x01" * width)
    start = goal = -1
    for r, row in enumerate(rows):
        base = (r + 1) * width + 1
        s = row.find(83)  # 'S'
        if s >= 0:
            start = base + s
        e = row.find(69)  # 'E'
        if e >= 0:
            goal = base + e
        grid += b"\x01"
        grid += row.translate(_TABLE)
        grid += b"\x01"
    grid += b"\x01" * width

    grid[start] = 1
    frontier = [start]
    dist = 0
    while frontier:
        dist += 1
        nxt = []
        append = nxt.append
        for cell in frontier:
            for nb in (cell - 1, cell + 1, cell - width, cell + width):
                if not grid[nb]:
                    if nb == goal:
                        return dist
                    grid[nb] = 1
                    append(nb)
        frontier = nxt
    return -1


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
