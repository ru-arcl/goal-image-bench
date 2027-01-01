# Twist cube

Turn a corner-mounted 2×2 cube from one scramble into another. Each of the
21 movable sticker positions changes color. The initial image, live
observations and main goal (`pattern`) share the calibrated dual YAM
station camera and both wrist views.
The one supplementary image (`reverse`) shows the **same final scramble B**
from behind. The brass seat fixes the orientation relative to the table.

The station camera sees 12 stickers on three faces. Two legal arrangements
of the eight corners match all 12 positions. On the lower diamond in `reverse`,
the left sticker is green in B and yellow in the other arrangement. Including
that sticker leaves only B. With the grippers clear, the alternative scores
16/21 for 17 matching stickers and five correctly placed corners.

## Mechanics

The 76 mm cube stands on its body diagonal in a three-sided seat. The
fastened pedestal and the seated corner stay fixed. A diagonal pin keys the
hub to that corner. Three crossed shafts carry six flared square caps,
each with four sectors forming a concave bearing surface. Each moving
corner is a separate 36 g Newton rigid body. A round neck 2.3 mm across
connects its outer shell to a spherical foot with a 16 mm radius.

The caps extend diagonally over the feet. Their shorter sides leave a
channel for each neck to sweep around any of the three axes. During an
ideal turn, the cap clears the foot by at least 0.13 mm, the neck by
0.55 mm and the shell by 0.61 mm. The shell collider approximates the
rounded edges and sticker thickness.
Low sliding friction models lubricated plastic. The stand's fine trim and
fasteners are visual detail.

Each moving corner has six free coordinates. Contact with the hub, other
corners and grippers determines all motion. There are no programmed turns,
angle detents, assistive forces or simulator changes. The three faces
adjacent to the seated corner cannot turn independently. Turning across a
misaligned seam can jam the layer or cause the gripper to slip.

## Reproducing the two scrambles

Both formulas start from the same solid-color state. The local axes are the
columns of `FRAME` in `scene.py`, expressed in table coordinates. Each letter
turns the positive layer by 90° following the right-hand rule. Read left to
right. A prime reverses a turn, and ² means two quarter turns.

| Axis | Direction in the scene | Positive face when solved | Opposite face |
| --- | --- | --- | --- |
| X | Up, right and away | Red | Orange |
| Y | Up, left and away | Green | Blue |
| Z | Up toward the near edge | White | Yellow |

| Arrangement | Formula from the solved state |
| --- | --- |
| A, initial | Z′ Y′ Z′ X² Y X Z′ X² Y′ |
| B, goal | X Z² Y′ Z′ Y Z′ X Y′ Z Y′ Z′ |

Each corner keeps its three colored vinyl meshes for the entire episode.
The scene assigns stickers once in A's local frames and positions those same
bodies in B using the two rotations of each original corner. Both scrambles
are legal and the fixed corner never moves.

### Shortest distance

Run `python tasks/twist_cube/distances.py` from the repository root to
reproduce the minimum of **13 quarter turns** or **11 face turns**. The
latter metric counts a 180° turn as one move. The checker represents each
arrangement by the destinations of its 24 stickers. The eight color triples
are unique, so matching the pictured faces identifies this permutation.

The checker searches outward from A and B with equal-cost edges. It takes
the smallest sum of distances at an intersection of the two searches.
Every path of at most 14 quarter turns has a midpoint within seven moves of
both ends. For face turns the search uses radius six, covering all paths of
at most 12 moves. Thus both searches cover every possible shorter solution.

## Public reference

The reference follows X Y Z X′ Y′ Y′ Z′ X Y′ Z′ X Y Y. Each of its 13
synchronized public `move_j` calls grips, turns, releases and retracts.
The right arm handles X and Z, the left handles Y. For a reverse turn the
wrist approaches with its pads on the other pair of edges. Small amounts of
overtravel compensate for compliance and slip. The other arm waits at home.

## Scoring

Half the credit comes from the locations of the 21 movable stickers and
half from the orientation and placement of the seven moving corners. This
gives credit for a color in its pictured slot even if that corner's other
colors are still wrong. The solver can take any route. Complete revolutions
and three inverse turns in place of a quarter turn are equivalent.

