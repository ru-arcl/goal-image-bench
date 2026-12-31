"""A counter-mounted, two-tier gravity feeder. Workshop dimensions in mm."""

from functools import cache

import numpy as np
import trimesh as tm
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.spatial.transform import Rotation

from gib.sdk import Camera, Scene

Y = -60
GRADE = 0.153
BANK = 0.17
MAPLE, OAK, MOSS, HONEY = range(4)


def low(x):
    return 31 + (x + 132) * GRADE


def high(x):
    return 136 + (68 - x) * GRADE - 0.41 * np.clip(-96 - x, 0, 16)


def hull(points):
    return tm.convex.convex_hull(np.asarray(points, float))


def prism(points, y, width):
    return hull([(x, y + s * width / 2, z) for s in (-1, 1) for x, z in points])


def rounded(mesh, radius):
    # Inset the halfspaces before rolling a small sphere around every corner.
    from scipy.spatial import HalfspaceIntersection

    normals = mesh.face_normals
    planes = np.column_stack((normals, radius - (normals * mesh.triangles[:, 0]).sum(1)))
    corners = HalfspaceIntersection(planes, mesh.center_mass).intersections
    shell = tm.creation.icosphere(subdivisions=2, radius=radius)
    return hull((corners[:, None, :] + shell.vertices).reshape(-1, 3))


def rod(x, y, z, radius, height, horizontal=True):
    m = tm.creation.cylinder(radius=radius, height=height, sections=48)
    if horizontal:
        m.apply_transform(tm.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))
    return m.apply_translation([x, y, z])


@cache
def veneer():
    """Quarter-sawn grain atlas. The four bands share a physical grain scale."""
    rng = np.random.default_rng(210)
    v, u = np.indices((384, 1152), dtype=np.float32)
    swatches = []
    for base in [(235, 189, 132), (204, 142, 87), (68, 116, 99), (238, 184, 111)]:

        def noise(sy, sx):
            a = gaussian_filter(rng.standard_normal(u.shape, dtype="f"), (sy, sx))
            return a / a.std()

        ripple = 3 * np.sin(u * 0.007 + v * 0.017) + 2 * np.sin(u * 0.018 - v * 0.008) + 1.8 * noise(18, 40)
        grain = v + ripple + 0.22 * noise(3, 12)
        ring = np.sin(0.73 * grain + 2.6 * np.sin(0.18 * grain))
        shade = 0.021 * noise(4, 25) + 0.023 * noise(0.56, 6) + 0.018 * noise(0.44, 1)
        shade += (
            0.018 * ring - 0.087 * np.maximum(0, ring) ** 7 - 0.03 * np.maximum(0, noise(0.48, 3) - 1) ** 2
        )
        col = np.array(base) * (1 + shade[..., None] * [0.8, 1, 1.15])
        swatches.append(col.clip(0, 255).astype("uint8"))
    return Image.fromarray(np.concatenate(swatches))


def finish(boards):
    uvs = []
    for i, (board, stain, axis) in enumerate(boards):
        x, y, z = np.roll((board.vertices - board.bounds.mean(0)).T, -axis, axis=0)
        # Across-grain projection continues around the roundovers.
        u = 0.5 + (x + 0.06 * z + 16 * np.sin(8 * i)) / 394
        v = 0.5 + (y + 0.82 * z + 9 * np.sin(4 * i)) / 164
        uvs.append(np.column_stack((u, (v + stain) / 4)))
    solid = tm.util.concatenate([b for b, _, _ in boards])
    solid.visual = tm.visual.TextureVisuals(uv=np.concatenate(uvs), image=veneer())
    solid.apply_scale(0.001)
    # Preserve the sharp change in normals at the join between each bank and rail.
    solid.vertex_normals = np.vstack([b.vertex_normals for b, _, _ in boards])
    return solid


