"""Parametric cut stock, die-cast housings and finishes. Coordinates in mm."""

from functools import lru_cache

import numpy as np
import trimesh as tm
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter

OIL = ((0.16, 0.06, 0.02), 0.4, 0)
BRASS = ((0.79, 0.45, 0.13), 0.32, 0.87)
CHROME = ((0.61, 0.65, 0.68), 0.26, 0.91)
GUN = ((0.09, 0.105, 0.12), 0.31, 0.77)
RUBBER = ((0.02, 0.024, 0.027), 0.68, 0.01)
PITCH = ((0.004, 0.005, 0.006), 0.62, 0.02)
STEEL = ((0.40, 0.44, 0.47), 0.36, 0.66)
IVORY = ((0.74, 0.7, 0.61), 0.44, 0.13)
GOLD = ((0.98, 0.48, 0.021), 0.39, 0.1)
OXIDE = ((0.7, 0.064, 0.018), 0.36, 0.05)
BLUE = ((0.018, 0.25, 0.47), 0.4, 0.36)


def block(x, y, z, w, d, h, r=1, b=0.4):
    """Rounded rectangle with an edge break on the two cut faces."""
    r = min(r, w * 0.5 - 0.001, d * 0.5 - 0.001)
    b = min(b, r * 0.94, h * 0.49)
    n = 6
    ca = np.arange(4)[:, None] * np.pi / 2
    a = (ca + np.linspace(0, np.pi / 2, n)).ravel()
    norm = np.c_[np.cos(a), np.sin(a)]
    core = np.sign(np.round(np.c_[np.cos(ca + 0.78), np.sin(ca + 0.78)], 2))
    corners = np.repeat(core * [w * 0.5 - r, d * 0.5 - r], n, axis=0)
    verts, faces = [], []
    m = len(norm)
    for i, (dr, dz) in enumerate(
        (
            (b, -h / 2),
            (0.25 * b, -h / 2 + b * 0.25),
            (0, -h / 2 + b),
            (0, h / 2 - b),
            (0.25 * b, h / 2 - b * 0.25),
            (b, h / 2),
        )
    ):
        verts.extend(np.c_[corners + norm * (r - dr), np.full(m, dz)])
        if i:
            for j in range(m):
                k = (i - 1) * m + j
                v = (i - 1) * m + (j + 1) % m
                faces.extend(((k, v, v + m), (v + m, k + m, k)))
    for i in range(1, m - 1):
        faces.extend(((0, i + 1, i), (5 * m, 5 * m + i, 5 * m + i + 1)))
    return tm.Trimesh(vertices=np.array(verts) + [x, y, z], faces=faces, process=False)


def cyl(x, y, z, r, h, axis="z"):
    m = tm.creation.cylinder(r, h, sections=40)
    if axis != "z":
        m.apply_transform(
            tm.transformations.rotation_matrix(np.pi / 2, [1, 0, 0] if axis == "y" else [0, 1, 0])
        )
    return m.apply_translation((x, y, z))


def join(parts):
    return tm.util.concatenate(parts).apply_scale(0.001)


@lru_cache(None)
def finish(name):
    rng = np.random.default_rng(8253)
    y, x = np.mgrid[0:512, 0:768]

    def noise(a, b):
        field = gaussian_filter(rng.normal(size=x.shape), (a, b), mode="wrap")
        return field / field.std()

    if name == "walnut":
        wave = y + 12 * np.sin(x / 102 + y / 47) + 9 * noise(56, 60)
        grain = np.sin(wave * 1.2) + 0.5 * np.cos(wave * 3.3)
        tone = 1 + 0.076 * grain + 0.105 * noise(2.5, 46) + 0.09 * noise(0.6, 11) + 0.05 * noise(0.3, 0.3)
        rgb = tone[..., None] * (131, 73, 41)
    elif name == "baize":
        tone = 1 + 0.086 * noise(0.24, 0.24) + 0.033 * noise(4, 4)
        rgb = tone[..., None] * (37, 83, 77)
    else:
        tone = 1 + 0.1 * noise(0, 24) + 0.04 * noise(0.1, 0.1)
        rgb = tone[..., None] * (166, 171, 174)
    return Image.fromarray(np.clip(rgb, 0, 255).astype("uint8"))


