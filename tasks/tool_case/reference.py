"""Synchronous joint paths from the stock station's YAM IK."""

import numpy as np
from scipy.spatial.transform import Rotation
from simple_rua_envs import yam


def move(left, right):
    def path(xbase, points):
        result = []
        for (x, y), z, yaw, gap, *tip in points:
            base = (xbase, -0.3, 0.0025)
            if tip:
                r = Rotation.from_euler("XZX", [tip[0], yaw, 180], degrees=True)
                joints = yam.solve(base, x / 1000, y / 1000, z / 1000, quat_wxyz=r.as_quat(scalar_first=True))
            else:
                joints = yam.solve(base, x / 1000, y / 1000, z / 1000, yaw=yaw)
            result.append([*joints, gap / 93.9])
        return result

    lq, rq = path(-0.305, left), path(0.305, right)
    # Hold the last waypoint while the other hand finishes its move.
    lq += [lq[-1]] * (len(rq) - len(lq))
    rq += [rq[-1]] * (len(lq) - len(rq))
    return dict(tool="move_j", points=[a + b for a, b in zip(lq, rq, strict=True)])


def roll(x, y, direction, high, thickness, along=0):
    """Straddle the part, catch the upper edge with one pad and let it tip."""
    a = np.deg2rad(direction)
    axis = np.array([np.cos(a), np.sin(a)])
    first = [x, y] + (45 - thickness / 2) * axis + along * np.array([-axis[1], axis[0]])
    sweep = [
        (-20, 165),
        (-20, high + 20),
        (-20, high + 3),
        (-8, high + 3),
        (3, high + 3),
        (13, high + 3),
        (24, high + 3),
        (38, high + 3),
        (45, high + 22),
        (45, 165),
    ]
    return [(first + d * axis, z, (direction + 90) % 180 - 90, 90) for d, z in sweep]


def pack(start, end, width):
    """Pinch across the long flats. Keep the two wrists apart at the back rim."""
    x, y, a = start
    u, v, b = end
    grip = width - 6
    seat = 73 if v > 0 else 68
    return [
        *[((x, y), z, a, 85) for z in (128, 60, 33, 18, 14.4)],
        *[((x, y), z, a, grip) for z in (14.4, 57, 115)],
        (((x + u) / 2, (y + v) / 2), 127, (a + b) / 2, grip),
        *[((u, v), z, b, grip) for z in (105, 73, seat + 1, seat, seat)],
        *[((u, v), z, b, width + 9) for z in (seat, 75, 145)],
    ]


def slide(out):
    """Drive both thumb pieces equally so the drawer remains centred."""

    def sweep(side):
        start, end = (114, 149) if out else (149, 109)
        mid = (start + end) / 2
        approach = [(start, 145, 32)] if out else [(start, z, 44) for z in (145, 119, 99, 86)]
        return [
            ((side * x, -45), z, 0, gap)
            for x, z, gap in [
                *approach,
                (start, 85, 32),
                (start, 59, 32),
                (start, 59, 11),
                (mid, 59, 11),
                (end, 59, 11),
                (end, 59, 11),
                (end, 59, 32),
                (end, 85, 32),
                (end, 150, 32),
            ]
        ]

    return move(sweep(-1), sweep(1))


def bolt(unlock):
    """Slide the tab between the fixed stops on the right cheek."""
    start, end = (160, 201) if unlock else (196, 155)
    path = [
        ((x, 19), z, 0, g)
        for x, z, g in [
            (start, 150, 30),
            (start, 92, 30),
            (start, 60, 30),
            (start, 60, 11),
            ((start + end) / 2, 60, 11),
            (end, 60, 11),
            (end, 60, 11),
            (end, 60, 32),
            (end, 150, 32),
        ]
    ]
    return move([((-212, -13), 159, -30, 46)], path)


def pull():
    """Take the pull between the pads and draw it out against the end stops."""
    path = [
        (8, 140, 30),
        (8, 83, 24),
        (8, 64, 26),
        (8, 59, 24),
        (8, 54, 22),
        (8, 53, 22),
        (8, 48, 21),
        (8, 42, 21),
        (8, 36, 21),
        (8, 33, 16),
        (8, 33, 9),
        *((y, 32, 9) for y in (-10, -28, -46, -66, -86, -104, -121, -138, -154, -156, -164, -164)),
        (-160, 32, 16),
        (-158, 32, 20),
        (-156, 46, 20),
        (-156, 60, 20),
        (-156, 137, 30),
    ]
    return move([((-2, y), z, -90, g) for y, z, g in path], [((236, -15), 155, 0, 56)])


def install():
    """Lift by the central rib and guide both feet into the drawer sockets."""
    path = [
        ((0, y), z, -90, g)
        for y, z, g in [
            (-262, 138, 42),
            (-262, 89, 42),
            (-262, 56, 42),
            (-262, 49, 42),
            (-262, 49, 9),
            (-262, 49, 9),
            (-262, 81, 9),
            (-262, 145, 9),
            (-192, 154, 9),
            (-119, 151, 9),
            (-44, 148, 9),
            (2, 140, 9),
            (9, 122, 9),
            (10, 107, 9),
            (10, 95, 9),
            (10, 88, 9),
            (9, 82, 9),
            (9, 78, 9),
            (9, 74, 9),
            (9, 70, 9),
            (8, 67, 9),
            (8, 64, 9),
            (8, 64, 9),
            (8, 64, 26),
            (8, 70, 28),
            (6, 85, 28),
            (2, 110, 28),
            (-5, 145, 28),
        ]
    ]
    return move(path, [((239, -34), 158, 0, 46)])


