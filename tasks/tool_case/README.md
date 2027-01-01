# The metrology drawer

Fit the lift-out tray, put four measuring instruments away in a walnut bench cabinet and lock the drawer. The drawer starts shut and bolted, with two brass bars over the empty cutouts. The tray stands on the workbench in front of the case. All four tools start face down outside it. The spirit level and laser distance meter lie on split rests, and the digital angle gauge lies flat on the bench. The try square rests on the edge of its thick stock and the far end of its thinner blade.

## Reading the pictures

The tray has two locating feet of different widths. Its brass fixing plates show which foot belongs in each socket. The rear tools have the same length and similar footprints. A direction such as “put the two long instruments at the back” leaves their order, polarity and insertion depth unspecified. The square has graduations on both sides. Putting it away requires choosing which face of the steel rule points up and which edge of its stock sits against the divider. A tool can lie flat in any of the cutouts without engaging its keeper.

* `open` shows the bolt withdrawn on the right, how far the drawer extends, where the bars park and the two brass-edged sockets in the drawer floor.
* `installed` shows the empty tray fitted between the rear guides. The narrow fixing plate sits on the left. The central grip and T-shaped keeper face up.
* `loaded` shows each tool just outside its keeper. The plumb vial, laser keypad, square blade and gauge display distinguish the faces and ends.
* `secured` shows the four tools shifted toward the centre, with the bars across them. Each outer end fits against a rubber foot. The inner ends sit under the fixed brass keepers. In particular the tip of the steel rule threads under a narrow bridge.
* `closed` shows the brass bolt projecting from its channel across the right end of the drawer front. The instruments remain secured inside.

Only these goal views use detail cameras. Initial and live observations use the stock dual YAM station cameras. The scorer only checks the final state and a short interval of settling.

## Mechanism and reference

The cabinet and the two split rests are fixed to the bench. The rests leave room for a finger underneath a tool while turning it onto its edge. A 520 g drawer rests on the plinth. Its side runners slide under overhanging lips, with end blocks to stop pullout and an internal crosspiece to stop inward travel after 166 mm. Each 65 g brass-finished bar slides 35 mm in channels fixed to the front and rear walls. The drawer, bars, tray and bolt are free bodies constrained by contact.

The 96 g lift-out tray has a 260 × 54 mm deck and two low brass edge strips. The level (114 × 40 × 20 mm) and distance meter (114 × 46 × 22 mm) slide along the felt between these strips. The grip rises above a shared keeper with 25 mm of space below the lip. The two feet project 4.5 mm beneath the deck. A 22 × 16 mm foot fits a 30 × 24 mm socket on the left. A 42 × 16 mm foot fits a 50 × 24 mm socket on the right. Turning the tray end for end leaves the wide foot on the rim. A continuous 3 mm web closes the bottom of both sockets.

Each bar has two rubber heels that push the tools inwards by about 14 mm on the return stroke. The heels and keepers secure opposite ends of the tools. Under the cabinet ceiling two fixed shoulders reduce clearance from 74 to 60 mm at the sides. The 70 mm high thumb pieces can only pass inside those shoulders. A fully parked heel also projects beyond the side clearance at the mouth. Either obstruction can stop the drawer.

A 73 g sliding bolt runs in a slotted housing on the outside of the right cheek. A flange on the tail of the bolt strikes the housing at one end of the stroke and a fixed stop at the other. With the bolt extended, the tip overlaps 20 mm of the drawer front, leaving 4 mm of play in the direction of travel. A 36 mm pull on the tab frees the drawer. Pushing the bolt in before the drawer is home puts it directly in the path of the front panel.

The public reference uses synchronized `move_j` commands and stock YAM inverse kinematics. The right hand retracts the bolt, and the left hand pulls the drawer open. The hands slide the two bars apart. The left hand pinches the ribbed grip, lifts the tray and lowers it between the guides until both feet enter the sockets. Each hand rolls an inverted instrument by 78 degrees in the air, lowers it onto a split rest and releases it on edge. The hands change grasp, stand the tools on the bench, tip them face up and load the rear pockets.

The empty rests now serve a second pair of tools. The left hand lifts the square by its stock and turns it until the blade points up. It regrips the other end of the stock to clear the upright steel rule. The right hand takes the gauge to the other rest. The hands stand these tools on the bench and tip them face up. They lower them into the front pockets, return the bars, push the drawer shut and re-engage the bolt.

The insert and rubber pads are rigid. Component masses represent lightweight assemblies with metallic finishes. Rectangular collision strips approximate rounded corners. Bevels, screws, scales, switches and optics are finish details. The instruments each have a single rigid body and static vials or readouts. The task uses unmodified Newton physics.

## Scoring and equivalences

Each instrument contributes up to 0.25 points and each tray foot contributes up to 0.05. Progress is their sum divided by 1.10. Either hand may operate any part. The scorer accepts any grasp and order, including loading the tray on the bench before fitting it and sliding a tool under its keeper independently of the bar.

The tray must bear on the drawer and remain stable after release to earn points for its feet. The scorer checks all four corners of each foot against the matching socket. Alignment contributes 0.01 per foot and seating another 0.04. Full seating allows 4.5 mm of horizontal error and 1.8 mm of height error. The socket provides 4 mm of clearance on each side, with a further 0.5 mm allowance for contact compliance. Seating credit falls to zero at 4 mm of height error. A foot resting on the rim can still earn alignment credit.