def texture(m, name):
    x, y, z = m.vertices.T * 1000
    m.visual = tm.visual.TextureVisuals(
        uv=np.c_[0.5 + x / 420 + 0.1 * y / 300, 0.5 - (y - 55 + z * 1.21) / 620], image=finish(name)
    )
    return m


def surface(scene, name, mat, *parts):
    color, roughness, metallic = mat
    mesh = join(parts)
    if isinstance(color, str):
        texture(mesh, color)
        color = (1, 1, 1)
    scene.visual(name, mesh, color=color, roughness=roughness, metallic=metallic)


def marking(scene, name, x, y, z, w, d, text, base, ink, size, rough=0.45, metal=0):
    """Pad-printed or engraved face."""
    scale = 12
    img = Image.new("RGB", (round(w * scale), round(d * scale)), base)
    draw = ImageDraw.Draw(img)
    font = ImageFont.load_default(round(size * scale))
    draw.text((img.width / 2, img.height / 2), text, font=font, fill=ink, anchor="mm")
    points = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1]])
    mesh = tm.Trimesh(
        vertices=0.001 * np.c_[points * [w / 2, d / 2] + [x, y], np.full(4, z)],
        faces=[[0, 1, 2], [0, 2, 3]],
        process=False,
    )
    if z < 0:
        mesh.apply_transform(
            tm.transformations.rotation_matrix(np.pi, (1, 0, 0), point=0.001 * np.array([x, y, z]))
        )
    mesh.visual = tm.visual.TextureVisuals(uv=0.5 + points * [0.499, -0.499], image=img)
    scene.visual(name, mesh, roughness=rough, metallic=metal)


def driver_heads(scene, name, centres, r, material=BRASS):
    heads, slots = [], []
    for i, (x, y, z) in enumerate(centres):
        heads.append(cyl(x, y, z, r, 0.46))
        slit = tm.creation.box((r * 1.45, r * 0.21, 0.12))
        slit.apply_transform(tm.transformations.rotation_matrix(0.65 + i * 1.7, [0, 0, 1]))
        slots.append(slit.apply_translation((x, y, z + 0.23)))
    surface(scene, name, material, *heads)
    surface(scene, name, PITCH, *slots)


def level(scene):
    # Extrusion, two ground running edges, protective end plugs.
    name = "level"
    surface(scene, name, STEEL, *[block(0, y, -10, 102, 3, 0.36) for y in (-18, 18)])
    surface(scene, name, GUN, block(0, 0, -10.1, 73, 20, 0.44, 2))
    surface(scene, name, IVORY, *[block(x, 0, -10.38, 1.2, 13, 0.22) for x in (-32, 32)])
    marking(scene, name, 0, 0, -10.45, 58, 15, "LEVEL  /  114", "#363e43", "#e1e7e4", 7)
    for i in (-1, 1):
        surface(scene, name, CHROME, cyl(i * 44, 0, -10.04, 3.3, 0.44))
        surface(scene, name, GUN, block(i * 44, 0, -10.31, 4.9, 0.81, 0.2))
    surface(scene, name, STEEL, *[block(0, s * 18.7, 8.93, 104, 2.5, 2.1, 0.55) for s in (-1, 1)])
    surface(scene, name, RUBBER, *[block(s * 54, 0, 0, 6, 39.8, 19.95, 3, 0.85) for s in (-1, 1)])
    surface(scene, name, BLUE, block(0, 0, 8.41, 101.9, 34.9, 1.12, 2))
    surface(
        scene,
        name,
        PITCH,
        *[cyl(s * 36, 0, 8.97, 14.5, 1.6) for s in (-1, 1)],
        block(0, 0, 9.22, 37, 16, 1.05, 6),
    )
    surface(scene, name, CHROME, *[cyl(s * 36, 0, 9.7, 13.2, 0.4) for s in (-1, 1)])
    surface(scene, name, GUN, *[cyl(s * 36, 0, 9.92, 12.2, 0.22) for s in (-1, 1)])
    vials, rings, bubbles = [], [], []
    for x, span, ang in [(-36, 22, 90), (0, 32, 0), (36, 22, 45)]:
        t = tm.transformations.rotation_matrix(np.deg2rad(ang), [0, 0, 1])
        t[:3, 3] = [x, 0, 8.13]
        vials.append(block(0, 0, 0, span, 8.5, 4.3, 3.8, 1.7).apply_transform(t))
        for i in (-4, 4):
            rings.append(block(i, 0, 0.04, 0.62, 8.55, 4.32, 0.23, 0.1).apply_transform(t))
        bubbles.append(block(0, 0, 2.13, 6.2, 5.4, 0.31, 2.6, 0.15).apply_transform(t))
    surface(scene, name, ((0.5, 0.85, 0.027), 0.14, 0.10), *vials)
    surface(scene, name, GUN, *rings)
    surface(scene, name, ((0.93, 1, 0.68), 0.19, 0), *bubbles)
    driver_heads(scene, name, [(i * 48, j * 13, 9) for i in (-1, 1) for j in (-1, 1)], 1.38, CHROME)
    marking(scene, name, 0, -12.8, 9.03, 27, 5.6, "0.5 mm/m", "#144667", "#f0f2eb", 3.7)


