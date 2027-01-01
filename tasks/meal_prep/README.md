# Arrange the scale and cutting board for meal prep

Turn the scale face up and stand the cruet and canister in the rear row. The board
carries the meat and the knife. Match the distances to the patterned bowl and plate,
the ends of the knife and the phone orientation to the image.

Use the standard Franka view and the 900 second clock. The scene is adapted from
OrganizeIt oi_0326 using the reviewed As Pictured Set B messy and tidy transforms.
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
| phone | 72.3 × 148.2 × 13.4 | 164 | 0.65 | 2 | identity only |
| raw_meat | 66.2 × 120.0 × 48.6 | 150 | 0.85 | 1 | 180° about z |
| cutting_board | 181.1 × 300.0 × 6.9 | 210 | 0.65 | 9 | identity only |
| kitchen_scale | 98.8 × 167.0 × 46.4 | 230 | 0.65 | 1 | identity only |
| bowl | 150.0 × 149.3 × 70.7 | 168 | 0.65 | 65 | any about z |
| seasoning_canister | 84.0 × 84.0 × 111.8 | 175 | 0.65 | 16 | identity only |
| oil_vinegar_cruet | 40.0 × 40.0 × 244.6 | 158 | 0.65 | 2 | 90° about z |
| plate | 199.3 × 199.3 × 25.3 | 205 | 0.65 | 50 | any about z |
| knife | 21.5 × 195.0 × 10.4 | 60 | 0.85 | 3 | identity only |

### Credits

Source and attribution follow the [OrganizeIt asset register](https://huggingface.co/datasets/JunshanHuang/OrganizeIt-Dataset/blob/main/asset_licenses.csv).
Where a row says release, the listed credit and terms apply to the distribution.
The [dataset notices](https://huggingface.co/datasets/JunshanHuang/OrganizeIt-Dataset/blob/main/NOTICES.md)
describe the limits of attribution for individual upstream meshes. Trademarks
belong to their respective owners.

- `phone` (phone-1-1) · `robotwin:glb:077_phone:0` · [RoboTwin 2.0](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/tree/main) · [MIT](https://opensource.org/license/mit) (release). RoboTwin 2.0 / 077_phone:0 (MIT release)
- `raw_meat` (raw_meat-1-1) · `sketchfab:glb:raw_meat_4:plaggy_f49758b8fde1451fa401edb8b86cd6f1` · [Sketchfab](https://sketchfab.com/3d-models/cc0-raw-meat-4-f49758b8fde1451fa401edb8b86cd6f1) · [CC-BY-4.0](http://creativecommons.org/licenses/by/4.0/) (model). CC0 - Raw Meat 4 by plaggy, licensed under CC BY 4.0 according to Sketchfab metadata, via Sketchfab: https://sketchfab.com/3d-models/cc0-raw-meat-4-f49758b8fde1451fa401edb8b86cd6f1
- `cutting_board` (cutting_board-1-1) · `poly_pizza:glb:cutting_board:milkandbanana_eyGrmZeG0C` · [Poly Pizza](https://poly.pizza/m/eyGrmZeG0C) · [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/) (model). Cutting Board by MilkAndBanana, Public Domain (CC0), via Poly Pizza: https://poly.pizza/m/eyGrmZeG0C
- `kitchen_scale` (kitchen_scale-1-1) · `lightwheel:obj:digital_scale:005` · [NVIDIA PhysicalAI Kitchen MJCF / Lightwheel](https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-Manipulation-Objects-Kitchen-MJCF) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) (release). Lightwheel AI / lightwheel_DigitalScale005 via NVIDIA PhysicalAI
- `bowl` (bowl-1-1) · `sgbot:obj:bowl:5` · [SG-Bot dataset](https://sites.google.com/view/sg-bot/dataset) · [MIT](https://opensource.org/license/mit) (release). SG-Bot dataset / bowl/bowl_5 (MIT release) | Texture by Google Research / Now_Designs_Bowl_Akita_Black (CC BY 4.0)
- `seasoning_canister` (seasoning_canister-1-1) · `objaverse:obj:canned_food:6` · [RoboCasa / Objaverse](https://huggingface.co/datasets/robocasa/robocasa-assets/tree/main) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) (release). RoboCasa robocasa-assets / Objaverse / canned_food_6 (CC-BY-4.0 release)
- `oil_vinegar_cruet` (oil_vinegar_cruet-1-1) · `lightwheel:obj:oil_and_vinegar_bottle:005` · [NVIDIA PhysicalAI Kitchen MJCF / Lightwheel](https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-Manipulation-Objects-Kitchen-MJCF) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) (release). Lightwheel AI / lightwheel_VinegarBottle005 via NVIDIA PhysicalAI
- `plate` (plate-1-1) · `sgbot:obj:plate:4` · [SG-Bot dataset](https://sites.google.com/view/sg-bot/dataset) · [MIT](https://opensource.org/license/mit) (release). SG-Bot dataset / plate/plate_4 (MIT release) | Texture by Google Research / Room_Essentials_Salad_Plate_Turquoise (CC BY 4.0)
- `knife` (knife-1-1) · `objaverse:obj:knife:4` · [RoboCasa / Objaverse](https://huggingface.co/datasets/robocasa/robocasa-assets/tree/main) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) (release). RoboCasa robocasa-assets / Objaverse / knife_4 (CC-BY-4.0 release)

The Google Research textures named above are licensed separately under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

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
