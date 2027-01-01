"""Set A pose quality with a full-credit plateau and per-object release history."""
from itertools import permutations

import numpy as np
from scipy.spatial.transform import Rotation

# Local axes in the stable asset frames. A line permits reversal, an axis does not.
SYMMETRY = {'bread': 'D2_z', 'plate': 'axis_z', 'mug': 'axis_z', 'phone': 'C2_z', 'bowl': 'axis_z', 'milk': 'C2_z'}
INTERCHANGEABLE = ()


def rotation_error(name, actual, target):
    relative = Rotation.from_quat(target).inv() * Rotation.from_quat(actual)
    rule = SYMMETRY.get(name)
    if rule in ("axis_y", "axis_z", "line_z"):
        axis = [0, 1, 0] if rule == "axis_y" else [0, 0, 1]
        cosine = relative.apply(axis) @ axis
        if rule == "line_z":
            cosine = abs(cosine)
        return np.degrees(np.arccos(np.clip(cosine, -1, 1)))
    if rule:
        group, axis = rule.split("_")
        relative = relative.reduce(left=Rotation.create_group(group, axis=axis.upper()))
    return np.degrees(relative.magnitude())


def quality(name, actual, target):
    # Ignore roundoff from the quaternion conversion at exact boundaries.
    d = round(float(np.linalg.norm(np.subtract(actual[:3], target[:3]))) * 1000, 10)
    a = round(float(rotation_error(name, actual[3:], target[3:])), 10)
    if d >= 30 or a >= 20:
        return 0.0
    return (1 - (max(0, d - 5) / 25) ** 2) * (1 - (max(0, a - 5) / 15) ** 2)


def settled(record):
    last = record.last
    if last["seconds"] - record.first["seconds"] < 0.4:
        return set()
    stable = set(last["poses"])
    for frame in record:
        if last["seconds"] - frame["seconds"] > 0.4 + 1e-9:
            continue
        for contact in frame["contacts"]:
            bodies = contact["bodies"]
            if any(b.startswith("panda_") or b == "camera_link" for b in bodies):
                stable.difference_update(bodies)
        for name in tuple(stable):
            p, q = frame["poses"][name], last["poses"][name]
            if (np.linalg.norm(np.subtract(p[:3], q[:3])) > 0.0015
                    or abs(np.dot(p[3:], q[3:])) < 0.9998):
                stable.remove(name)
    return stable


def layout(poses, goals, released):
    def pair(name, target):
        return quality(name, poses[name], goals[target]) if name in released else 0.0

    points = {k: pair(k, k) for k in goals if k not in INTERCHANGEABLE}
    if INTERCHANGEABLE:
        names = INTERCHANGEABLE
        pairs = {(i, j): pair(i, j) for i in names for j in names}
        candidates = (tuple(pairs[i, j] for i, j in zip(names, perm)) for perm in permutations(names))
        best = max(candidates, key=lambda q: (sum(x > 0 for x in q), sum(q)))
        points.update(zip(INTERCHANGEABLE, best))
    return sum(points.values()) / len(goals), points


def score(record, goals):
    goal = goals["goal"]
    initial, _ = layout(record.first["poses"], goal, set(goal))
    current, points = layout(record.last["poses"], goal, settled(record))
    return dict(progress=max(0.0, current - initial) / (1 - initial),
                initial=initial, quality=current, objects=points)
