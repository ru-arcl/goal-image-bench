from itertools import product

import numpy as np
import trimesh as tm
from scipy.spatial.transform import Rotation as R

from gib.sdk import Camera, Scene

CENTER = np.array([0, -65, 120])
FRAME = R.from_matrix(
    [
        [0.70710678, -0.70710678, 0],
        [0.40824829, 0.40824829, -0.81649658],
        [0.57735027, 0.57735027, 0.57735027],
    ]
)
# Positive layers along the local X, Y and Z axes. Negate a number to reverse.
SCRAMBLE_A = (-3, -2, -3, 1, 1, 2, 1, -3, 1, 1, -2)
SCRAMBLE_B = (1, 3, 3, -2, -3, 2, -3, 1, -2, 3, -2, -3)
CORNERS = np.array(list(product([-1, 1], repeat=3)))


def layout(turns):
    """Rotate every corner in each selected half-space by a legal quarter turn."""
    states = [R.identity() for c in CORNERS]
    for k in turns:
        i = abs(k) - 1
        q = R.from_rotvec(np.eye(3)[i] * np.sign(k) * np.pi / 2)
        for j, c in enumerate(CORNERS):
            if states[j].apply(c)[i] > 0:
                states[j] = q * states[j]
    return states


def hull(points):
    return tm.convex.convex_hull(np.asarray(points) * 0.001)


def cyl(r, lo, hi):
    return tm.creation.cylinder(r * 0.001, (hi - lo) * 0.001, sections=16).apply_translation(
        [0, 0, (lo + hi) * 0.0005]
    )


def axis(j):
    return R.from_matrix(np.roll(np.eye(3), j + 1, axis=0))


def smooth_shell(v):
    # Drop the innermost vertex to clear the swept volume of the spindle caps.
    points = np.array(list(product([3.25, 34.95], repeat=3)))[1:]
    sphere = tm.creation.icosphere(subdivisions=3).vertices
    shell = hull((points[:, None, :] + 2.75 * sphere).reshape(-1, 3) * v)
    vertex = shell.vertices * 1000
    near = np.linalg.norm(vertex[:, None, :] - points * v, axis=-1).argmin(1)
    shell.vertex_normals = (vertex - points[near] * v) / 2.75
    return shell


# Opposite pairs on a solved cube. Each vinyl tile stays on the same corner.
COLORS = (
    (0.89, 0.055, 0.17),
    (0.01, 0.69, 0.42),
    (0.96, 0.975, 0.992),
    (0.99, 0.39, 0.035),
    (0.055, 0.34, 0.87),
    (0.995, 0.837, 0.035),
)
ABS = (0.078, 0.087, 0.102)
BRASS = (0.84, 0.639, 0.356)
DARK = (0.235, 0.263, 0.312)


def corners(label):
    """Give each body a fixed local frame at its A slot, then place it in A or B."""
    a = layout(SCRAMBLE_A)
    b = a if label == "initial" else layout(SCRAMBLE_B)
    slots = {}
    for solved, initial, final in zip(CORNERS, a, b):
        corner = tuple(initial.apply(solved).round().astype(int))
        colors = [None] * 3
        for j, face in enumerate(np.abs(initial.as_matrix()).argmax(axis=0)):
            colors[face] = COLORS[j + 3 * (solved[j] < 0)]
        slots[corner] = (final * initial.inv(), colors)
    for v in CORNERS:
        yield v, *slots[tuple(v)]


def tile(v, j):
    # Thin rounded vinyl with a rolled edge.
    angles = (np.arange(4)[:, None] * np.pi / 2 + np.linspace(0, np.pi / 2, 12)).ravel()
    u = np.column_stack((np.cos(angles), np.sin(angles)))
    xy = np.repeat([[1, 1], [-1, 1], [-1, -1], [1, -1]], 12, axis=0) * 12.45
    rows = []
    for h, r in [(37.69, 3.85), (37.9, 3.85), (37.98, 3.81), (38, 3.73)]:
        rows.append(np.c_[xy + u * r + 19.1, np.full(len(u), h)])
    face = hull(np.roll(np.vstack(rows), j + 1, axis=1) * v)
    normals = face.vertex_normals.copy()
    normals[np.abs(face.vertices[:, j]) > 0.03799] = v[j] * np.eye(3)[j]
    face.vertex_normals = normals
    return face


def turned(profile):
    return tm.creation.revolve(np.array(profile) * 0.001, sections=96)