| Credit | Evidence per instrument |
| --- | --- |
| 0.04 | Released, bearing on its tray or drawer and near its own pocket |
| 0.04 | Correct face and long axis near the slot centreline |
| 0.04 | Body and inner end lowered to the correct depth |
| 0.04 | Inner end under the keeper |
| 0.04 | Corresponding bar over the captured tool |
| 0.03 | Drawer carries this captured tool into the cabinet |
| 0.02 | Bolt crosses the closed front panel while the captured tool remains inside |

The scorer measures the body and a distal point in the frame of the supporting part. The level and meter need direct contact with the tray. A released, supported tray can carry both instruments on the workbench and earn the first four rows of instrument credit. Both feet must be seated for full bar, closure and bolt credit on those instruments. The square and angle gauge bear directly on the drawer and can earn their full credit independently of the tray.

The pocket permits sliding between `loaded` and `secured`. Full lowering allows 8 mm of horizontal error relative to that path, 1.8 mm of depth error and 5 degrees of orientation error. Full capture requires at least 2 mm of overlap underneath the lip. Credit tapers through the ranges in `score.py`. Bar position is measured at both guide shoes. Full retention allows 5.5 mm of lateral error, enough clearance for the thumb piece to pass the cabinet shoulder. The bar must stay within 2.5 mm of its guide in height and along the drawer.

The last 0.4 s must show release and stability within 1.25 mm and 1.2 degrees, allowing one camera interval at the boundary. Tool stability is measured relative to its supporting part. Bar and fitted tray stability are measured relative to the drawer. Drawer, bolt and loose tray stability are measured relative to the table. Closure credit grows with insertion and saturates within 4 mm of the closed goal on the runners. The bolt must remain in its guide, with at most 3 mm of height and fore-aft error at either end. Bolt credit requires the front panel to be behind the tongue and increases with lateral overlap up to 15 mm. A closed and locked drawer without tray or tools earns zero.

## Physical checks

These tests used the public dual YAM commands in Newton. Intermediate scores come from running the scorer on the recorded trace up to the indicated step.

| State | Progress |
| --- | ---: |
| Empty drawer, locked or open | 0.000 |
| Fit the empty tray | 0.091 |
| Place both rear instruments in the fitted tray | 0.309 |
| Lower all four tools into the open pockets | 0.527 |
| Return the two bars and capture all four inner ends | 0.818 |
| Close the drawer with the bolt withdrawn | 0.927 |
| Push the bolt across the front panel and withdraw | 1.000 |

A small change to the release point left the distance meter tilted 6.57 degrees on the front edge strip. The right bar hit the high edge of the meter, leaving the angle gauge outside its keeper. The cabinet stopped the drawer 82.27 mm short of the closed goal. Sliding the bolt at this point put it behind the front panel. The task awarded 0.727, including full tray credit, partial insertion credit and no bolt credit.

In a 5 s hands-off test, the largest displacement of any of the nine free bodies was 0.461 mm and the largest rotation was 0.146 degrees. The drawer rests on the plinth, the bolt on its cheek and the bars on their guide shoes. The tray stands on both feet. The rear instruments each bridge the two rails of a wooden rest. The angle gauge lies flat on the bench. The square bears on the 78 mm edge of its thick stock and the 24 mm end of its blade. Its projected centre of mass lies 2.45 mm inside the polygon formed by four loaded contact points.

Pulling on the locked drawer took up 4.04 mm of slack. Extending the bolt with the drawer open and pushing the drawer back in stopped it 30.33 mm short. Both trials recorded direct contact between the bolt and the drawer.

An offset release left the tray tilted across the drawer with the two feet above their sockets. The tray earned 0.006 for rough alignment and zero seating credit. Neither foot entered a socket.

The left hand also tried to stow the square blade-first with the wrong face up. It came to rest 165.54 degrees from its intended orientation and earned 0.015 for proximity. The blade missed the keeper.

When the hands skipped the return stroke of the bars, the right bar struck the cabinet side at the drawer mouth and the drawer stopped 133.64 mm short. All four tools stayed in their pockets outside the keepers. This preserved the 0.527 loading score and earned no transport or bolt credit.

In a different sequence the hands turned the rear instruments, put the level on the loose tray (0.109), added the meter (0.218) and then carried both into the drawer by the tray handle (0.309). The reference reached the same score by fitting the empty tray before loading the tools. The hands then turned and loaded the front pair, slid the bars home, closed the drawer and locked it. This order also scored 1.000.

Finally, the robot unlocked a fully packed and locked drawer and pulled it open again. Progress fell from 1.000 to 0.927 when the bolt cleared the panel and to 0.820 when the drawer stopped 160.77 mm from the closed target. Both feet stayed seated and all four tools remained under their keepers.

## Provenance

This is an original layout. All task meshes, artwork, hardware and material patterns are generated in `scene.py` and `workshop.py` for use and redistribution with this benchmark. The lettering uses Pillow's bundled default font at render time. The task includes no separate font files, downloaded models, textures or third-party photographs. The standard YAM station and table keep the project's upstream notices.

The selected Astra High run ends at 597.772 seconds. The full frame in `assets/rollout-final.png` is included for review.