def sweep(inside, outside, side, edge):
    # A continuous steam-bent rim. Give the top two edges a rolled shoulder.
    if edge:
        coords = [(26, 0), (32, 0)]
        for y0, t0 in ((30.8, 0), (27.2, np.pi / 2)):
            for t in np.linspace(t0, t0 + np.pi / 2, 7):
                coords.append((y0 + 1.2 * np.cos(t), 0.94 + 0.06 * np.sin(t)))
    else:
        coords = [(0, 0), (26, 0), (26, 1), (0, 1)]
    n = len(coords)
    vertices = []
    for inner, outer in zip(inside, outside):
        for y, f in coords:
            x, z = np.asarray(inner) * f + np.asarray(outer) * (1 - f)
            vertices.append([x, side * y, z if edge else z + BANK * y])
    faces = []
    for j in range(len(inside) - 1):
        for i in range(n):
            a, b = j * n + i, j * n + (i + 1) % n
            faces.extend([(a, b, b + n), (a, b + n, a + n)])
    m = n * (len(inside) - 1)
    for i in range(1, n - 1):
        faces.extend([(0, i + 1, i), (m, m + i, m + i + 1)])
    strip = tm.Trimesh(vertices, faces, process=False)
    if strip.volume < 0:
        strip.invert()
    if edge:
        normals = strip.vertex_normals.copy().reshape(-1, n, 3)
        normals[:, 0, :] = (0, -side, 0)
        normals[:, 1, :] = (0, side, 0)
        strip.vertex_normals = normals.reshape(-1, 3)
    else:
        # Use the true tangent of the bend, without blending the bank into its ends.
        dx, dz = np.gradient(inside, axis=0).T
        vec = np.column_stack((-dz, -side * BANK * dx, dx))
        up = vec / np.linalg.norm(vec, axis=1, keepdims=True)
        strip.vertex_normals = np.stack([-up, -up, up, up], axis=1).reshape(-1, 3)
    return strip


class Part:
    def __init__(self):
        self.boards, self.hulls, self.brass = [], [], []
        self.slots = []

    def timber(self, solid, stain=MAPLE, radius=1.3, axis=0):
        self.hulls.append(solid)
        self.boards.append((rounded(solid, radius) if radius else solid, stain, axis))

    def block(self, size, center, stain=MAPLE, radius=1.3, axis=None):
        m = tm.creation.box(extents=size).apply_translation(center)
        self.timber(m, stain, radius, np.argmax(size) if axis is None else axis)

    def screw(self, x, y, z, radius, upright=False):
        # Flush head, milled driver slot, and the collar of the shoulder bolt.
        self.brass.append(rod(x, y, z, radius, 0.8, not upright))
        notch = tm.creation.box(extents=(radius * 1.34, 0.20, 0.53))
        notch.apply_transform(tm.transformations.rotation_matrix(0.42 + np.sin(x + y + z), [0, 1, 0]))
        if upright:
            notch.apply_transform(tm.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))
            self.slots.append(notch.apply_translation((x, y, z + 0.39)))
        else:
            self.slots.append(notch.apply_translation((x, y + 0.39 * np.sign(y), z)))

    def fit(self, scene, name, mass, origin, start, initial, fixed=False, yaw=0, roll=0):
        mesh = finish(self.boards).apply_translation(-np.asarray(origin) * 0.001)
        for m in self.hulls:
            m.apply_translation(-np.asarray(origin)).apply_scale(0.001)
        pos = start if initial else np.asarray(origin) + (0, Y, 0)
        pose = Rotation.from_euler("zx", [yaw, roll], degrees=True) if initial else Rotation.identity()
        scene.mesh(
            name,
            mesh,
            xyz=np.asarray(pos) / 1000,
            xyzw=pose.as_quat(),
            mass=mass,
            fixed=fixed,
            hulls=self.hulls,
            color=(1, 1, 1),
            roughness=0.44,
            friction=0.69,
        )
        if self.brass:
            metal = tm.util.concatenate(self.brass)
            metal.apply_translation(-np.asarray(origin)).apply_scale(0.001)
            scene.visual(
                name,
                tm.graph.smooth_shade(metal, angle=0.7, facet_minarea=None),
                color=(0.96, 0.77, 0.51),
                roughness=0.31,
                metallic=0.78,
            )
            grooves = tm.util.concatenate(self.slots)
            grooves.apply_translation(-np.asarray(origin)).apply_scale(0.001)
            scene.visual(name, grooves, color=(0.26, 0.16, 0.09), metallic=0.37, roughness=0.49)