def invert(side, width):
    """Roll a face-down instrument about its long axis over a split bench rest."""
    x, yaw = side * 305, side * 90
    hold, release = width - 6, width + 14
    if width == 66:
        # Lift the angle gauge off the bench and bring it to the vacant right rest.
        start = (364, -157)
        approach = [
            *((start, z, 66, 92, 0) for z in (147, 98, 65, 54, 48, 44, 40, 33, 24, 18, 16)),
            *((start, z, 66, hold, 0) for z in (16, 32, 67, 118)),
            ((325, 0), 138, 78, hold, 0),
            ((305, 70), 125, 90, hold, 0),
            ((305, 113), 119, 90, hold, 0),
        ]
        height, edge = 115, 92
    else:
        approach = [
            *(((x, 113), z, yaw, width + 25, 0) for z in (139, 90, 70)),
            *(((x, 113), z, yaw, hold, 0) for z in (70, 105)),
        ]
        height, edge = 105, 57 + width / 2
    return [
        *approach,
        *(((x, 113), height, yaw, hold, a) for a in (12, 24, 36, 48, 60, 68, 74, 78)),
        *(((x, 113), edge, yaw, gap, 78) for gap in (hold, hold, release, release)),
        *(
            ((x, y), z, yaw, release, angle)
            for y, z, angle in [
                (98, edge + 3, 78),
                (81, edge + 8, 78),
                (60, edge + 20, 74),
                (55, 115, 64),
                (55, 130, 45),
                (55, 145, 24),
                (55, 145, 0),
            ]
        ),
    ]


def bench(side, thickness):
    """Regrasp across the narrow dimension and stand the tool on the bench."""
    hold = thickness - 5
    return [
        ((side * 305, y), z, side * 90, g)
        for y, z, g in [
            (105, 145, 49),
            (112, 109, 49),
            (112, 82, 49),
            (112, 82, hold),
            (112, 135, hold),
            (46, 132, hold),
            (0, 113, hold),
            (0, 53, hold),
            (0, 27, hold),
            (0, 27, 48),
            (0, 68, 48),
            (0, 135, 48),
        ]
    ]


def turn_square():
    """Pivot the thick end of the square until the rule points up."""
    start = (-244.7, -186.5)
    return [
        *((start, z, -20, 58, 0) for z in (129, 81, 53, 36, 24, 17, 14)),
        *((start, z, -20, 26, 0) for z in (14, 47, 100)),
        ((-272, -80), 135, -43, 26, 0),
        ((-301, 8), 136, -67, 26, 0),
        ((-308, 63), 133, -90, 26, 0),
        ((-308, 113), 118, -90, 26, 0),
        *(((-308, 113), 113, -90, 26, a) for a in (12, 24, 36, 48, 60, 68, 74, 78, 81)),
        *(((-308, 113), 72, -90, g, 81) for g in (26, 26, 40, 40)),
        *(
            ((-308, y), z, -90, 40, angle)
            for y, z, angle in [
                (98, 77, 81),
                (81, 85, 78),
                (60, 96, 74),
                (55, 115, 64),
                (55, 130, 45),
                (55, 145, 24),
                (55, 145, 0),
            ]
        ),
    ]


def lift_square():
    """Pinch the stock near the end opposite the steel rule."""
    return [
        ((-343, 64), 149, -90, 45),
        *(((-330, 116), z, -90, g) for z, g in [(145, 45), (107, 45), (78, 45), (78, 15), (143, 15)]),
        ((-355, 28), 142, -71, 15),
        ((-382, -58), 137, -42, 15),
        *(
            ((-403, -138), z, -20, g)
            for z, g in [(118, 15), (63, 15), (32, 15), (24, 15), (24, 45), (68, 45), (135, 45)]
        ),
    ]


def actions():
    yield bolt(True)
    yield pull()
    yield slide(True)
    yield install()
    yield move(invert(-1, 40), invert(1, 46))
    yield move(bench(-1, 20), bench(1, 22))
    yield move(roll(-305, 0, -90, 40, 20), roll(305, 0, -90, 46, 22))
    yield move(pack((-330, -42, -90), (-100, 9, -90), 40), pack((331, -46.5, 97), (100, 9.5, 90.5), 46))
    yield move(turn_square(), invert(1, 66))
    yield move(lift_square(), bench(1, 26))
    yield move(roll(-394, -111, -20, 110, 4, 27), roll(305, 0, -90, 66, 26))
    yield move(pack((-368, -126, -20), (-116, -70, 0.7), 32), pack((305, -57, 0), (99, -65, 0), 68))
    yield slide(False)
    push = [
        (-190, 123),
        (-190, 53),
        (-190, 32),
        (-182, 31),
        *((y, 31) for y in range(-168, 14, 16)),
        (9, 31),
        (7, 31),
        (-23, 36),
        (-54, 90),
        (-54, 135),
    ]
    yield move([((-10, y), z, -90, 5) for y, z in push], [((239, -34), 158, 0, 46)])
    yield bolt(False)
    yield move([((-165, -32), 185, -48, 54)], [((258, 8), 185, 0, 54)])
    yield move([((-250, 21), 184, -15, 74)], [((280, 20), 189, 0, 74)])
    yield dict(tool="move_j", points=[yam.joint_pos(yam.HOME)])
