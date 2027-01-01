# Arrange a toy car repair bench

Return the blue car to its wheels above the closed notebook. Stand the carton on its
narrow edge between the tall tube and the car. Turn the cup mouth up and put the
bristles toward the table, with the handle in front. The single camera view shows
which end of the car faces the tube, the orientation of the packaging, the gap beside
the marker, and the order and handedness of the three tools on the right.

Use the standard Franka view and the 900 second clock. The scene is adapted from
OrganizeIt oi_0477 using the reviewed As Pictured Set B messy and tidy transforms.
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
| toy_car | 48.2 × 105.2 × 32.1 | 65 | 0.85 | 17 | identity only |
| tape | 85.3 × 85.5 × 13.5 | 24 | 0.85 | 24 | any about z, 180° about y |
| pen | 17.9 × 153.9 × 19.7 | 17 | 0.85 | 2 | any about y |
| notebook | 126.7 × 190.0 × 18.7 | 150 | 0.65 | 2 | identity only |
| product_box | 129.8 × 16.9 × 65.6 | 55 | 0.65 | 1 | identity only |
| cup | 74.4 × 74.4 × 115.0 | 75 | 0.65 | 16 | identity only |
| small_hammer | 109.2 × 149.8 × 26.2 | 155 | 0.85 | 9 | identity only |
| chip_can | 71.9 × 71.2 × 235.8 | 125 | 0.65 | 7 | identity only |
| cleaning_brush | 80.8 × 245.3 × 23.6 | 65 | 0.85 | 7 | identity only |
| scissors | 58.6 × 180.0 × 7.2 | 58 | 0.85 | 9 | identity only |

### Credits

Source and attribution follow the [OrganizeIt asset register](https://huggingface.co/datasets/JunshanHuang/OrganizeIt-Dataset/blob/main/asset_licenses.csv).
Where a row says release, the listed credit and terms apply to the distribution.
The [dataset notices](https://huggingface.co/datasets/JunshanHuang/OrganizeIt-Dataset/blob/main/NOTICES.md)
describe the limits of attribution for individual upstream meshes. Trademarks
belong to their respective owners.

- `toy_car` (toy_car-1-1) · `robotwin:urdf:toy_car:011` · [RoboTwin 2.0](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/tree/main) · [MIT](https://opensource.org/license/mit) (release). RoboTwin 2.0 / objaverse/toy_car/011 (MIT release)
- `tape` (tape-1-1) · `robotwin:urdf:tape:004` · [RoboTwin 2.0](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/tree/main) · [MIT](https://opensource.org/license/mit) (release). RoboTwin 2.0 / objaverse/tape/004 (MIT release)
- `pen` (pen-1-1) · `robotwin:glb:058_markpen:2` · [RoboTwin 2.0](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/tree/main) · [MIT](https://opensource.org/license/mit) (release). RoboTwin 2.0 / 058_markpen:2 (MIT release)
- `notebook` (notebook-1-1) · `robotwin:glb:092_notebook:1` · [RoboTwin 2.0](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/tree/main) · [MIT](https://opensource.org/license/mit) (release). RoboTwin 2.0 / 092_notebook:1 (MIT release)
- `product_box` (product_box-1-1) · `sgbot:obj:box:15` · [SG-Bot dataset](https://sites.google.com/view/sg-bot/dataset) · [MIT](https://opensource.org/license/mit) (release). SG-Bot dataset / box/box_15 (MIT release) | Texture by Google Research / Nestle_Raisinets_Milk_Chocolate_35_oz_992_g (CC BY 4.0)
- `cup` (cup-1-1) · `objaverse:obj:cup:2` · [RoboCasa / Objaverse](https://huggingface.co/datasets/robocasa/robocasa-assets/tree/main) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) (release). RoboCasa robocasa-assets / Objaverse / cup_2 (CC-BY-4.0 release)
- `small_hammer` (small_hammer-1-1) · `robotwin:glb:020_hammer:0` · [RoboTwin 2.0](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/tree/main) · [MIT](https://opensource.org/license/mit) (release). RoboTwin 2.0 / 020_hammer:0 (MIT release)
- `chip_can` (chip_can-1-1) · `robotwin:urdf:chip_can:007` · [RoboTwin 2.0](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/tree/main) · [MIT](https://opensource.org/license/mit) (release). RoboTwin 2.0 / objaverse/chip_can/007 (MIT release)
- `cleaning_brush` (cleaning_brush-1-1) · `robotwin:glb:083_brush:3` · [RoboTwin 2.0](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/tree/main) · [MIT](https://opensource.org/license/mit) (release). RoboTwin 2.0 / 083_brush:3 (MIT release)
- `scissors` (scissors-1-1) · `objaverse:obj:scissors:4` · [RoboCasa / Objaverse](https://huggingface.co/datasets/robocasa/robocasa-assets/tree/main) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) (release). RoboCasa robocasa-assets / Objaverse / scissors_4 (CC-BY-4.0 release)

The Google Research textures named above are licensed separately under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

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
