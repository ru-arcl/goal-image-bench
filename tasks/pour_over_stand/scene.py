from pathlib import Path

import numpy as np
import trimesh
from PIL import Image
from scipy.spatial.transform import Rotation

from gib.sdk import Camera, Scene

ASSETS = Path(__file__).parent / "assets"

CAMERAS = {
    "initial": None,
    "assembled": Camera((-0.056, -0.714, 0.36), (0, 0, 0.114), fx=1785, fy=1785),
    "joinery": Camera((0.276, 0.715, 0.39), (0.028, 0, 0.11), fx=1770, fy=1770),
}
INITIAL = {
    "base": (0, 0, 0),
    "post": (210, -30, 45, -90, 0, 0),
    "shelf": (-270, 10, 22, 0, 180, 90),
    "key": (192, -128, 0, 0, 0, -90),
    "dripper": (-171, 133, 24, 0, 0, 52),
    "server": (-103, -148, 0, 0, 0, 108),
}
ASSEMBLED = {
    "base": (0, 0, 0),
    "post": (80, 0, 23),
    "shelf": (-32, 0, 146),
    "key": (104, 0, 168),
    "dripper": (-32, 0, 168, 0, 0, 52),
    "server": (-32, 0, 23),
}
MASSES = dict(base=0.45, post=0.39, shelf=0.175, key=0.064, dripper=0.205, server=0.195)
FINISH = {
    "base": dict(color=(1, 1, 1), roughness=0.39),
    "shelf": dict(color=(1, 1, 1), roughness=0.38),
    "post": dict(color=(1, 1, 1), roughness=0.42),
    "key": dict(color=(1, 1, 1), roughness=0.34),
    "dripper": dict(color=(0.97, 0.93, 0.84), roughness=0.17),
    "server": dict(glass_ior=1.47, roughness=0.035),
    "band": dict(roughness=0.43),
    "pegs": dict(roughness=0.4),
    "inlay": dict(color=(0.92, 0.72, 0.41), metallic=0.93, roughness=0.31),
}
LAYERS = dict(base="inlay", post="pegs", server="band")


def end_grain(scene, name, body):
    # Cut faces are normal to the stock. Use a separate texture for growth rings.
    axis = 2 if name == "post" else 0
    cap = np.abs(body.face_normals[:, axis]) > 0.99999
    if name == "post":
        cap &= body.face_normals[:, 2] > 0
    faces = body.triangles[cap]
    normals = body.face_normals[cap]
    v = (faces + 0.000045 * normals[:, None, :]).reshape(-1, 3)
    layer = trimesh.Trimesh(v, np.arange(len(v)).reshape(-1, 3), process=False)
    section = np.delete(v, axis, axis=1)
    u, w = section.T / 0.16 + 0.5
    panel = {"post": 1, "key": 2}.get(name, 0)
    uv = np.c_[(panel + u) / 3, w]
    with Image.open(ASSETS / "end.jpg") as image:
        layer.visual = trimesh.visual.TextureVisuals(uv=uv, image=image.convert("RGB"))
    scene.visual(name, layer, roughness=0.45)


def finish(scene):
    # Two underglaze lines just below the rolled lip.
    for z, h in ((50, 1.75), (53, 0.55)):
        band = trimesh.creation.annulus(0.04396, 0.04409, height=h * 0.001, sections=144)
        band.apply_translation((0, 0, z * 0.001))
        scene.visual("dripper", band, color=(0.15, 0.38, 0.36), roughness=0.22)

    # Fired enamel graduations from 100 to 400 mL, at 50 mL intervals.
    ticks = []
    for i, z in enumerate((16.5, 22, 27.58, 33.53, 40.08, 47.6, 56.83)):
        h = 0.48 if i % 2 else 0.85
        width = 0.155 if i % 2 else 0.28
        bottom, top = z - h / 2, z + h / 2
        r, s = np.interp([bottom, top], [15, 20, 25, 33, 42, 55, 63], [56, 56, 55.3, 53, 49, 42, 37.8])
        rim = np.array([(r, bottom), (r + 0.12, bottom), (s + 0.12, top), (s, top), (r, bottom)])
        tick = trimesh.creation.revolve(rim * 0.001, angle=width, sections=16)
        tick.apply_transform(trimesh.transformations.rotation_matrix(-1.37, [0, 0, 1]))
        ticks.append(tick)
    scene.visual("server", trimesh.util.concatenate(ticks), color=(0.95, 0.92, 0.85), roughness=0.58)


def setup(label: str) -> Scene:
    scene = Scene(camera=CAMERAS[label])
    layout = INITIAL if label == "initial" else ASSEMBLED
    for name, pose in layout.items():
        rot = Rotation.from_euler("xyz", pose[3:] or [0, 0, 0], degrees=True)
        with np.load(ASSETS / f"{name}.npz") as asset:

            def mesh(part):
                v = asset[f"{part}v"]
                m = trimesh.Trimesh(v * 0.001, asset[f"{part}f"], process=False)
                if part in ("post", "shelf", "base", "key", "band", "pegs"):
                    x, y, z = v.T
                    if part in ("post", "pegs"):
                        # The dowels meet the post flush, with a sharp circular edge.
                        ends = abs(y) >= 44.999
                        normals = m.vertex_normals.copy()
                        normals[ends] = 0
                        normals[ends, 1] = np.sign(y[ends])
                        m.vertex_normals = normals
                    u, w = (
                        (z - 95, x + 0.71 * y) if part == "post" else (x + 0.33 * y - 0.4 * z, y + 0.62 * z)
                    )
                    uv = np.c_[u, w] / 330 + 0.5
                    image = Image.open(ASSETS / f"{part}.jpg").convert("RGB")
                    m.visual = trimesh.visual.TextureVisuals(uv=uv, image=image)
                return m

            body = mesh(name)
            scene.mesh(
                name,
                body,
                xyz=np.array(pose[:3]) * 0.001,
                xyzw=rot.as_quat(),
                mass=MASSES[name],
                hulls=[mesh(i) for i in range(int(asset["count"]))],
                friction=0.85 if name == "base" else 0.55,
                **FINISH[name],
            )
            if name in ("post", "key", "base", "shelf"):
                end_grain(scene, name, body)
            if layer := LAYERS.get(name):
                scene.visual(name, mesh(layer), **FINISH[layer])
    finish(scene)
    return scene
