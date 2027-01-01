# Set out the kitchen cleaning supplies

Stand both cleaning bottles up, turn the brush over, and move the board so that
it carries the bowl and knife. The view distinguishes the nozzle and pump directions,
the orientation of the knife and the unequal margins around the bowl.

Use the standard Franka view and the 900 second clock. The scene is adapted from
OrganizeIt oi_0271 using the reviewed As Pictured Set B messy and tidy transforms.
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

## Geometry and sources

Dimensions below are mesh extents along the local stable axes. Masses and
friction are estimates for tabletop objects, with lightweight or partly empty
packaging. Rigid approximations include closed tools, fixed lids and other parts
that move together. The simulation uses the stock solver. Textures were
downsampled and JPEG encoded. Dense surfaces were decimated with UVs and normals.
Collision parts are convex pieces from the Newton export.

| Object | Size in mm | Mass in g | Friction | Convex parts | Equivalent rotations |
| --- | --- | ---: | ---: | ---: | --- |
| spray_bottle | 46.3 × 99.7 × 252.1 | 135 | 0.65 | 7 | identity only |
| cleaning_brush | 63.2 × 145.6 × 69.0 | 85 | 0.85 | 40 | identity only |
| soap_dispenser | 82.1 × 84.8 × 181.2 | 135 | 0.65 | 3 | identity only |
| cutting_board | 181.1 × 300.0 × 6.9 | 210 | 0.65 | 9 | identity only |
| knife | 33.5 × 190.0 × 15.0 | 75 | 0.85 | 6 | identity only |
| bowl | 111.8 × 111.3 × 52.7 | 115 | 0.65 | 24 | any about z |

### Credits

Source and attribution follow the [OrganizeIt asset register](https://huggingface.co/datasets/JunshanHuang/OrganizeIt-Dataset/blob/main/asset_licenses.csv).
Where a row says release, the listed credit and terms apply to the distribution.
The [dataset notices](https://huggingface.co/datasets/JunshanHuang/OrganizeIt-Dataset/blob/main/NOTICES.md)
describe the limits of attribution for individual upstream meshes. Trademarks
belong to their respective owners.

- `spray_bottle` (spray_bottle-1-1) · `lightwheel:obj:spray:004` · [NVIDIA PhysicalAI Kitchen MJCF / Lightwheel](https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-Manipulation-Objects-Kitchen-MJCF) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) (release). Lightwheel AI / lightwheel_Spray004 via NVIDIA PhysicalAI
- `cleaning_brush` (cleaning_brush-1-1) · `robotwin:urdf:brush:005` · [RoboTwin 2.0](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/tree/main) · [MIT](https://opensource.org/license/mit) (release). RoboTwin 2.0 / objaverse/brush/005 (MIT release)
- `soap_dispenser` (soap_dispenser-1-1) · `lightwheel:obj:soap_dispenser:002` · [NVIDIA PhysicalAI Kitchen MJCF / Lightwheel](https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-Manipulation-Objects-Kitchen-MJCF) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) (release). Lightwheel AI / lightwheel_SoapDispenser002 via NVIDIA PhysicalAI
- `cutting_board` (cutting_board-1-1) · `poly_pizza:glb:cutting_board:milkandbanana_eyGrmZeG0C` · [Poly Pizza](https://poly.pizza/m/eyGrmZeG0C) · [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/) (model). Cutting Board by MilkAndBanana, Public Domain (CC0), via Poly Pizza: https://poly.pizza/m/eyGrmZeG0C
- `knife` (knife-1-1) · `objaverse:obj:knife:7` · [RoboCasa / Objaverse](https://huggingface.co/datasets/robocasa/robocasa-assets/tree/main) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) (release). RoboCasa robocasa-assets / Objaverse / knife_7 (CC-BY-4.0 release)
- `bowl` (bowl-1-1) · `gso:obj:Now_Designs_Bowl_Akita_Black` · [Google Scanned Objects](https://fuel.gazebosim.org/1.0/GoogleResearch/models/Now_Designs_Bowl_Akita_Black) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) (model). Now_Designs_Bowl_Akita_Black by Google Research, Google Scanned Objects, CC BY 4.0

Lightwheel models are from the NVIDIA PhysicalAI release listed above. Lightwheel also publishes separate terms for its own distribution.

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