def meter(scene):
    name = "meter"
    surface(
        scene,
        name,
        GOLD,
        block(0, 0, 9, 104, 43, 3.15, 6, 0.83),
        *[block(i, j * 22.92, 0, 14, 0.39, 14, 0.15, 0.08) for i in (-32, 32) for j in (-1, 1)],
    )
    surface(
        scene,
        name,
        RUBBER,
        block(0, 0, 10, 95, 37, 1.5, 5),
        *[block(i, 0, 0, 6, 45.9, 22, 2, 0.83) for i in (-54, 54)],
    )
    surface(scene, name, GUN, block(21, 0, 10.57, 46, 34, 0.81, 3))
    marking(scene, name, 21, 0, 11.02, 42, 29, "3.782 m", "#1b2528", "#ecf2ce", 8.3, 0.18, 0.1)
    marking(scene, name, 21, 8.9, 11.11, 41, 5, "DIST    /    M    III", "#1b2528", "#ffb34c", 3.2)
    marking(scene, name, 21, -9, 11.1, 40, 4.3, "± 1.5 mm    /    40 m", "#1b2528", "#a6d2cd", 2.8)
    surface(scene, name, OXIDE, cyl(-15, 0, 10.81, 8, 0.87))
    surface(scene, name, IVORY, block(-15, 0, 11.27, 1, 9, 0.16, 0.3), block(-15, 0, 11.27, 9, 1, 0.16, 0.3))
    surface(scene, name, GUN, *[block(-34, y, 10.89, 13, 8, 0.68, 2) for y in (-11, 0, 11)])
    for y, s in [(-11, "OFF"), (0, "-"), (11, "+")]:
        marking(scene, name, -34, y, 11.26, 10, 5.5, s, "#333d41", "#dddddc", 3 if y < 0 else 4.8)
    surface(scene, name, PITCH, block(-19, 0, -11, 54, 36, 0.44, 3))
    surface(scene, name, GUN, block(-19, 0, -11.28, 51, 33, 0.36, 2))
    surface(scene, name, RUBBER, *[block(x, 0, -11.53, 1.7, 14, 0.18, 0.59) for x in (-37, -33, -29)])
    surface(scene, name, STEEL, *[cyl(43, s, -11, 1.8, 0.43) for s in (-14, 14)])
    surface(scene, name, GOLD, block(26, 0, -11.1, 22, 30, 0.23, 3))
    surface(
        scene, name, RUBBER, *[block(26, y, -11.24, 14, 0.95, 0.2, 0.32, 0.07) for y in (-8, -5, -2, 1, 4, 7)]
    )
    marking(scene, name, -11, 0, -11.55, 30, 19, "L  40 m", "#23292c", "#ffb44f", 6.2)
    # Optics on the measuring end.
    surface(scene, name, STEEL, cyl(57, -6, 1, 6.2, 0.48, "x"))
    surface(scene, name, PITCH, cyl(57.23, -6, 1, 5.4, 0.32, "x"), cyl(57, 7, 1, 3.4, 0.46, "x"))
    surface(scene, name, ((0.23, 0.014, 0.009), 0.13, 0.58), cyl(57.23, 7, 1, 2.5, 0.29, "x"))
    for i in (-1, 1):
        surface(scene, name, GUN, *[block(x, i * 22.77, 0, 1.1, 0.5, 9, 0.2, 0.1) for x in range(-15, 16, 4)])


