"""Read the joints in their mating frames. Lengths below are in millimetres."""

from collections import Counter

import numpy as np
from scipy.spatial.transform import Rotation


def transform(pose):
    return np.asarray(pose[:3]) * 1000, Rotation.from_quat(pose[3:])


def relative(layout, parent, child):
    p, r = transform(layout[parent])
    q, s = transform(layout[child])
    return r.inv().apply(q - p), r.inv() * s


def score(record, goals):
    end = record.last
    frames = [f for f in record if f["seconds"] >= end["seconds"] - 0.4]
    final = end["poses"]
    goal = goals["assembled"]
    held = set()
    bearing = Counter()
    for frame in frames:
        loads = Counter()
        for contact in frame["contacts"]:
            a, b = contact["bodies"]
            loads[frozenset((a, b))] += contact["normal_N"]
        for pair, force in loads.items():
            if force > 0.025:
                bearing[pair] += 1
                if any(name.startswith(("left_", "right_")) for name in pair):
                    held.update(pair)

    def stable(name):
        if end["seconds"] - frames[0]["seconds"] < 0.35:
            return False
        p, r = transform(final[name])
        for frame in frames:
            q, s = transform(frame["poses"][name])
            if np.linalg.norm(q - p) > 2 or (r.inv() * s).magnitude() > np.radians(2):
                return False
        return True

    def support(a, b):
        return bearing[frozenset((a, b))] >= 0.75 * len(frames)

    def fit(parent, child, xyz, tilt, yaw):
        p, r = relative(final, parent, child)
        q, s = relative(goal, parent, child)
        error = s.inv() * r
        return (
            np.all(np.abs(p - q) <= xyz)
            and error.as_matrix()[2, 2] >= np.cos(np.radians(tilt))
            and abs(error.as_euler("xyz", degrees=True)[2]) <= yaw
        )

    base, attitude = transform(final["base"])
    placed = (
        stable("base")
        and support("world", "base")
        and abs(base[2]) < 2
        and attitude.as_matrix()[2, 2] > np.cos(np.radians(2))
    )
    # At the slot entrance (y = +65), half of the 88 mm foot is
    # already captured. The blind stop is a separate depth test.
    foot, _ = relative(final, "base", "post")
    upright = (
        stable("post")
        and transform(final["post"])[1].as_matrix()[2, 2] >= np.cos(np.radians(4))
        and (support("world", "post") or (placed and support("base", "post")))
    )
    captured = (
        placed
        and upright
        and support("base", "post")
        and foot[1] >= -5
        and fit("base", "post", [3, 65, 2], 2, 3)
    )
    seated = captured and abs(foot[1]) <= 5

    # The upper assembly can be sound even if the foot stops short.
    p, r = relative(final, "post", "shelf")
    lip = p + r.apply([[143, -21, -11], [143, 21, -11]])
    shelf = (
        upright
        and stable("shelf")
        and support("post", "shelf")
        and np.all((lip[:, 0] >= 23.5) & (lip[:, 2] < 118))
        and fit("post", "shelf", [8, 6, 6], 4, 4)
    )

    # Both corners of the tapered tip must reach the centre plane
    # of the mortise. Only a fully seated shoulder locks the joint.
    blade, r = relative(final, "post", "key")
    gap = float(blade[0] - 24)
    tips = blade + r.apply([[-46, -25, 0], [-46, 25, 0]])
    engaged = (
        shelf
        and stable("key")
        and support("shelf", "key")
        and support("post", "key")
        and gap >= -5
        and np.all(tips[:, 0] <= 0)
        and fit("post", "key", [22, 5, 6], 4, 5)
    )
    locked = engaged and fit("post", "key", [5, 5, 4], 4, 5)

    server = (
        placed
        and stable("server")
        and support("base", "server")
        and fit("base", "server", [8, 8, 2], 3, 180)
    )
    spout = server and fit("base", "server", [8, 8, 2], 3, 20)
    p, r = relative(final, "shelf", "dripper")
    outlet = p + r.apply([0, 0, -24])
    dripper = (
        shelf
        and stable("dripper")
        and support("shelf", "dripper")
        and np.linalg.norm(outlet[:2]) < 5.5
        and outlet[2] < -0.5
        and fit("shelf", "dripper", [6, 6, 2], 3, 180)
    )
    handle = dripper and fit("shelf", "dripper", [6, 6, 2], 3, 18)

    # A touched support can still carry an independently released part.
    # The foot joint requires both the base and the post to be free.
    def credit(points, fitted, *parts):
        return points if fitted and held.isdisjoint(parts) else 0

    stages = dict(
        captured=credit(10, captured, "base", "post"),
        seated=credit(10, seated, "base", "post"),
        tenon=credit(25, shelf, "shelf"),
        engaged=credit(10, engaged, "key"),
        locked=credit(15, locked, "key"),
        server=credit(10, server, "server"),
        spout=credit(5, spout, "server"),
        dripper=credit(10, dripper, "dripper"),
        handle=credit(5, handle, "dripper"),
    )
    return dict(progress=sum(stages.values()) / 100, points=stages, key_gap_mm=gap)
