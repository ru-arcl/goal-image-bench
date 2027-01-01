"""Score fitted, released tools relative to the tray or drawer supporting them."""

import numpy as np
from scipy.spatial.transform import Rotation


def pose(row):
    return np.array(row[:3]) * 1000, Rotation.from_quat(row[3:])


def support(name):
    return "carrier" if name in ("level", "meter") else "drawer"


def local(poses, name, world=False):
    p, r = pose(poses[name])
    if world or name in ("drawer", "bolt"):
        return p, r
    q, s = pose(poses[support(name)])
    return s.inv().apply(p - q), s.inv() * r


def ramp(value, full, zero):
    return float(np.clip((zero - value) / (zero - full), 0.0, 1.0))


def touching(frame, a, b):
    return any(set(c["bodies"]) == {a, b} and c["normal_N"] > 0.01 for c in frame["contacts"])


def stable(frames, name, world=False):
    """Measure each tool relative to the pocket that travels with it."""
    p, r = local(frames[-1]["poses"], name, world)
    if frames[-1]["seconds"] - frames[0]["seconds"] < 0.365:
        return False
    for f in frames:
        q, s = local(f["poses"], name, world)
        if np.linalg.norm(p - q) > 1.25 or (r.inv() * s).magnitude() > np.deg2rad(1.2):
            return False
        for c in f["contacts"]:
            if name in c["bodies"] and any("_yam_" in b for b in c["bodies"]) and c["normal_N"] > 0.01:
                return False
    return True


def retention(frames, goals, name):
    """Measure both shoes in their guides and the thumb piece under the cabinet stop."""
    if not stable(frames, name):
        return 0.0
    p, r = local(frames[-1]["poses"], name)
    target, rot = local(goals["secured"], name)
    shoes = [(0, -79, 0), (0, 79, 0)]
    error = abs(p - target + r.apply(shoes) - rot.apply(shoes)).max(axis=0)
    if error[1] > 2.5 or error[2] > 2.5:
        return 0.0
    # Within 5.5 mm of the secured pose the full 12 mm thumb clears the stop at x = ±126.
    return ramp(error[0], 5.5, 19)


def engagement(frames, goals):
    """The tongue must sit across the front panel and stay in its cheek guide."""
    p, r = local(frames[-1]["poses"], "bolt")
    target, rot = local(goals["closed"], "bolt")
    ends = [(-37, 0, 0), (37, 0, 0)]
    error = abs(p - target + r.apply(ends) - rot.apply(ends)).max(axis=0)
    if error[1] > 3 or error[2] > 3 or not stable(frames, "bolt"):
        return 0.0
    # Across the rear edge of the tongue, measure overlap with the drawer
    # front relative to the panel's right edge and check the panel is behind it.
    q, s = pose(frames[-1]["poses"]["drawer"])
    x, y, z = s.inv().apply(p + r.apply((-37, 9, 0)) - q)
    if not (-145 < y < -132 and 20 < z < 42):
        return 0.0
    return ramp(x, 143, 158)


def tray_fit(frames, goals):
    """Check all four bottom corners of each foot against its matching socket."""
    last = frames[-1]
    on_drawer = touching(last, "carrier", "drawer")
    supported = on_drawer or any(
        touching(last, "carrier", base) for base in ("world", "cabinet", "rest_left", "rest_right")
    )
    resting = supported and stable(frames, "carrier", world=not on_drawer)
    p, r = local(last["poses"], "carrier")
    target, rot = local(goals["installed"], "carrier")
    angle = np.rad2deg((rot.inv() * r).magnitude())
    credit = 0.0
    feet = {}
    for side, x, half in (("left", -78, 11), ("right", 78, 21)):
        corners = [(x + dx, y, -4.5) for dx in (-half, half) for y in (-8, 8)]
        error = abs(p - target + r.apply(corners) - rot.apply(corners)).max(axis=0)
        planar = max(error[:2])
        # Both sockets have 4 mm of lateral clearance on each side. A foot
        # perched on the rim stands 4.5 mm above its seated height.
        near = ramp(planar, 4.5, 25) * ramp(angle, 5, 55) if on_drawer and resting else 0.0
        fit = near * ramp(planar, 4.5, 8) * ramp(error[2], 1.8, 4)
        credit += 0.01 * near + 0.04 * fit
        feet[side] = dict(fit=fit, error_mm=round(float(planar), 3), height_mm=round(float(error[2]), 3))
    return dict(credit=credit, resting=resting, feet=feet)


