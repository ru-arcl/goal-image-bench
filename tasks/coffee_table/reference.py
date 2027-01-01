"""Open-loop Franka waypoints. Positions and total jaw widths below are in mm."""


def move(*points):
    return dict(tool="move_xyzyaw", points=[[x / 1000, y / 1000, z / 1000, yaw] for x, y, z, yaw in points])


def grip(mm):
    return dict(tool="gripper", width=mm / 1000)


def actions():

    # Place the dark bottle to anchor the row.
    yield move((68.5, 173.5, 202, -86.67), (68.5, 173.5, 82, -86.67))
    yield grip(40)
    yield move((68.5, 173.5, 202, -86.67), (-353.5, -190.8, 202, 0), (-353.5, -190.8, 84, 0))
    yield grip(80)
    yield move((-353.5, -190.8, 202, 0))

    # Place the middle yellow bottle first to leave room for the hand.
    yield move((183.6, -34, 202, -58.16), (183.6, -34, 78, -58.16))
    yield grip(38)
    yield move((183.6, -34, 202, -58.16), (-267, -190.8, 202, 0), (-267, -190.8, 80, 0))
    yield grip(80)
    yield move((-267, -190.8, 202, 0))

    # Complete the row with the other yellow bottle.
    yield move((-101.5, -190.4, 202, 49), (-101.5, -190.4, 78, 49))
    yield grip(38)
    yield move((-101.5, -190.4, 202, 49), (-180.35, -190.8, 202, 0), (-180.35, -190.8, 80, 0))
    yield grip(80)
    yield move((-180.35, -190.8, 202, 0))

    # Carry the kettle clear of both rows.
    yield move((284.7, -119.6, 233, 39.5), (284.7, -119.6, 88, 39.5))
    yield grip(39)
    yield move((284.7, -119.6, 233, 39.5), (-267, -29.1, 233, 0), (-267, -29.1, 91, 0))
    yield grip(80)
    yield move((-267, -29.1, 233, 0))

    # Pinch the upper half of the remote to clear the kettle.
    yield move((-384.61, -40.94, 203, -35.73), (-384.61, -40.94, 17, -35.73))
    yield grip(45)
    yield move((-384.61, -40.94, 203, -35.73), (177.6, -111.6, 203, -90), (177.6, -111.6, 21, -90))
    yield grip(80)
    yield move((177.6, -111.6, 203, -90))

    # Pick up the phone near one end and match the orientation of the screen.
    yield move((-288.2, 141, 199, 26.97), (-288.2, 141, 13, 26.97))
    yield grip(50)
    yield move(
        (-288.2, 141, 199, 26.97),
        (30, 101, 210, -35),
        (286.2, -90.6, 199, -90),
        (286.2, -90.6, 16, -90),
    )
    yield grip(80)
    yield move((286.2, -90.6, 199, -90))

    # Hold the near wall of the cup between the fingers.
    yield grip(48)
    yield move((375.7, 250, 221, 0), (375.7, 250, 74, 0))
    yield grip(0)
    yield move((375.7, 250, 221, 0), (11.7, -222.5, 221, 0), (11.7, -222.5, 77, 0))
    yield grip(48)
    yield move((11.7, -222.5, 221, 0))
    yield dict(tool="move_j", points=[[0.68, -0.4, 0, -2, 0, 1.6, 0.7853982]])