def pedestal(scene):
    foot = turned([(0, 0), (57, 0), (58, 1), (58, 2.7), (0, 2.7)])
    rim = turned([(0, 2.7), (62, 2.7), (64, 4.7), (64, 10), (63.8, 10.5), (61, 13.3), (0, 13.3)])
    hub = turned(
        [
            (0, 13.3),
            (26, 13.3),
            (26, 15.3),
            (25, 16.3),
            (21, 16.3),
            (14, 23.3),
            (14, 43),
            (17, 46),
            (17, 51),
            (14, 54),
            (0, 54),
        ]
    )
    jaws = []
    for j in range(3):
        p = np.array(list(product([-42.5, -38], [-38, -23], [-38, -23])))
        jaws.append(hull(FRAME.apply(np.roll(p, j, axis=1)) + [0, 0, CENTER[2]]))
    scene.mesh(
        "stand",
        tm.util.concatenate([rim, hub]),
        xyz=(0, -0.065, 0),
        mass=0.73,
        hulls=[foot, rim, hub, *jaws],
        fixed=True,
        color=DARK,
        metallic=0.71,
        roughness=0.35,
    )
    scene.visual("stand", foot, color=ABS, roughness=0.84)
    trim = [
        turned([(63.85, 6.7), (64.1, 6.7), (64.1, 7.7), (63.85, 7.7), (63.85, 6.7)]),
        turned([(54, 13.24), (54.45, 13.24), (54.45, 13.37), (54, 13.37), (54, 13.24)]),
        turned([(60, 13.24), (60.3, 13.24), (60.3, 13.37), (60, 13.37), (60, 13.24)]),
        turned([(13.9, 31), (14.15, 31), (14.15, 35), (13.9, 35), (13.9, 31)]),
    ]
    for i in range(72):
        length = 4.1 if i % 6 == 0 else 1.8
        tick = tm.creation.box([length * 0.001, 0.00046, 0.0001])
        tick.apply_translation([0.0592 - length * 0.0005, 0, 0.01334])
        tick.apply_transform(tm.transformations.rotation_matrix(i * np.pi / 36, [0, 0, 1]))
        trim.append(tick)
    scene.visual("stand", tm.util.concatenate(trim + jaws), color=BRASS, metallic=0.79, roughness=0.29)
    screws = []
    for i in range(3):
        a = 2 * np.pi * i / 3 + np.pi / 2
        bolt = turned(
            [(0, 13.3), (3.8, 13.3), (3.8, 13.95), (3.15, 14.6), (1.6, 14.6), (1.6, 13.5), (0, 13.5)]
        )
        screws.append(bolt.apply_translation([0.045 * np.cos(a), 0.045 * np.sin(a), 0]))
    scene.visual(
        "stand", tm.util.concatenate(screws), color=(0.63, 0.67, 0.72), roughness=0.29, metallic=0.88
    )


def camera(label):
    if label == "reverse":
        return Camera((0, 0.39, 0.164), (0, -0.065, 0.088), fx=1370, fy=1370, cx=640, cy=360)
    return None


def retainer():
    # A turning neck sweeps a small circle on the bearing sphere. One
    # direction cosine always has magnitude 1/sqrt(3). Extending the caps
    # diagonally closes the escape gaps while keeping those circles clear.
    for sx, sy in product([-1, 1], repeat=2):
        points = []
        for x, y in product([0, 1], repeat=2):
            points.append((8.10 * x, 8.10 * y, 17.34 - 2.25 * (x + y)))
            points.append((9.65 * x, 9.65 * y, (20.55, 18.0, 15.20)[x + y]))
        yield hull(np.array(points) * (sx, sy, 1))


def setup(label: str) -> Scene:
    scene = Scene(camera(label))
    center = CENTER * 0.001
    core = []
    cap = list(retainer())
    for j in range(3):
        for sign in (-1, 1):
            for sector in cap:
                core.append(hull(axis(j).apply(sector.vertices) * (1000 * sign)))
        core.append(cyl(0.78, -17.0, 17.0))
        core[-1].vertices = axis(j).apply(core[-1].vertices)
    # The fixed bottom corner is keyed to the spindle hub by a diagonal pin.
    pin = cyl(0.84, -5.5, 0)
    pin.vertices = FRAME.inv().apply(pin.vertices)
    core.append(pin)
    scene.mesh(
        "core",
        tm.util.concatenate(core),
        xyz=center,
        xyzw=FRAME.as_quat(),
        fixed=True,
        mass=0.05,
        hulls=core,
        friction=0.028,
        color=ABS,
    )
    for n, (v, state, colors) in enumerate(corners(label)):
        points = np.array(list(product([2.2, 35.9], repeat=3)))[1:]
        dirs = np.array(list(product([-1, 0, 1], repeat=3)))
        dirs = dirs[dirs.any(1)]
        dirs = dirs / np.linalg.norm(dirs, axis=1)[:, None]
        shell = hull((points[:, None, :] + 2.1 * dirs).reshape(-1, 3) * v)
        # The octant foot fits behind the six mushroom caps. The narrow
        # diagonal neck lets it sweep between the caps on any of three axes.
        foot = np.array(list(product([1, 2, 3, 4, 6, 9, 13], repeat=3)))
        foot = foot / np.linalg.norm(foot, axis=1)[:, None] * 16.0
        foot = hull(np.vstack(([0.85] * 3, foot[foot.min(1) > 0.85])) * v)
        neck = tm.creation.cylinder(0.00115, segment=np.outer([0.009, 0.013], v), sections=16)
        parts = [foot, neck, shell]
        scene.mesh(
            f"piece{n}",
            tm.util.concatenate((foot, neck, smooth_shell(v))),
            xyz=center,
            xyzw=(FRAME * state).as_quat(),
            fixed=n == 0,
            mass=0.036,
            hulls=parts,
            friction=0.072,
            color=ABS,
            roughness=0.29,
        )
        for j in range(3):
            scene.visual(f"piece{n}", tile(v, j), color=colors[j], roughness=0.38)
    pedestal(scene)
    return scene
