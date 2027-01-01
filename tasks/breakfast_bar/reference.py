"""Open-loop Franka waypoints. Positions and total jaw widths below are in mm."""


def move(*points):
    return dict(tool="move_xyzyaw", points=[[x / 1000, y / 1000, z / 1000, yaw] for x, y, z, yaw in points])


def grip(mm):
    return dict(tool="gripper", width=mm / 1000)


def actions():

    # Close across the carton’s raised seam, lift it clear and set it behind the bowl position.
    yield move((-192.28, -234.64, 340, -94.2), (-192.28, -234.64, 160, -94.2))
    yield grip(0)
    yield move(
        (-192.28, -234.64, 340, -94.2),
        (27, 21, 352, -55),
        (339.62, 48.21, 340, 0),
        (339.62, 48.21, 163, 0),
    )
    yield grip(80)
    yield move((339.62, 48.21, 340, 0))

    # Slide the plate and bread together, with both fingers on the near rim.
    yield grip(62)
    yield move((123, -245, 187, -21.22), (94, -246, 14, -21.22))
    yield move((-118.48, -163.28, 14, -21.22))
    yield move((-97, -184, 154, -21.22))

    # Turn the bread and adjust its position on the plate.
    yield move((-213.9, -130.9, 128, 84.45), (-213.9, -130.9, 50, 84.45))
    yield grip(37)
    yield move(
        (-213.9, -130.9, 128, 84.45),
        (-180, -131, 153, 0),
        (-214.1, -121.6, 128, -90),
        (-214.1, -121.6, 52, -90),
    )
    yield grip(80)
    yield move((-214.1, -121.6, 128, -90))

    # Rotate the cereal carton to show its front.
    yield move((239.7, -162.8, 221, -104.8), (239.7, -162.8, 109, -104.8))
    yield grip(16)
    yield move((239.7, -162.8, 221, -104.8), (164.35, 27.2, 221, -180), (164.35, 27.2, 112, -180))
    yield grip(80)
    yield move((164.35, 27.2, 221, -180))

    # Guide the bowl around the cereal carton in two straight pushes.
    yield grip(58)
    yield move((-33, 110, 130, -90), (-33, 110, 29, -90))
    yield move((-33, -39, 29, -90))
    yield move((-33, -39, 142, -90), (-129, -126, 131, 0), (-129, -126, 42, 0))
    yield move((91.8, -126, 42, 0))
    yield move((81.8, -126, 172, 0))

    # Grip the mug around its upper wall.
    yield grip(80)
    yield move((-479.6, -27.8, 227, -90), (-479.6, -27.8, 83, -90))
    yield grip(47)
    yield move((-479.6, -27.8, 227, -90), (-4.5, 57, 227, -90), (-4.5, 57, 86, -90))
    yield grip(80)
    yield move((-4.5, 57, 227, -90))

    # Grasp near one end of the phone so the wrist clears the bowl.
    yield move((456.7, 122.2, 234, 31.07), (456.7, 122.2, 12.4, 31.07))
    yield grip(45)
    yield move(
        (456.7, 122.2, 234, 31.07),
        (265, 113, 315, -30),
        (-4.5, -76, 282, -90),
        (-4.5, -76, 15, -90),
    )
    yield grip(80)
    yield move((-4.5, -76, 234, -90))
    yield dict(tool="move_j", points=[[0.68, -0.4, 0, -2, 0, 1.6, 0.7853982]])
