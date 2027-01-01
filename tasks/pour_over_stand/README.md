# Pour-over stand

Build a freestanding brewer from six loose parts. The front view shows the offset of the glass server on its brass register, the direction of the spout and ceramic handle, and the space under the outlet. The rear view shows the trapped foot and the two pieces that emerge from the mortise. Both goals show the same assembly.

## Mechanism

The 240 × 130 mm base can move. The post has a 74 mm wide foot and a 50 mm web. Only the rear of the blind T-slot admits the foot. The low shoulder of the upright extends to form a curved bracket. The shelf carries a 51 × 22 mm tenon with an 11 mm return lip. Pass the lip high through the 58 × 46 mm window, clear the far cheek, then lower the tenon onto the bracket. The red key slides in from the opposite end above the tenon. Its tapered blade takes up the lift at the back when the ceramic cone loads the overhang.

The reference uses four stages.

1. The shelf starts upside down with the lip pointing up. The left hand grasps the broad sides, lifts the shelf and rotates it past vertical. The lip touches down first. The open fingers guide the shelf down as it tips onto its lower face. Grasping near the bore keeps the wrist camera clear of the wood.
2. The right hand lifts the side-lying post and rotates it upright in the air. It sets the foot on the table, lets go and regrasps near the top to slide the foot into the T-slot.
3. The left hand turns the server through 108° and sets it on the brass ring while the top is accessible. It then regrasps the shelf, turns it nearly 90° clockwise, threads the hook through the upright and holds it level. The right hand turns the key a quarter turn counterclockwise and slides it in from the other side.
4. The right hand withdraws before the left releases the shelf. The left hand grasps the fluted cone by its rolled rim and lowers it into the bore. Both hands return home.

Seven public `move_j` calls carry 221 synchronized waypoints. Both arms hold their last target across calls. The positions include small offsets for the loaded wrists. The base and all five loose parts are free rigid bodies. The reference uses the stock simulator and contact model.

The empty glass has separate inner and outer walls, a pulled spout, and an integral wooden collar. Convex pieces follow the open mouths, outlet, bore, T-slot and mortise. Small bevels, flutes, enamel lines and the inlaid ring are visual details. The dry assembly test does not model coffee, liquid flow or breakage. Newton resolves the contact forces and allows a small amount of compliance under load.

## Scoring

A translated or rotated assembly on the tabletop is equivalent. Poses are measured relative to each mating part. Either hand may perform any operation in any order. Over the last 0.4 s, with at least 0.35 s observed, each part must stay within 2 mm and 2° of its final pose. Each required support pair must bear more than 0.025 N in at least 75% of the samples.

A robot contact over 0.025 N in any sample withholds the points for the touched part. The foot joint requires release of both the base and the post. The shelf, key, glass and cone each require their own release. A stable part can still support another released part while a finger touches it. For example, if the base rests flat on the table and a finger touches it, the glass can still earn its points for seating and orientation.

| Points | Fit |
| ---: | --- |
| 10 + 10 | The post is upright with its foot captured at least halfway along its length in the T-slot. The centre must lie within 3 mm across and 2 mm vertically. Reaching within 5 mm of the blind stop earns the other 10. |
| 25 | A stable upright supports the shelf. Both ends of the return lip must clear the far cheek and drop at least 5 mm below the sill. The shelf must be level within 4° relative to the post. |
| 10 + 15 | Both tip corners reach the centre plane of the mortise, with the blade bearing on both the hooked shelf and the upright. Seating the shoulder within 5 mm of the outer face locks the joint and earns another 15. |
| 10 + 5 | The server stands on the base within 8 mm per horizontal axis of the register. A spout within 20° of the pictured direction earns another 5. |
| 10 + 5 | The cone rests on the hooked shelf with its outlet below the shelf and within 5.5 mm of the bore axis. A handle within 18° of the pictured direction earns another 5. |

Progress is the sum divided by 100. The base must rest level on the table to support a part. The post can also stand directly on its foot on the table during assembly. The upper joints earn credit on a supported upright even when the foot is short of its stop. A loose cone placed on a shelf lying on the table earns nothing.

### Regression tests

We ran four alternative public action sequences in the same scene. To reproduce a case, edit a separate copy of the reference before calling `actions()`.

* Release the post early. Its foot stays captured 48.83 mm short of the stop. The score is **0.10**.

```python
del STAGES[3:]
del STAGES[2][18:]
q = STAGES[2][-1][1]
STAGES[2].extend([
    ("right", q[:-1] + [0.75]),
    ("right", [q[0], q[1] + 0.067, q[2] + 0.30, q[3] - 0.245, q[4], q[5], 0.75]),
    ("right", HOME),
])
```

* Place the server with a 41.18° spout error. The post and the glass placement earn **0.30**.

```python
del STAGES[4:]
for i, (_, q) in enumerate(STAGES[3]):
    q[5] -= 0.7 * min(1, max(0, (i - 7) / 9))
```

* Stop the key early, release both parts and add the cone. The shoulder stands 21.29 mm proud while the blade still reaches the centre plane and bears on both parts. The score is **0.85**.

```python
STAGES[5][26:33] = [
    ("right", [0.31614492, 1.71806061, 1.6645127, -1.38542121, -0.3687394, -1.23161251, 0.45793397]),
    ("right", [0.31911687, 1.70904604, 1.64895855, -1.38462637, -0.36365844, -1.2284574, 0.73482428]),
    ("right", [0.30391489, 1.73060691, 1.78436105, -1.50422602, -0.36552663, -1.24460562, 0.73482428]),
    ("right", [0.23218603, 1.73051584, 1.83527566, -1.58285356, -0.37315625, -1.32108761, 0.73482428]),
]
```

* Leave the shelf upside down. The attempted insertion stalls at the last waypoint of the fourth call. Sending the fifth motion to release the parts leaves the shelf resting on the glass and post. Contact with the post alone earns no shelf credit. The seated post and registered glass earn **0.35**.

```python
STAGES[:] = STAGES[1:-1]
```

On copies of the final 40 samples we also tested a 63° rotation and 50 mm translation of the entire assembly (1.00), a 63° turn of either vessel alone (0.95) and removal of the post–shelf support (0.35).

To isolate release, add one 0.03 N contact between a fingertip and one part at the fourth sample from the end. Keep all existing contacts and poses. The score should be 0.80 for the base or post, 0.75 for the shelf or key and 0.85 for the glass or cone. Applying 0.30 N throughout the window gives the same results. Removing the table contact from the base instead removes physical support for the whole assembly and gives zero.

## Reproduction

Run `gib check tasks/pour_over_stand` and `gib verify tasks/pour_over_stand`. The starting score is zero. The real halfway prefix earns **0.20** for the seated upright while the left hand carries the glass. The full reference takes about 71 simulated seconds including settling. The deadline is 900 seconds.

## Provenance

The design adapts the project's AsPictured assembly D13, `tasks/assembly/projects/d13.py` (source SHA-256 `30ee062943658624177973dc0ae363afc3d5843feb5df6de67ad3d014e6acadc`). This version resizes the joinery for stock YAM fingers, reshapes the cup and rim, and adds the inlay, dowels, enamel and fired stripes. The project-authored solids and convex parts were built offline with Manifold and exported in millimetres. Each NPZ holds vertex and face arrays with numbered collision parts. The wood textures and end grain were generated procedurally for this task. These project assets may be distributed with the task. No third-party mesh or texture packs are included. The stock station and renderer retain the terms documented in the repository's THIRD_PARTY.md.

`assets/rollout-final.png` is the full final frame at 886.856 s of the selected Astra-6.3 High x Codex rollout. It is included only for review.
