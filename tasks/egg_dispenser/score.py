"""Grade support, joinery and three interchangeable eggs at rest."""

from itertools import permutations

import numpy as np
from scipy.spatial.transform import Rotation

# Points on the actual timber in the local body frame, mm. Pairs near opposite
# ends and across the grain constrain pitch, roll and yaw as well as position.
LANDMARKS = {
    "lower": [(-89, -28, -29), (-89, 28, -29), (99, 0, 18), (115, 0, -2)],
    "bend": [(-37, -35, 29), (-37, 35, 29), (25, 0, -69), (-19, 0, -21), (40, 0, 61)],
    "upper": [(-82, -26, -55), (-82, 26, -55), (94, -21, -31.5), (94, 21, -31.5), (114, 0, -13)],
}
EGGS = ("egg1", "egg2", "egg3")


def transform(pose, points):
    return 1000 * np.asarray(pose[:3]) + Rotation.from_quat(pose[3:]).apply(points)


def worst(delta):
    return float(np.linalg.norm(delta, axis=-1).max())


def score(record, goals):
    goal = goals["loaded"]
    end = record.last["seconds"]
    if end < 0.5:
        return {"progress": 0.0}
    window = [f for f in record if f["seconds"] >= end - 0.5]
    poses = record.last["poses"]
    touched = set()
    support = []
    for frame in window:
        pairs = set()
        for contact in frame["contacts"]:
            if contact["normal_N"] <= 0.005:
                continue
            a, b = contact["bodies"]
            if "_yam_" in a or "_yam_" in b:
                touched.update((a, b))
            pairs.add(frozenset((a, b)))
        support.append(pairs)

    def supported(name, base):
        pair = frozenset((name, base))
        return name not in touched and sum(pair in pairs for pairs in support) >= 0.8 * len(window)

    aligned = {}
    errors = {}
    for name, points in LANDMARKS.items():
        target = transform(goal[name], points)
        actual = np.array([transform(f["poses"][name], points) for f in window])
        errors[name] = worst(actual - target)
        aligned[name] = errors[name] <= 5 and worst(actual - actual[-1]) <= 1.5 and supported(name, "world")

    # Check the two hidden joints in their respective local frames. The lip can
    # rest just clear of the tongue, but the pin must actually carry load.
    def in_frame(name, other, local):
        p = poses[other]
        return Rotation.from_quat(p[3:]).inv().apply(transform(poses[name], local) - 1000 * np.asarray(p[:3]))

    mouth = in_frame("bend", "lower", [-19, 0, -21])
    pins = in_frame("bend", "upper", [[-37, -21, 29], [-37, 21, 29]])
    lap = aligned["lower"] and aligned["bend"] and worst(mouth - [101, 0, 19]) <= 4
    hooked = (
        aligned["upper"]
        and aligned["bend"]
        and supported("upper", "bend")
        and worst(pins - [[94, -21, -37], [94, 21, -37]]) <= 4
    )
    stages = {
        "lower": 20 * aligned["lower"],
        "bend": 13 * aligned["bend"],
        "lap": 10 * lap,
        "hooks": 24 * hooked,
    }
    positions = {k: 1000 * np.array([f["poses"][k][:3] for f in window]) for k in EGGS}

    def fits(egg, slot):
        base = "upper" if slot == "egg3" else "lower"
        if not (hooked if base == "upper" else aligned[base]):
            return False
        center = positions[egg]
        return (
            supported(egg, base)
            and worst(center - center[-1]) <= 2
            and worst(center - 1000 * np.asarray(goal[slot][:3])) <= 7
        )

    matches = max(
        ([int(fits(k, slot)) for k, slot in zip(order, EGGS)] for order in permutations(EGGS)), key=sum
    )
    stages.update(zip(("lead", "second", "starter"), [11 * n for n in matches]))
    return dict(progress=sum(stages.values()) / 100, points=stages, landmark_error_mm=errors)