def stand(scene):
    p = Part()
    p.block((338, 112, 14), (0, 0, 7), MOSS, 4)
    for x in (-155, 155):
        for y in (-43, 43):
            p.screw(x, y, 14, 4.8, True)
    # A deep cantilevered shelf on the left. The low ramp slides under it.
    p.block((18, 71, 78), (-154, 0, 53), OAK, 3)
    p.block((47, 72, 12), (-139.5, 0, 88), MOSS, 2)
    p.block((15, 72, 26), (-155.5, 0, 104), MOSS, 3)
    for s in (-1, 1):
        p.block((42, 6, 9), (-130, 38 * s, 18.5), OAK, 1.8)
        p.block((60, 6, 9), (54, 47 * s, 18.5), OAK, 1.8)
        p.block((54, 6, 10), (110, 47 * s, 19), OAK, 1.8)
        p.block((28, 6, 10), (-130, 38 * s, 98), OAK, 1.6)
    # A forward-facing cleat captures the shoe underneath the lower tray.
    p.block((12, 38, 10), (-70, 0, 19), OAK, 1)
    p.block((33, 38, 6), (-59.5, 0, 26), MOSS, 1)
    p.block((12, 72, 14), (159, 0, 21), MOSS, 2)
    p.fit(scene, "stand", 0.53, (0, 0, 0), None, False, fixed=True)


def lane(p, upper):
    top = high if upper else low
    end = 68 if upper else 64
    edges = [-132, -112, -96, end] if upper else [-132, end]

    def under(x):
        return 128 + (68 - x) * GRADE - 6.56 if upper else low(x) - 8

    for s in (-1, 1):
        for a, b in zip(edges, edges[1:]):
            bank = hull(
                [(x, s * y, z) for x in (a, b) for y in (0, 26) for z in (under(x), top(x) + BANK * y)]
            )
            normal = np.array([(top(a) - top(b)) / (b - a), -BANK * s, 1])
            bank.vertex_normals = np.array(
                [normal if z > under(x) + 1 else -normal for x, _, z in bank.vertices]
            ) / np.linalg.norm(normal)
            p.timber(bank, MAPLE, 0)
        plank = [(-132, under(-132)), (end, under(end)), (end, top(end) + 15), (-132, top(-132) + 15)]
        p.timber(prism(plank, 29 * s, 6), OAK, 1.3)
    h = top(-132) + 23 - under(-132)
    p.block((9, 64, h), (-136.5, 0, under(-132) + h / 2), MOSS, 2.3)


def lower(scene, initial):
    p = Part()
    lane(p, False)
    for x, w in ((-124, 28), (45, 38)):
        p.block((w, 64, 8), (x, 0, 18), OAK, 1.2)
        for s in (-1, 1):
            a, b = x - w / 2, x + w / 2
            p.timber(prism([(a, 21), (b, 21), (b, low(b) - 6), (a, low(a) - 6)], 26 * s, 10), OAK, 0.95)
    # A rear-facing shoe leaves an open slot for the base cleat.
    p.block((11, 38, 24), (-30.5, 0, 29), OAK, 1)
    p.block((31, 38, 5), (-40.5, 0, 17.5), MOSS, 1)
    # The return shoe laps over this tongue.
    p.block((42, 56, 7), (66, 0, 37.5), MOSS, 1.2)
    for s in (-1, 1):
        for x in (-122, 46):
            p.screw(x, s * 32, low(x) + 3, 2.8)
    p.fit(scene, "lower", 0.127, (-35, 0, 43), (-95, 104, 32.1), initial, yaw=180, roll=-90)