def square(scene):
    name = "square"
    surface(
        scene, name, ("walnut", 0.38, 0), *[block(0, 0, s * 8.89, 26, 77.8, 2.25, 2, 0.41) for s in (-1, 1)]
    )
    surface(scene, name, BRASS, *[block(s * 14.5, 0, 0, 3, 77.97, 20, 0.4, 0.37) for s in (-1, 1)])
    for metal, r, h in [(BRASS, 3.7, 10.08), (GUN, 2.48, 10.19), (BRASS, 1.85, 10.31)]:
        surface(scene, name, metal, *[cyl(0, y, h, r, 0.20) for y in (-29, -4, 22)])
    # Brushed steel with a single etched rule along each face of the blade.
    scale = 15
    rng = np.random.default_rng(2914)
    base = rng.normal(192, 6, (24 * scale, 1)) + rng.normal(0, 2, (24 * scale, 110 * scale))
    ink = (23, 29, 31)
    img = Image.fromarray(np.clip(base, 0, 255).astype("uint8")).convert("RGB")
    draw = ImageDraw.Draw(img)
    for i in range(1, 110):
        height = 7.4 if i % 10 == 0 else 5 if i % 5 == 0 else 3.1
        draw.line([i * scale, 0, i * scale, height * scale], ink, width=4)
        draw.line([i * scale, img.height, i * scale, img.height - height * 0.55 * scale], ink, width=3)
        if i % 10 == 0:
            draw.text(
                (i * scale, 10.45 * scale),
                str(i // 10),
                font=ImageFont.load_default(58),
                fill=ink,
                anchor="mm",
            )
    draw.text(
        (55 * scale, 16.2 * scale),
        "H A R D E N E D    /    mm",
        font=ImageFont.load_default(41),
        fill=ink,
        anchor="mm",
    )
    corners = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1]])
    for sign in (-1, 1):
        verts = np.c_[corners * [54.6, 11.6] + [71, 27], np.full(4, 2.03 * sign)]
        blade = tm.Trimesh(
            vertices=verts * 0.001, faces=np.array([[0, 1, 2], [0, 2, 3]])[:, ::sign], process=False
        )
        blade.visual = tm.visual.TextureVisuals(uv=0.5 + corners * [0.499, -0.499 * sign], image=img)
        scene.visual(name, blade, roughness=0.41, metallic=0.42)


