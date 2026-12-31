# Two-tier egg dispenser

Fit the loose wooden parts to the green counter base and load the dispenser. Both long trays lie on their sides at the start. The initial image and all live observations use the standard dual YAM cameras. Only the three goal images use closer external views to reveal different parts of the assembly.

- `cleat` looks across the back of the worktop. Both trays are upright and the lower tray is in place. Its green shoe fits under the lip in the middle of the base. The green tongue at its high end still projects into the open.
- `lower_and_return` shows the return straddling the high end. The cross-pin is exposed and two balls are queued against the lower stop.
- `loaded` shows the upper tray spanning the cantilever and the return. The last ball waits in the shallow saddle near its high end.

## Mechanics

Four visible brass screws anchor the 338 × 112 mm base. The three assemblies and three balls are free rigid bodies. The lower tray (127 g) slides under the cantilever as its shoe engages the base cleat. The shoe overlaps the lip by 13 mm with 3 mm of vertical clearance. The return (128 g) has a C-shaped opening under the curve. Its lower jaw reaches 17 mm under the tray tongue while its upper jaw laps over the tongue. Lowering either part vertically at its final position would put two solid pieces of timber through one another.

Two hooks beneath the upper tray (139 g) fit around the green 11 mm cross-pin of the return. The other end rests on the cantilever.

The two lanes have opposite 15.3% grades. A shallow V centres each 40 mm, 21 g wooden ball. A short reverse slope at the start of the upper lane keeps the last ball in reserve. Release it beyond that crest and it rolls toward the bend, drops into the curved return, changes direction and joins the lower queue.

The stock dual YAM station uses its standard Newton contact model. Each bank, cheek, hook lip and foot has a convex collider. The turn is divided into wedges along the arc. Each ball uses four convex sectors of an icosphere to keep the contact surface round under the vertex limit. The spherical shape is intentional. The balls represent play-set eggs. Small edge roundovers and screw heads are finish details, and the contact faces approximate them with flat stock.

## Reference and checks

The reference uses eight public `move_j` calls with synchronized 14-value waypoints. The left hand first pinches the exposed rim of each sideways tray and rolls it toward the supporting feet. It opens the fingers and returns home after each turn. The lower tray must clear the cantilever on the way over. The upper tray must clear the fingers as its heel and both hook lips take its weight.

The left hand regrips the lower tray across its full width, turns it 180° in the air and feeds its shoe under the base cleat. The right hand turns the return 90° counterclockwise as seen from above, lowers it beyond the tongue and slides it left to engage both jaws. The left hand feeds two balls into the open lane, regrips the upper tray across its rails, tilts it about 12 degrees, feeds the hooks onto the pin and rotates the heel down. It releases the last ball in the saddle and withdraws to home. Every pickup relies on finger friction and the assembled parts stay in place under gravity.

The scorer checks the last half-second of the record. Each credited part must be released throughout, and make supporting contact in at least 80% of samples. Contacts above 0.005 N count. Timber landmarks across each footprint and joint must stay within 5 mm of the goal and 1.5 mm of their final positions. Balls must remain within 7 mm of their pictured centres and 2 mm of their final centres.

| Points | Physical condition |
| ---: | --- |
| 20 | Lower tray seated on the base |
| 13 | Return seated on the base |
| 10 | Both seated, with the return mouth registered to the lower tray within 4 mm |
| 24 | Upper tray resting on the cantilever and the seated return, with both pin locations within 4 mm of the hook centres |
| 33 | 11 per occupied position on its correctly supported tray |

All six ball assignments are considered. Ball spin, choice of hand, assembly order and path are unrestricted. Only the final stable assembly is scored.

Two independent Newton and Isaac Sim RTX verification runs each scored 1.00 in 74.143 s with no wrist protection events. The verifier measured 0.00 at the start and 0.20 at tick 9266. All six movable pieces had supporting contacts in every sample over the final half-second. All six permutations of the ball labels retained full credit in an offline check.

In the Newton CPU replay, the first two operations turned the lower tray 90.05° and the upper tray 89.81°. In 41 and 63 samples respectively, the only support was the pair of left gripper pads. Both trays ended upright on the table, clear of the fingers. The two trays rested clear of the fingers for 17.03 s and 42.17 s respectively before the next grasp. Standing them upright by itself scored 0.00. A direct attempt to pick up the lower tray as if it were upright left it in contact with the table throughout the motion.

In a separate CPU replay, the lower tray came to rest on its feet on the base but stopped 13.45 mm short of its seated position. The shoe missed the lip. The largest error on the timber landmarks was 13.93 mm and the lower tray earned no credit.

Another replay released the last ball beyond the crest. It contacted the upper tray at 71.33 s, the return at 72.17 s and the lower tray at 72.27 s. It came to rest at the back of the queue, leaving the upper saddle empty. The assembly and the first two balls retained their credit for a score of 0.89.

## Provenance

This is a new procedural implementation of the AsPictured D06 wooden egg-run design for the standard dual YAM station. The counter mount, grip clearances, profiles, contact pieces, wood grain atlas and brass hardware are generated in `scene.py`. The task contributes its own geometry, textures and reference waypoints for redistribution with the benchmark. The robot and worktop come from the benchmark station. There are no external asset downloads or simulator patches.

`assets/rollout-final.png` is the full final frame at 891.543 s of the selected Astra-6.3 High x Codex rollout. It is included only for review.
