"""Compute the two distances independently, by exhaustive bidirectional search."""

import numpy as np
from scene import CORNERS, SCRAMBLE_A, SCRAMBLE_B, layout


# Use the destination of each of the 24 permanent stickers as the state.
def permutation(turns):
    locations = []
    for v, q in zip(CORNERS, layout(turns)):
        slot = (q.apply(v) > 0) @ np.array([4, 2, 1])
        axes = np.abs(q.as_matrix()).argmax(axis=0)
        locations.extend(3 * slot + axes)
    return bytes(locations)


def ball(start, moves, radius):
    seen = {start: 0}
    frontier = [start]
    for d in range(1, radius + 1):
        children = []
        for p in frontier:
            for table in moves:
                child = p.translate(table)
                if child not in seen:
                    seen[child] = d
                    children.append(child)
        frontier = children
    return seen


def distance(half_turns, radius):
    moves = []
    for i in (1, 2, 3):
        for turn in ([i], [-i], [i, i]) if half_turns else ([i], [-i]):
            moves.append(bytes.maketrans(bytes(range(24)), permutation(turn)))
    a = ball(permutation(SCRAMBLE_A), moves, radius)
    b = ball(permutation(SCRAMBLE_B), moves, radius)
    return min(a[p] + b[p] for p in a.keys() & b.keys())


if __name__ == "__main__":
    print("Quarter turns", distance(False, 7))
    print("Face turns", distance(True, 6))