def gauge(scene):
    name = "gauge"
    surface(scene, name, OXIDE, block(0, 1, -11, 65, 60, 0.52, 6))
    surface(scene, name, GUN, block(0, 1, -11.28, 57, 54, 0.35, 5))
    surface(scene, name, PITCH, block(0, -6, -11.5, 45, 28, 0.3, 3))
    surface(scene, name, RUBBER, block(0, -6, -11.68, 42, 25, 0.25, 3))
    surface(scene, name, STEEL, *[block(x, -6, -11.94, 1, 12, 0.28) for x in (-16, -13, -10)])
    marking(scene, name, 0, 17, -11.61, 46, 12, "ANGLE / 90", "#383f43", "#e8ecea", 6.8)
    marking(scene, name, 5, -6, -11.92, 24, 9, "2 × AAA", "#28292b", "#d2cdc6", 4)
    surface(scene, name, CHROME, *[cyl(x, y, -11.42, 1.8, 0.43) for x in (-24, 24) for y in (-21, 21)])
    surface(scene, name, OXIDE, block(0, 0, 10.22, 67, 64, 4.7, 6, 0.71))
    surface(scene, name, GUN, block(0, 0, 12.1, 60, 58, 1.69, 4))
    surface(scene, name, PITCH, block(0, 7.25, 12.72, 53, 29, 0.72, 4))
    surface(scene, name, CHROME, block(0, -31.47, -0.2, 65, 3.05, 25.6, 0.8, 0.37))
    marking(scene, name, 0, 7.25, 13.15, 49, 23, "0.00°", "#adc6ab", "#15211b", 16, 0.22)
    marking(scene, name, 0, 25.1, 13.01, 36, 5, "D I G I T A L   /   9 0", "#363d3f", "#cfcac3", 3.2)
    for x, s, bg, mat in [
        (-15, "ON", "#ac3920", OXIDE),
        (0, "HOLD", "#171a1c", RUBBER),
        (15, "ZERO", "#171a1c", RUBBER),
    ]:
        surface(scene, name, mat, block(x, -18, 12.89, 13.5, 12, 0.84, 3))
        marking(scene, name, x, -18, 13.38, 11, 7, s, bg, "#f2eee4", 3)
    driver_heads(scene, name, [(i * 26, j * 25, 13.02) for i in (-1, 1) for j in (-1, 1)], 1.24, CHROME)


def liner():
    """Die-cut baize with a stepped slot for the square."""
    from scipy.spatial import Delaunay

    def round_path(outline, r):
        contour = []
        p = np.array(outline, float)
        for a, b, c in zip(np.roll(p, 1, 0), p, np.roll(p, -1, 0)):
            u, v = np.sign(a - b), np.sign(c - b)
            for t in np.linspace(0, np.pi / 2, 8):
                contour.append(b + r * (u + v) - r * (u * np.sin(t) + v * np.cos(t)))
        return np.vstack(
            [
                np.linspace(a, b, num=max(1, round(np.linalg.norm(a - b) / 5)), endpoint=False)
                for a, b in zip(contour, np.roll(contour, -1, 0))
            ]
        )

    def recess(a, b, c, d, r):
        return round_path([(a, c), (b, c), (b, d), (a, d)], r)

    holes = [
        recess(-144, 144, -24, 34, 3),
        recess(44, 144, -109, -31, 10),
        round_path([(-144, -114), (-83, -114), (-83, -60), (27, -60), (27, -24), (-144, -24)], 4),
    ]
    points = np.vstack([np.array([[-150, -123], [150, -123], [150, 35], [-150, 35]]), *holes])
    faces = Delaunay(points).simplices
    x, y = points[faces].mean(axis=1).T
    mask = np.ones(len(faces), bool)
    for contour in holes:
        crossings = np.zeros(len(faces), int)
        for (x1, y1), (x2, y2) in zip(contour, np.roll(contour, 1, 0)):
            if abs(y2 - y1) > 1.0e-8:
                crossings += ((y1 > y) != (y2 > y)) & (x < x1 + (x2 - x1) * (y - y1) / (y2 - y1))
        mask &= crossings % 2 == 0
    foam = tm.creation.extrude_triangulation(points, faces[mask], 10).apply_translation((0, 0, 16))

    def area(p):
        return 0.5 * np.sum(p[:, 0] * np.roll(p[:, 1], -1) - p[:, 1] * np.roll(p[:, 0], -1))

    expected = 300 * 158 - sum(area(r) for r in holes)
    if abs(foam.volume / 10 - expected) > 0.01:
        raise ValueError(f"Uncut insert {foam.volume / 10} vs {expected}")
    foam.unmerge_vertices()
    return foam


