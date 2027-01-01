"""Open-loop Franka waypoints. Positions and total jaw widths below are in mm."""


def move(*points):
    return dict(tool="move_xyzyaw", points=[[x / 1000, y / 1000, z / 1000, yaw] for x, y, z, yaw in points])


def grip(mm):
    return dict(tool="gripper", width=mm / 1000)


def actions():

    # Lift the clock across its narrow sides and turn its face towards the viewer.
    yield move((164, 214.6, 223, -157.04), (164, 214.6, 164, -157.04))
    yield grip(37)
    yield move(
        (164, 214.6, 223, -157.04),
        (132, 93, 240, -82),
        (75.60000000000001, 173.6, 223, 0),
        (75.60000000000001, 173.6, 166, 0),
    )
    yield grip(80)
    yield move((75.60000000000001, 173.6, 223, 0))

    # Sweep the open fingers around the short edge of the notebook, then square it.
    yield move((160, 117, 251, -26))
    yield move((327.25, -76.71, 106, 53.9), (327.25, -76.71, 14, 53.9))
    yield move(
        (320.77, -85.6, 14, 53.9),
        (321.43, -127.29, 14, 37.91),
        (310.58, -167.55, 14, 21.92),
        (289.05, -203.27, 14, 5.93),
        (258.53, -231.67, 14, -10.06),
        (221.36, -250.57, 14, -26.04),
        (180.42, -258.5, 14, -42.03),
        (138.89, -254.85, 14, -58.02),
        (99.96, -239.89, 14, -74.01),
        (66.66, -214.79, 14, -90.0),
    )
    yield move((66.66, -206, 14, -90))
    yield move((66.6, -214, 145, -90))

    # Put the pen beside the book, tip towards the near edge.
    yield move((-181.2, -123.9, 152, 67.3), (-181.2, -123.9, 12, 67.3))
    yield grip(2)
    yield move(
        (-181.2, -123.9, 152, 67.3),
        (-84, -128, 148, -10),
        (181.2, -99.6, 152, -90),
        (181.2, -99.6, 14, -90),
    )
    yield grip(48)
    yield move((181.2, -99.6, 152, -90))

    # Grip the calculator across the keypad and place it to the left of the book.
    yield grip(80)
    yield move((-306.6, -228.3, 179, 45.77), (-306.6, -228.3, 17, 45.77))
    yield grip(53)
    yield move(
        (-306.6, -228.3, 179, 45.77),
        (-201, -181, 172, -11),
        (-65.7, -99.5, 179, -90),
        (-65.7, -99.5, 21, -90),
    )
    yield grip(80)
    yield move((-65.7, -99.5, 179, -90))
    yield dict(tool="move_j", points=[[0.68, -0.4, 0, -2, 0, 1.6, 0.7853982]])