The scorer uses the worst error during the final half second.
It matches sticker centers one-to-one within each color, maximizing total
credit. A center within 5.5 mm earns full credit, tapering linearly to zero
at 17.5 mm, below half a slot pitch. A corner earns the smaller of the
credits for its worst sticker displacement from its own target and its
rotation error. Angular credit is full through 7° and falls linearly to
zero at 30°. These margins allow some bearing play.

If an arm presses on a moving corner during that interval, that corner and
its three stickers earn no credit. The scorer excludes those stickers before
matching. Contact with the fixed corner, stand or table does not count. Full
credit requires all seven moving corners to remain free of arm contact for
the entire interval. If any pivot moves more than 16.5 mm from the hub, the
assembly fails the integrity check. The scorer reports the affected corners
and pivot errors and returns zero.

## Checks

The following tests used v0.4.0. Version 0.5.0 changes the goal images
and keeps both scrambles, the mechanism, reference and scoring unchanged.

In the Newton replay, A scored 0. After the first turn four stickers matched
and no corner was complete, earning 0.0952. Stopping one turn short left ten
stickers and three corners correct for 0.4524. During the final turn the
gripper loaded all four corners of the turning layer. The other three earned
3/7. Releasing the puzzle in B earned 1.0.

Independent tests with exact layouts gave 1.0 after an extra full turn or
three inverse turns in place of the last quarter turn. Reversing the last
turn gave 0.4286 and changing its axis to Z gave 0.1667. In B, pressing
one corner gave 6/7 and pressing all four corners of any working layer
gave 3/7. Displacing one pivot by 20 mm failed the integrity check.

### Mechanical stress tests

In the original design, a deep grasp and a half turn across a misaligned
seam dislodged a corner. I replayed all 15 commands from that episode in
Newton with the square caps, including idle intervals. During the replay
at 257.67 s, one corner center deviated by 15.37 mm from the best fit of
a single turning layer. After the gripper let go, that deviation fell to
2.74 mm by 259.20 s. The layer remained partway through a turn.

Two further tests included overtravel, cross-axis twists and commands
to close the grippers fully. The wrist force limit interrupted action 8
in the shorter test at 57.94 N and action 13 in the longer test at
51.77 N. The robot backed off and completed the remaining actions.

All seven feet stayed under the caps in these tests. At each 30 Hz sample,
rays from the hub through each foot intersected at least two different
caps farther out. Newton uses compliant contacts. The table gives peak
pivot offsets and collision penetration across the 500 Hz integration
steps, plus peak overlap of neighboring rounded outer shells at 30 Hz.

| Trajectory | Steps at 500 Hz | Pivot offset | Collision penetration | Shell overlap |
| --- | ---: | ---: | ---: | ---: |
| Public reference | 52,038 | 4.94 mm | 2.97 mm | 0.42 mm |
| 420 s command replay | 210,000 | 5.17 mm | 2.69 mm | 1.15 mm |
| 9-action stress test | 36,304 | 4.73 mm | 2.97 mm | 1.90 mm |
| 24-action stress test | 99,438 | 5.60 mm | 3.31 mm | 2.28 mm |

In the nine-action test, a cross-axis twist reached 1.99 mm of shell
overlap when measured at 500 Hz. A sustained squeeze caused over 1 mm
of overlap for 28 consecutive video frames. In the longer test, a sticker
overlapped a neighboring shell in seven frames, peaking at 0.244 mm.
No two stickers overlapped in any sampled frame. These measurements
describe the tested trajectories.

## Assets

All puzzle geometry, colors and finishes are original procedural work
generated by `scene.py` and distributed under the repository terms. The three
PNGs in `images/` are Isaac Sim RTX renders of the stock dual YAM scene.
No external models, textures or puzzle logos are used.

## Draft evaluation

The v0.4.0 Astra High run scored 0.6428571428571428, above the admission
cutoff. It used three goal views. The two-view revision has no model
evaluation or qualifying submission receipt.