def fittings(scene, floor):
    c, t = "cabinet", "drawer"
    # Green skiver over a walnut plinth, brass wear strips and slotted fixing heads.
    surface(scene, c, ("baize", 0.89, 0), block(0, 150, 103.57, 316, 175, 1, 6, 0.29))
    surface(
        scene,
        c,
        BRASS,
        *[block(x, 150, 104.12, 1.1, 154, 0.18, 0.37, 0.08) for x in (-148, 148)],
        *[block(0, y, 104.12, 297, 1.1, 0.18, 0.33, 0.07) for y in (73, 227)],
        *[block(0, y, 104.12, 287, 0.48, 0.17, 0.23, 0.07) for y in (78, 222)],
        *[block(x, 150, 104.12, 0.48, 144, 0.17, 0.23, 0.07) for x in (-143, 143)],
        *[block(x, 63, 25.55, 9, 374, 0.23, 0.7, 0.11) for x in (-167, 167)],
    )
    surface(
        scene, c, ("brushed", 0.29, 0.72), *[block(x, -42, 8, 7.3, 166, 0.14, 0.6, 0.06) for x in (-135, 135)]
    )
    surface(scene, c, BRASS, block(0, 150, 104.36, 93, 28, 1.09, 3))
    marking(scene, c, 0, 150, 104.96, 87, 22, "M E T R O L O G Y", "#b78445", "#2c2018", 8.6, 0.35, 0.76)
    driver_heads(scene, c, [(-43, 150, 104.94), (43, 150, 104.94)], 1.61, GUN)
    driver_heads(scene, c, [(x, y, 104.04) for x in (-165, 165) for y in (56, 244)], 3.28)
    driver_heads(scene, c, [(x, y, 25.68) for x in (-167, 167) for y in (-118, 29)], 2.35, GUN)
    surface(scene, c, BRASS, block(0, 45.19, 80.6, 345, 0.72, 1.57, 0.29, 0.12))
    # Shadow relief below the upper bead.
    surface(scene, c, GUN, block(0, 45.17, 78.68, 345, 0.65, 0.83, 0.3, 0.19))
    surface(
        scene,
        t,
        ((0.043, 0.105, 0.097), 0.89, 0),
        *[block((a + b) / 2, (u + v) / 2, 13.5, b - a, v - u, 5, 0.28, 0.12) for a, b, u, v in floor],
    )
    # Brass inlay outlines the unequal locating sockets in the drawer.
    for x, w in [(-78, 30), (78, 50)]:
        surface(
            scene,
            t,
            BRASS,
            *[block(x, y, 16.01, w + 2, 1, 0.2) for y in (-7.5, 17.5)],
            *[block(x + i * (w + 1) / 2, 5, 16.01, 1, 24, 0.2) for i in (-1, 1)],
        )
    surface(scene, t, ("baize", 0.91, 0), liner())
    surface(scene, t, ((0.043, 0.105, 0.097), 0.89, 0), block(-28, -42, 19.9, 110, 36, 7.8, 1.1))
    surface(scene, t, ("brushed", 0.29, 0.73), *[block(x, -40, 13, 6, 168, 8, 0.85) for x in (-161, 161)])
    surface(scene, t, BRASS, *[block(0, -133.1, j, 301, 0.48, 0.94, 0.23, 0.06) for j in (13, 43)])
    driver_heads(
        scene,
        t,
        [(16, -60, 38), (16, -27, 38), (39, -81, 50), (39, -71, 50)],
        1.8,
        GUN,
    )
    # Brass bridge pull with a fluted centre bar.
    surface(
        scene,
        t,
        BRASS,
        block(0, -156, 31, 104, 12, 15, 3.8, 1.4),
        *[cyl(x, -141.5, 31, 6.3, 17, "y") for x in (-41, 41)],
        *[cyl(x, -134.8, 31, 11, 3.6, "y") for x in (-41, 41)],
    )
    surface(scene, t, GUN, *[cyl(x, -136.65, 31, 8, 1.03, "y") for x in (-41, 41)])
    surface(scene, t, GUN, *[block(x, -156, 38.51, 0.74, 9, 0.19, 0.25, 0.09) for x in range(-28, 29, 3)])
    driver_heads(scene, t, [(x, -156, 38.55) for x in (-41, 41)], 2.7, CHROME)
    driver_heads(scene, t, [(x, y, 58.5) for y in (-127, 37) for x in (-155, -107, 107, 155)], 1.6)
