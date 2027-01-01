# Arrange bottles and controls on the coffee table

Make a row of three bottles with the darker one on the left. Match the
label directions, the spacing to the blue cup and the offset of the kettle.
The screen and the remote buttons indicate which end belongs near the table edge.

Use the standard Franka view and the 900 second clock. The scene is adapted from
OrganizeIt oi_0395 using the original As Pictured Set A messy and tidy transforms.
All objects are dynamic. Both layouts were allowed to settle under gravity in Newton.

## Scoring

Each body must be released and still for the last 0.4 s of the record. At every
sample in that window it must be free of robot contact, within 1.5 mm of its
last position and have absolute quaternion dot product at least 0.9998 with
its final orientation. A held or moving body loses only its own credit. Contacts
between exposures may be missed.

Use the 3D error of each asset origin, including height, and the smallest 3D
rotation angle after the symmetries below. For error x and cutoff b, the factor
is 1 up to 5, then 1 − ((x − 5)/(b − 5))² below b, then 0. Multiply the factors
for position (b = 30 mm) and rotation (b = 20°). For example, a 15 mm displacement
with no rotation gets 0.84. A correctly centred object on its side gets zero
unless equivalent under the listed rules.

Average all objects, misses included, to obtain Q. Subtract the initial pose-only
quality Q₀ and report max(0, Q − Q₀)/(1 − Q₀). There is no credit for earlier
placements undone later. Run `python test_score.py` in this folder to check the
thresholds, matching and history tests.

The two identical yellow supplement bottles may trade places. Maximize the number in tolerance first, then the sum of their scores.

## Geometry and sources

Dimensions below are mesh extents along the local stable axes. Masses and
friction are estimates for tabletop objects, with lightweight or partly empty
packaging. Each prop is a rigid body. Any lid, page, handle or button
moves with its parent object. The simulation uses the stock solver. Textures were
downsampled and JPEG encoded. Dense surfaces were decimated with UVs and normals.
Collision parts are convex pieces from the Newton export.

| Object | Size in mm | Mass in g | Friction | Convex parts | Equivalent rotations |
| --- | --- | ---: | ---: | ---: | --- |
| supplement | 61.7 × 61.1 × 110.3 | 108 | 0.65 | 1 | identity only |
| supplement_2 | 62.0 × 61.9 × 110.5 | 151 | 0.65 | 1 | identity only |
| supplement_3 | 62.0 × 61.9 × 110.5 | 151 | 0.65 | 1 | identity only |
| cup | 82.5 × 82.0 × 88.0 | 144 | 0.65 | 30 | any about z |
| tv_remote | 65.0 × 190.0 × 22.5 | 109 | 0.85 | 11 | identity only |
| phone | 74.9 × 148.2 × 15.4 | 181 | 0.85 | 2 | identity only |
| kettle | 71.1 × 85.4 × 120.0 | 208 | 0.65 | 16 | identity only |

### Credits

Source and attribution follow the [OrganizeIt asset register](https://huggingface.co/datasets/JunshanHuang/OrganizeIt-Dataset/blob/main/asset_licenses.csv).
Where a row says release, the listed credit and terms apply to the distribution.
The [dataset notices](https://huggingface.co/datasets/JunshanHuang/OrganizeIt-Dataset/blob/main/NOTICES.md)
describe the limits of attribution for individual upstream meshes. Trademarks
belong to their respective owners.

- `supplement` (pill_supplement_bottle-1-1) · `gso:obj:Prostate_Optimizer` · [Google Scanned Objects](https://fuel.gazebosim.org/1.0/GoogleResearch/models/Prostate_Optimizer) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) (model). Prostate_Optimizer by Google Research, Google Scanned Objects, CC BY 4.0
- `supplement_2` (pill_supplement_bottle-2-1) · `gso:obj:Jarrow_Formulas_Glucosamine_Hci_Mega_1000_100_ct` · [Google Scanned Objects](https://fuel.gazebosim.org/1.0/GoogleResearch/models/Jarrow_Formulas_Glucosamine_Hci_Mega_1000_100_ct) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) (model). Jarrow_Formulas_Glucosamine_Hci_Mega_1000_100_ct by Google Research, Google Scanned Objects, CC BY 4.0
- `supplement_3` (pill_supplement_bottle-3-1) · `gso:obj:Jarrow_Formulas_Glucosamine_Hci_Mega_1000_100_ct` · [Google Scanned Objects](https://fuel.gazebosim.org/1.0/GoogleResearch/models/Jarrow_Formulas_Glucosamine_Hci_Mega_1000_100_ct) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) (model). Jarrow_Formulas_Glucosamine_Hci_Mega_1000_100_ct by Google Research, Google Scanned Objects, CC BY 4.0
- `cup` (cup-1-1) · `robotwin:glb:021_cup:0` · [RoboTwin 2.0](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/tree/main) · [MIT](https://opensource.org/license/mit) (release). RoboTwin 2.0 / 021_cup:0 (MIT release)
- `tv_remote` (tv_remote-1-1) · `robotwin:glb:079_remotecontrol:4` · [RoboTwin 2.0](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/tree/main) · [MIT](https://opensource.org/license/mit) (release). RoboTwin 2.0 / 079_remotecontrol:4 (MIT release)
- `phone` (phone-1-1) · `robotwin:glb:077_phone:4` · [RoboTwin 2.0](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/tree/main) · [MIT](https://opensource.org/license/mit) (release). RoboTwin 2.0 / 077_phone:4 (MIT release)
- `kettle` (kettle-1-1) · `objaverse:obj:jug:0` · [RoboCasa / Objaverse](https://huggingface.co/datasets/robocasa/robocasa-assets/tree/main) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) (release). RoboCasa robocasa-assets / Objaverse / jug_0 (CC-BY-4.0 release)

## RoboTwin project notice

```text
MIT License

Copyright (c) 2025 Tianxing Chen (陈天行)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
