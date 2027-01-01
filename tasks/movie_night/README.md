# Set out snacks and remotes for movie night

Stand the two tubes and the small snack package in the back row. Turn both
remotes buttons up and match the front row of drinks, phone and controls. The image
distinguishes the logo directions, the relative gaps and the ends of the remotes.

Use the standard Franka view and the 900 second clock. The scene is adapted from
OrganizeIt oi_0502 using the reviewed As Pictured Set B messy and tidy transforms.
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

The two identical chip tubes may trade places. Maximize the count in tolerance first, then the sum of their scores.

## Geometry and sources

Dimensions below are mesh extents along the local stable axes. Masses and
friction are estimates for tabletop objects, with lightweight or partly empty
packaging. Rigid approximations include closed tools, fixed lids and other parts
that move together. The simulation uses the stock solver. Textures were
downsampled and JPEG encoded. Dense surfaces were decimated with UVs and normals.
Collision parts are convex pieces from the Newton export.

| Object | Size in mm | Mass in g | Friction | Convex parts | Equivalent rotations |
| --- | --- | ---: | ---: | ---: | --- |
| tv_remote | 60.3 × 189.9 × 35.7 | 105 | 0.85 | 4 | identity only |
| phone | 61.5 × 148.3 × 11.5 | 140 | 0.65 | 1 | 180° about z |
| chip_can | 70.8 × 71.2 × 210.0 | 110 | 0.65 | 5 | identity only |
| drink_carton | 49.3 × 58.3 × 150.0 | 155 | 0.65 | 2 | identity only |
| airconditioner_remote | 48.6 × 124.7 × 23.7 | 86 | 0.85 | 3 | identity only |
| chip_can_2 | 70.8 × 71.2 × 210.0 | 110 | 0.65 | 5 | identity only |
| snack_box | 72.1 × 71.3 × 121.1 | 98 | 0.65 | 12 | identity only |
| milktea | 84.3 × 84.3 × 136.3 | 164 | 0.65 | 16 | identity only |
| can_drink | 52.8 × 52.9 × 134.4 | 185 | 0.65 | 17 | any about z |
| snack_box_2 | 207.3 × 57.2 × 58.0 | 95 | 0.65 | 4 | identity only |

### Credits

Source and attribution follow the [OrganizeIt asset register](https://huggingface.co/datasets/JunshanHuang/OrganizeIt-Dataset/blob/main/asset_licenses.csv).
Where a row says release, the listed credit and terms apply to the distribution.
The [dataset notices](https://huggingface.co/datasets/JunshanHuang/OrganizeIt-Dataset/blob/main/NOTICES.md)
describe the limits of attribution for individual upstream meshes. Trademarks
belong to their respective owners.

- `tv_remote` (tv_remote-1-1) · `robotwin:glb:079_remotecontrol:6` · [RoboTwin 2.0](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/tree/main) · [MIT](https://opensource.org/license/mit) (release). RoboTwin 2.0 / 079_remotecontrol:6 (MIT release)
- `phone` (phone-1-1) · `robotwin:glb:077_phone:1` · [RoboTwin 2.0](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/tree/main) · [MIT](https://opensource.org/license/mit) (release). RoboTwin 2.0 / 077_phone:1 (MIT release)
- `chip_can` (chip_can-1-1) · `robotwin:urdf:chip_can:003` · [RoboTwin 2.0](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/tree/main) · [MIT](https://opensource.org/license/mit) (release). RoboTwin 2.0 / objaverse/chip_can/003 (MIT release)
- `drink_carton` (drink_carton-1-1) · `objaverse:obj:boxed_drink:5` · [RoboCasa / Objaverse](https://huggingface.co/datasets/robocasa/robocasa-assets/tree/main) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) (release). RoboCasa robocasa-assets / Objaverse / boxed_drink_5 (CC-BY-4.0 release)
- `airconditioner_remote` (airconditioner_remote-1-1) · `robotwin:urdf:remote:002` · [RoboTwin 2.0](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/tree/main) · [MIT](https://opensource.org/license/mit) (release). RoboTwin 2.0 / objaverse/remote/002 (MIT release)
- `chip_can_2` (chip_can-2-1) · `robotwin:urdf:chip_can:003` · [RoboTwin 2.0](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/tree/main) · [MIT](https://opensource.org/license/mit) (release). RoboTwin 2.0 / objaverse/chip_can/003 (MIT release)
- `snack_box` (snack_box-1-1) · `robotwin:urdf:snack_box:047` · [RoboTwin 2.0](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/tree/main) · [MIT](https://opensource.org/license/mit) (release). RoboTwin 2.0 / objaverse/snack_box/047 (MIT release)
- `milktea` (milktea-1-1) · `objaverse:obj:coffee_cup:12` · [RoboCasa / Objaverse](https://huggingface.co/datasets/robocasa/robocasa-assets/tree/main) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) (release). RoboCasa robocasa-assets / Objaverse / coffee_cup_12 (CC-BY-4.0 release)
- `can_drink` (can_drink-1-1) · `robotwin:urdf:can:017` · [RoboTwin 2.0](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/tree/main) · [MIT](https://opensource.org/license/mit) (release). RoboTwin 2.0 / objaverse/can/017 (MIT release)
- `snack_box_2` (snack_box-2-1) · `robotwin:urdf:snack_box:034` · [RoboTwin 2.0](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/tree/main) · [MIT](https://opensource.org/license/mit) (release). RoboTwin 2.0 / objaverse/snack_box/034 (MIT release)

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