def elbow(scene, initial):
    p = Part()
    a = np.arctan(GRADE) - np.pi / 2
    r = 52
    cx, cz = 81 - r * np.cos(a), low(81) + 0.4 - r * np.sin(a)

    def path(rad, rise, count=16):
        arc = [(cx + rad * np.cos(t), cz + rad * np.sin(t)) for t in np.linspace(a, 0, count + 1)]
        return [(66, low(66) + rise + 0.4), *arc, (cx + rad, 144)]

    for s in (-1, 1):
        for edge in (False, True):
            inside = path(39, 13) if edge else path(52, 0)
            outside = path(59, -7)
            for j in range(len(inside) - 1):
                quad = [inside[j], inside[j + 1], outside[j + 1], outside[j]]
                if edge:
                    p.hulls.append(prism(quad, 29 * s, 6))
                else:
                    p.hulls.append(hull([(x, s * y, z + BANK * y) for x, z in quad for y in (0, 26)]))
            surface = sweep(path(39, 13, 64) if edge else path(52, 0, 64), path(59, -7, 64), s, edge)
            p.boards.append((surface, OAK if edge else MAPLE, 0))
        # Pin carriers are wide enough to pass either side of the lower tray.
        side = [(31, 47), (113, 47), (113, 81), (67, 121), (39, 121), (31, 113)]
        p.timber(prism(side, s * 37.25, 4.5), OAK, 2)
        p.block((70, 4.5, 36), (67, 37.25 * s, 32), OAK, 1.5)
        p.block((31, 8, 51), (109.5, s * 35, 45), OAK, 1.4)
    p.block((28, 78, 9), (111, 0, 18.5), MOSS, 1.5)
    p.block((40, 62, 8), (89, 0, 47), MOSS, 1.2)
    p.block((20, 62, 40), (107, 0, 43), OAK, 2)
    # The lower jaw must pass underneath the green tongue.
    p.block((31, 48, 7), (85.5, 0, 22.5), MOSS, 1.2)
    p.timber(rod(48, 0, 112, 5.5, 80), MOSS, 0, 1)
    for s in (-1, 1):
        p.brass.append(rod(48, 39.7 * s, 112, 7.6, 0.74))
        p.screw(48, 40.3 * s, 112, 5.4)
        for x, z in ((100, 62), (49, 28), (95, 28)):
            p.screw(x, 39.5 * s, z, 2.8)
    p.fit(scene, "bend", 0.128, (85, 0, 83), (164, 65, 69.1), initial, yaw=-90)


def upper(scene, loose, sideways):
    p = Part()
    lane(p, True)
    for s in (-1, 1):
        # Two mouths open towards the return. The second lip catches below the pin.
        p.block((30, 10, 7), (44, s * 21, 97.5), OAK, 1)
        p.block((10, 10, 25), (34, s * 21, 109), OAK, 1)
        p.block((30, 10, 10), (44, s * 21, 122.5), OAK, 1)
        p.block((22, 9, 59), (-128, s * 26, 123.5), OAK, 1.5)
    p.block((22, 47, 8), (-128, 0, 98), MOSS, 1.6)
    for s in (-1, 1):
        p.screw(-128, 30.5 * s, 112, 3.0)
        for x in (-122, 44):
            p.screw(x, s * 32, high(x) + 3, 2.8)
    start = (-46, -203, 32.1 if sideways else 55.1)
    p.fit(scene, "upper", 0.139, (-46, 0, 149), start, loose, roll=-90 if sideways else 0)


def setup(label: str) -> Scene:
    initial = label == "initial"
    loose_return = initial or label == "cleat"
    if initial:
        scene = Scene(camera=None)
    elif label == "cleat":
        scene = Scene(camera=Camera((0.045, 0.456, 0.079), (0.026, -0.02, 0.046), fx=1200, fy=1200))
    elif label == "loaded":
        scene = Scene(camera=Camera((0.093, -0.96, 0.67), (0, -0.06, 0.093), fx=2640, fy=2640))
    else:
        scene = Scene(camera=Camera((-0.093, -0.665, 0.6), (-0.036, -0.125, 0.062), fx=1620, fy=1620))
    stand(scene)
    lower(scene, initial)
    elbow(scene, loose_return)
    upper(scene, label != "loaded", initial)
    for i in range(3):
        x = -112 + i * 40 / np.hypot(1, GRADE) if i < 2 else -112
        slope = GRADE if i < 2 else 0.41 - GRADE
        h = (low if i < 2 else high)(x) + 20 * np.hypot(np.hypot(1, slope), BANK)
        # Clear the left wrist camera housing when grasping beside the upright.
        pickup_x = -275 if i == 1 else -218
        pos = (pickup_x, 43 - i * 96, 20.05) if loose_return or (i == 2 and label != "loaded") else (x, Y, h)
        ball = finish([(tm.creation.icosphere(subdivisions=4, radius=20), HONEY, i)])
        # Each contact piece stays under Newton's 64-vertex convex limit.
        v = tm.creation.icosphere(subdivisions=2, radius=0.02).vertices
        shell = [hull(v[(v[:, 0] * a >= 0) & (v[:, 2] * b >= 0)]) for a in (-1, 1) for b in (-1, 1)]
        scene.mesh(
            f"egg{i + 1}",
            ball,
            xyz=np.asarray(pos) / 1000,
            mass=0.021,
            hulls=shell,
            friction=0.49,
            roughness=0.31,
            color=(1, 1, 1),
        )
    return scene
