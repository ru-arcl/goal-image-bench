"""Measure registration of the three permanent facelets on each moving corner."""

from itertools import product

import numpy as np
from scene import corners as puzzle
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist
from scipy.spatial.transform import Rotation

PIECES = tuple(f"piece{i}" for i in range(1, 8))


def corners(poses):
    # Every body uses the hub as its local origin. Compare the painted surfaces
    # as well as the rotations so a loose piece cannot count by facing the right way.
    data = np.array([poses[name] for name in PIECES])
    axes = np.array(list(product([-1, 1], repeat=3)))[1:]
    local = axes[:, None] * (19.1 + 18.9 * np.eye(3))
    rotation = Rotation.from_quat(data[:, 3:])
    centers = data[:, None, :3] * 1000 + local @ rotation.as_matrix().transpose(0, 2, 1)
    return centers, rotation, data[:, :3] * 1000


def score(record, goals):
    target, wanted, hub = corners(goals["pattern"])
    # Each target sticker must match a distinct physical sticker of its color.
    colors = np.array([rgb for _, _, trio in puzzle("initial") for rgb in trio][3:])
    same = np.all(colors[:, None] == colors[None, :], axis=2)
    distances = np.zeros((21, 21))
    degrees = np.zeros(7)
    start = record.last["seconds"] - 0.5
    touched = set()
    drift = np.zeros(7)
    for frame in record:
        if frame["seconds"] < start:
            continue
        current, orientation, pivots = corners(frame["poses"])
        drift = np.maximum(drift, np.linalg.norm(pivots - hub, axis=1))
        for contact in frame["contacts"]:
            bodies = contact["bodies"]
            if contact["normal_N"] > 0 and any("yam" in name for name in bodies):
                touched.update(name for name in bodies if name in PIECES)
        distances = np.maximum(distances, cdist(current.reshape(-1, 3), target.reshape(-1, 3)))
        degrees = np.maximum(degrees, np.rad2deg((orientation * wanted.inv()).magnitude()))

    # A detached corner invalidates the assembly even when its stickers face the right way.
    detached = [name for name, offset in zip(PIECES, drift) if offset > 16.5]
    if detached:
        return dict(progress=0.0, intact=False, detached=detached, pivot_error_mm=drift.tolist())

    # Remove loaded pieces before assignment so that a held sticker cannot
    # claim a slot that another sticker of the same color could earn.
    held = np.array([name in touched for name in PIECES])
    same[np.repeat(held, 3)] = False
    matches = same * np.clip((17.5 - distances) / 12, 0, 1)
    sticker_credit = matches[linear_sum_assignment(matches, maximize=True)].mean()
    worst = np.diag(distances).reshape(7, 3).max(axis=1)
    errors = np.maximum((worst - 5.5) / 12, (degrees - 7) / 23)
    fractions = np.clip(1 - errors, 0, 1)
    fractions[held] = 0.0
    return dict(
        progress=float((sticker_credit + fractions.mean()) / 2),
        sticker_credit=float(sticker_credit),
        intact=True,
        released=not touched,
        held=sorted(touched),
        corner_credit=fractions.tolist(),
        sticker_error_mm=worst.tolist(),
        rotation_error_deg=degrees.tolist(),
    )
