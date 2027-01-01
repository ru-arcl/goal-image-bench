"""The metrology drawer. All construction dimensions are millimetres."""

import numpy as np
import trimesh as tm
import workshop as ws
from scipy.spatial.transform import Rotation

from gib.sdk import Camera, Scene


def box(x, y, z, w, d, h):
    return tm.creation.box([w, d, h]).apply_translation((x, y, z))


def bodies(parts):
    return [m.apply_scale(0.001) for m in parts]


def setup(label: str) -> Scene:
    camera = {
        "initial": None,
        "open": Camera((0.055, -0.49, 0.55), (0.02, -0.122, 0.024), fx=1100, fy=1100),
        "installed": Camera((0.08, -0.32, 0.46), (0.023, -0.043, 0.024), fx=1240, fy=1240),
        "loaded": Camera((0, -0.18, 0.68), (0, -0.043, 0.022), fx=1915, fy=1915),
        "secured": Camera((-0.17, -0.44, 0.54), (0, -0.025, 0.036), fx=1680, fy=1680),
        "closed": Camera((0.05, -0.53, 0.37), (0.026, 0.035, 0.03), fx=1380, fy=1380),
    }[label]
    scene = Scene(camera=camera)
    dy = {"initial": 165, "closed": 165}.get(label, 0)
    cabinet = [
        box(0, 63, 4, 350, 384, 8),
        box(0, 150, 89, 350, 210, 30),
        box(0, 249, 41, 350, 12, 66),
        box(0, 225, 23, 280, 32, 30),
    ]
    tray = [
        box(0, -41, 9.5, 316, 164, 3),
        box(0, -128, 28, 316, 10, 40),
        box(0, 39, 32, 316, 8, 32),
        box(0, -156, 31, 104, 12, 15),
    ]
    for sign in (-1, 1):
        cabinet.extend(
            [
                box(sign * 170, 63, 15, 10, 384, 14),
                box(sign * 166.9, 63, 23, 16.2, 384, 5),
                box(sign * 166.9, 144, 49.75, 16.2, 198, 48.5),
                box(sign * 162, -127, 14, 6, 4, 12),
            ]
        )
        tray.extend(
            [
                box(sign * 154, -44, 21, 8, 158, 10),
                box(sign * 161, -40, 13, 6, 168, 8),
                box(sign * 41, -141.5, 31, 12, 17, 13),
            ]
        )
    # Each crossbar is captured in the same pair of channels on the drawer.
    # A stop underneath the cabinet catches a raised thumb piece left outboard.
    guides, stops = [], []
    for sign in (-1, 1):
        stops.append(box(sign * 142, 123, 67, 32, 156, 14))
        for rail, end, shoulder in ((-127, -131, -125), (38, 41, 36.5)):
            guides += [
                box(sign * 131, rail, 57, 54, 8 if rail > 0 else 12, 3),
                box(sign * 131, end, 51.75, 54, 4, 7.5),
                box(sign * 106, shoulder, 51.75, 4, 5 if rail > 0 else 8, 7.5),
                box(sign * 156.5, shoulder, 51.75, 3, 5 if rail > 0 else 8, 7.5),
            ]

    # The unequal sockets accept the tray in one direction. A continuous
    # 3 mm web below them keeps the drawer bottom closed.
    floor = [
        (-158, 158, -123, -7),
        (-158, 158, 17, 41),
        (-158, -93, -7, 17),
        (-63, 53, -7, 17),
        (103, 158, -7, 17),
    ]
    tray += [box((a + b) / 2, (c + d) / 2, 13.5, b - a, d - c, 5) for a, b, c, d in floor]

    # Trim the insert from the outside edges of each recess.
    felt = [
        (-150, -144, -123, 35),
        (144, 150, -123, 35),
        (-144, 144, 34, 35),
        (-144, 144, -123, -114),
        (-83, 27, -114, -60),
        (27, 44, -114, -24),
        (44, 144, -114, -109),
        (44, 144, -31, -24),
    ]
    tray += [box((a + b) / 2, (c + d) / 2, 21, b - a, d - c, 10) for a, b, c, d in felt]
    tray.append(box(-28, -42, 19.9, 110, 36, 7.8))
    # The blade bridge and the gauge lip stay fixed to the drawer.
    keepers = [
        box(16, -62, 30, 12, 4, 8),
        box(16, -29, 28.9, 12, 2, 10.2),
        box(16, -45, 36, 12, 38, 4),
        box(39, -76, 36, 10, 20, 20),
        box(47.5, -76, 48, 27, 20, 4),
    ]

    # The bolt rides through a slotted brass housing on the right cheek.
    # The outboard flange bottoms against the housing at one end of the
    # stroke and the end block at the other.
    cabinet.extend([box(217, 19, 15.5, 84, 42, 31), box(171, 19, 28.25, 8, 42, 5.5)])
    socket = [box(257, 19, 38, 5, 33, 14)]
    for side in (-1, 1):
        socket += [
            box(194, 19 + 12 * side, 37.5, 35, 4.6, 13),
            box(194, 19 + 10 * side, 46, 35, 8, 4),
        ]

    # The frame and innermost drawer bottom carry the mass, all runners are solid.
    def timber(part):
        x, y, z = part.center_mass
        w, d, h = part.extents
        return ws.block(x, y, z, w, d, h, 1.9, 0.85)

    case = [timber(m) for i, m in enumerate(cabinet) if i != 1]
    case.append(ws.block(0, 150, 88.5, 350, 210, 29, 4, 1.7))
    boards = [timber(tray[i]) for i in (1, 2, 4, 7)]
    boards.append(ws.block(0, -41, 9.5, 316, 164, 3, 1.2))
    keeper = ws.join([timber(m) for m in keepers])
    cap = ws.join([timber(m) for m in guides])
    catch = ws.join([timber(m) for m in stops])
    housing = ws.join([timber(m) for m in socket])
    scene.mesh(
        "cabinet",
        ws.texture(ws.join(case), "walnut"),
        mass=3,
        xyz=(0, 0, 0),
        fixed=True,
        hulls=bodies(cabinet + stops + socket),
        friction=0.09,
        color=(1, 1, 1),
        roughness=0.42,
    )
    scene.mesh(
        "drawer",
        ws.texture(ws.join(boards), "walnut"),
        mass=0.52,
        xyz=(0, 0.001 * dy, 0),
        hulls=bodies(tray + guides + keepers),
        friction=0.39,
        color=(1, 1, 1),
        roughness=0.37,
    )
    scene.visual("cabinet", catch, color=ws.BRASS[0], metallic=0.81, roughness=0.38)
    scene.visual("drawer", cap, color=ws.GUN[0], metallic=0.72, roughness=0.32)
    scene.visual("drawer", keeper, color=ws.BRASS[0], metallic=0.82, roughness=0.31)
    ws.fittings(scene, floor)
    scene.visual("cabinet", housing, color=ws.GUN[0], metallic=0.72, roughness=0.32)
    ws.driver_heads(scene, "cabinet", [(x, y, 48) for x in (181, 207) for y in (9, 29)], 2.1)
    bolt = [
        box(0, 0, 0, 74, 18, 12),
        box(40, 0, 0, 6, 28, 12),
        box(-15, 0, 10, 12, 8, 8),
        box(-15, 0, 23, 12, 20, 18),
    ]
    scene.mesh(
        "bolt",
        ws.join([timber(m) for m in bolt]),
        hulls=bodies(bolt),
        xyz=(0.175 if label in ("initial", "closed") else 0.211, 0.019, 0.037),
        mass=0.073,
        friction=0.29,
        color=ws.BRASS[0],
        roughness=0.33,
        metallic=0.85,
    )
    ws.surface(scene, "bolt", ws.GUN, *[ws.block(-15, y, 32, 9, 1, 0.5) for y in range(-7, 8, 3)])
    ws.driver_heads(scene, "bolt", [(40, y, 6.1) for y in (-9, 9)], 1.9, ws.GUN)
    for x in (-305, 305):
        rest = "rest_" + ("left" if x < 0 else "right")
        blocks = [box(0, 0, 5, 104, 92, 10)] + [box(i, 0, 33, 18, 82, 46) for i in (-37, 37)]
        scene.mesh(
            rest,
            ws.texture(ws.join([timber(m) for m in blocks]), "walnut"),
            mass=0.4,
            fixed=True,
            xyz=(x / 1000, 0.113, 0),
            hulls=bodies(blocks),
            color=(1, 1, 1),
            friction=0.65,
            roughness=0.46,
        )
        ws.driver_heads(scene, rest, [(sx, sy, 10) for sx in (-19, 19) for sy in (-36, 36)], 2.2)
        ws.surface(scene, rest, ws.BRASS, *[ws.block(sx, 0, 21, 18.4, 82.4, 2.2, 1.7) for sx in (-37, 37)])
    # A lift-out pair of pockets with a common handle above the keeper.
    # Local z=0 is the underside of the tray, with both feet below it.
    loose = label in ("initial", "open")
    base = [
        box(0, 0, 1.75, 260, 54, 3.5),
        box(-78, 0, -2.25, 22, 16, 4.5),
        box(78, 0, -2.25, 42, 16, 4.5),
    ]
    edges = [box(0, y, 6, 260, 1.8, 5) for y in (-26.1, 26.1)]
    handle = [
        box(0, 0, 16.0, 6, 24, 25),
        box(0, 0, 30.5, 34, 24, 4),
        box(0, 0, 42, 27, 14, 19),
    ]
    scene.mesh(
        "carrier",
        ws.join([timber(m) for m in base]),
        hulls=bodies([m.copy() for m in base + edges + handle]),
        xyz=(0, -0.262, 0.0045) if loose else (0, 0.001 * (dy + 5), 0.016),
        mass=0.096,
        friction=0.41,
        color=ws.GUN[0],
        roughness=0.35,
        metallic=0.73,
    )
    ws.surface(scene, "carrier", ws.BRASS, *[timber(m) for m in edges + handle])
    ws.surface(scene, "carrier", ("baize", 0.88, 0), ws.block(0, 0, 3.39, 258, 50.5, 0.4))
    ws.surface(scene, "carrier", ws.GUN, *[ws.block(x, 0, 51.55, 1, 10, 0.3) for x in range(-9, 10, 3)])
    # The wide and narrow fixing plates show the footprints of the feet below.
    ws.surface(
        scene, "carrier", ws.BRASS, ws.block(-78, 0, 3.55, 22, 16, 0.2), ws.block(78, 0, 3.55, 42, 16, 0.2)
    )
    ws.driver_heads(
        scene, "carrier", [(x, y, 3.6) for x in (-86, -70, 60, 96) for y in (-4, 4)], 1.55, ws.GUN
    )
    for name, sign in (("bar_left", -1), ("bar_right", 1)):
        # Leave 0.5 mm of running clearance to each stop in the photographed layouts.
        x = 148.5 if label in ("open", "installed", "loaded") else 114.5
        bar = box(0, 0, 0, 12, 166, 6)
        thumb = box(0, 0, 11, 12, 20, 16)
        pads = [box(0, 50, -5, 12, 26, 4), box(0, -25, -5, 12, 32, 4)]
        # The outer heel on each pad drives a tool underneath its end keeper.
        heels = [box(sign * 10, y, 0, 8, 24, 6) for y in (50, -25)]
        feet = [box(sign * 11.5, y, -13, 5, 24, 20) for y in (50, -25)]
        scene.mesh(
            name,
            ws.join([timber(m) for m in [bar, thumb] + heels]),
            hulls=bodies([bar, thumb] + pads + heels + feet),
            xyz=(sign * x / 1000, (dy - 45) / 1000, 0.051),
            mass=0.065,
            friction=0.35,
            color=ws.BRASS[0],
            roughness=0.33,
            metallic=0.85,
        )
        # The pad overlaps each tool so it cannot rise above the pocket lip in transport.
        ws.surface(scene, name, ws.RUBBER, *[timber(m) for m in pads + feet])
        ws.surface(scene, name, ws.GUN, *[ws.block(0, y, 19, 9, 1, 0.5) for y in range(-7, 8, 3)])

    # name, stock centre on felt, stock dimensions, mass, scattered pose
    for name, target, size, mass, (x, y, yaw, roll, pitch) in (
        ("level", (-66, 5), (114, 40, 20), 0.068, (-305, 113, 0, 180, 0)),
        ("meter", (66, 5), (114, 46, 22), 0.087, (305, 113, 0, 180, 0)),
        ("square", (-107, -69), (32, 78, 20), 0.065, (-243.7, -183.74, -20, 0, 175.84)),
        ("gauge", (89, -70), (68, 66, 26), 0.094, (364, -157, -24, 180, 0)),
    ):
        parts = [box(0, 0, 0, *size)]
        if name == "square":
            parts.append(box(71, 27, 0, 110, 24, 4))
        rot = Rotation.identity()
        xyz = [target[0], target[1] + dy, (19.5 if name in ("level", "meter") else 16) + size[2] / 2]
        if label == "loaded":
            xyz[0] += 14 * np.sign(xyz[0])
        if label in ("initial", "open", "installed"):
            rot = Rotation.from_euler("ZYX", [yaw, pitch, roll], degrees=True)
            # The stock is thicker than the blade. Rest both the edge of
            # the stock and the far end of the blade on the bench.
            height = 11.14 if name == "square" else size[2] / 2
            xyz = [x, y, (56 if y > 0 else 0) + height]
        if name == "level":
            main = [ws.block(0, 0, -1, 102, 40, 18, 1.1, 0.6)]
            mat = ws.BLUE
        elif name == "square":
            main = [ws.block(0, 0, 0, 26, 78, 15.6, 1.5), ws.block(69.5, 27, 0, 113, 24, 4, 0.62)]
            mat = ws.STEEL
        else:
            recess = 2 if name == "gauge" else 0
            main = [ws.block(0, 0, -1 + recess / 2, *size[:2], size[2] - 2 - recess, 5, 1.2)]
            mat = ws.RUBBER
        color, rough, metal = mat
        scene.mesh(
            name,
            ws.join(main),
            mass=mass,
            xyz=0.001 * np.array(xyz),
            xyzw=rot.as_quat(),
            hulls=bodies(parts),
            friction=0.96,
            color=color,
            roughness=rough,
            metallic=metal,
        )
        getattr(ws, name)(scene)
    return scene