def score(record, goals):
    frames = [f for f in record if f["seconds"] >= record.last["seconds"] - 0.40001]
    final = record.last
    poses = final["poses"]
    p, r = pose(poses["drawer"])
    target, rot = pose(goals["closed"]["drawer"])
    dx, dy, dz = abs(p - target)
    on_rails = dx <= 2.5 and dz <= 1.5 and (rot.inv() * r).magnitude() < np.deg2rad(1.4)
    closure = ramp(dy, 4, 164) if on_rails and stable(frames, "drawer") else 0.0
    locked = engagement(frames, goals)
    bars = {name: retention(frames, goals, name) for name in ("bar_left", "bar_right")}
    tray = tray_fit(frames, goals)
    mounted = min(foot["fit"] for foot in tray["feet"].values())
    tools = {}
    # The tool's centre can slide along the cutout. The inner end must reach
    # under its brass lip before the bar or the cabinet secures the tool.
    ends = {
        "level": ((57, 0, 0), -17),
        "meter": ((-57, 0, 0), 17),
        "gauge": ((-34, -6, 0), 61),
        "square": ((126, 27, 0), 10),
    }
    for name, (tip, lip) in ends.items():
        q, s = local(poses, name)
        goal, desired = local(goals["secured"], name)
        start, _ = local(goals["loaded"], name)
        offset = np.clip(q[0], min(start[0], goal[0]), max(start[0], goal[0])) - goal[0]
        delta = q - goal - [offset, 0, 0]
        distance = np.linalg.norm(delta)
        angle = np.rad2deg((desired.inv() * s).magnitude())
        err = delta + s.apply(tip) - desired.apply(tip)
        planar = max(np.linalg.norm(delta[:2]), np.linalg.norm(err[:2]))
        depth = max(abs(delta[2]), abs(err[2]))
        overlap = np.sign(goal[0]) * (lip - (q + s.apply(tip))[0])
        base = support(name)
        resting = stable(frames, name) and touching(final, name, base)
        if base == "carrier":
            resting = resting and tray["resting"]
        near = ramp(distance, 9, 70) if resting else 0.0
        aligned = near * ramp(angle, 5, 55) * ramp(planar, 9, 38)
        lowered = aligned * ramp(depth, 1.8, 8) * ramp(planar, 8, 14) * ramp(angle, 5, 13)
        seated = lowered * ramp(-overlap, -2, 0)
        bar = bars["bar_left" if name in ("level", "square") else "bar_right"]
        # Rear instruments can be loaded and tucked under the keeper on the
        # bench. The drawer hardware can only secure them on the installed tray.
        mount = mounted if base == "carrier" else 1.0
        secured = 0.04 + mount * (0.04 * bar + closure * (0.03 + 0.02 * locked))
        credit = 0.04 * (near + aligned + lowered) + seated * secured
        tools[name] = dict(
            credit=credit,
            resting=resting,
            lip_overlap_mm=round(float(overlap), 3),
            error_mm=round(float(planar), 3),
            depth_mm=round(float(depth), 3),
            angle_deg=round(float(angle), 3),
        )
    return dict(
        progress=(tray["credit"] + sum(v["credit"] for v in tools.values())) / 1.10,
        tray=tray,
        drawer_remaining_mm=round(float(dy), 3),
        closure=closure,
        retainers=bars,
        lock=locked,
        tools=tools,
    )
