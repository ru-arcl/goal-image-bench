"""Stock dual YAM joint paths, in radians, with the idle arm at home."""

from math import radians

HOME = [0, 1, 1, -0.6, 0, 0, 1]

# Reach the centre of each exposed face along its outward normal.
# The longer front approach clears the near corner during the swing from home.
RIGHT = [
    [0.3354688, 1.9982055, 1.7060694, -1.5372205, -0.9307919, 0.4668905],
    [0.3913300, 1.9683456, 1.6109935, -1.3978278, -0.9430743, 0.5589258],
    [0.4823140, 1.9363521, 1.4779911, -1.1707278, -0.9541166, 0.7139884],
]
LEFT = [
    [-0.3354921, 1.9982037, 1.7060673, -1.5372142, 0.9307899, 1.1038984],
    [-0.3913534, 1.9683439, 1.6109914, -1.3978214, 0.9430718, 1.0118632],
    [-0.4823373, 1.9363506, 1.4779891, -1.1707219, 0.9541134, 0.8568012],
]
FRONT = [
    [1.7032763, 1.7588223, 1.5674552, -1.5641241, 0.9430241, 1.0122594],
    [1.5033819, 1.6794481, 1.3074074, -1.1037911, 0.9521064, 0.6690026],
    [1.4371572, 1.6715739, 1.2368494, -0.9498390, 0.9428132, 0.5566362],
    [1.3338107, 1.6821175, 1.1439704, -0.7120969, 0.9168249, 0.3892075],
]


def turn(path, degrees):
    # Exchange the gripping edges for an inverse turn so the wrist has clearance.
    start = radians(90) if degrees < 0 else 0

    def target(q, width=1, roll=0):
        active = q[:5] + [q[5] - radians(roll) - start, width]
        return active + HOME if path is LEFT else HOME + active

    # Dwell before closing, then keep the pads compressed while the wrist settles.
    approach = path if path is FRONT else [path[0], *path]
    pinch = path[-1]
    points = [target(q) for q in approach] + [target(pinch)]
    points += [target(pinch, 0.786)] * 2
    points += [target(pinch, 0.786, degrees)] * 3
    points += [target(pinch, 0.86, degrees)]
    points += [target(q, 1, degrees) for q in reversed(approach)]
    return dict(tool="move_j", points=points + [HOME + HOME])


def actions():
    # Small overtravel compensates for the compliant wrist and pad slip.
    for path, degrees in (
        (RIGHT, 91),
        (LEFT, 91),
        (FRONT, 90),
        (RIGHT, -91),
        (LEFT, -91),
        (LEFT, -91),
        (FRONT, -97),
        (RIGHT, 91),
        (LEFT, -93),
        (FRONT, -96),
        (RIGHT, 91),
        (LEFT, 91),
        (LEFT, 91),
    ):
        yield turn(path, degrees)
