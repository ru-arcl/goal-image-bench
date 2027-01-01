"""Rigid meshes expressed in the stable frames used by the two layouts."""
import json
from pathlib import Path

import numpy as np
import trimesh
from PIL import Image

from gib.sdk import Scene

ASSETS = Path(__file__).parent / "assets"


def setup(label: str) -> Scene:
    scene = Scene()
    for name, item in json.loads((ASSETS / "layout.json").read_text()).items():
        pose = item[label]
        key = item["mesh"]
        with np.load(ASSETS / f"{key}.npz") as data:
            hulls = [trimesh.convex.convex_hull(data[k]) for k in data if k.startswith("hull")]
            for i, surface in enumerate(item["surfaces"]):
                mesh = trimesh.Trimesh(
                    data[f"v{i}"], data[f"f{i}"], vertex_normals=data[f"n{i}"], process=False
                )
                if f"uv{i}" in data:
                    with Image.open(ASSETS / f"{key}_{i}.jpg") as img:
                        mesh.visual = trimesh.visual.TextureVisuals(uv=data[f"uv{i}"], image=img.convert("RGB"))
                if i:
                    scene.visual(name, mesh, **surface)
                else:
                    scene.mesh(name, mesh, xyz=pose[:3], xyzw=pose[3:], hulls=hulls,
                               mass=item["mass"], friction=item["friction"], **surface)
    return scene
