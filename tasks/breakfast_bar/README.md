# Lay out toast and cereal at the breakfast bar

Set the bread on its plate to the left of the phone. Match the rows of
tableware and cartons. The goal shows the cereal panel, the axis of the milk
carton seam and the unequal offsets between the plate, mug, phone and bowl.

Use the standard Franka view and the 900 second clock. The scene is adapted from
OrganizeIt oi_0015 using the original As Pictured Set A messy and tidy transforms.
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
packaging. Each prop is a rigid body. Any lid, page, handle or button
moves with its parent object. The simulation uses the stock solver. Textures were
downsampled and JPEG encoded. Dense surfaces were decimated with UVs and normals.
Collision parts are convex pieces from the Newton export.

| Object | Size in mm | Mass in g | Friction | Convex parts | Equivalent rotations |
| --- | --- | ---: | ---: | ---: | --- |
| bread | 59.9 × 66.1 × 60.4 | 46 | 0.65 | 36 | 180° about z, 180° about y, 180° about x |
| plate | 199.3 × 199.3 × 25.3 | 238 | 0.65 | 50 | any about z |
| mug | 74.9 × 74.2 × 110.0 | 176 | 0.65 | 20 | any about z |
| phone | 61.5 × 148.3 × 11.5 | 163 | 0.85 | 1 | 180° about z |
| cereal_box | 37.7 × 119.1 × 145.0 | 112 | 0.65 | 1 | identity only |
| bowl | 147.9 × 149.8 × 80.6 | 184 | 0.65 | 64 | any about z |
| milk | 90.1 × 85.6 × 162.7 | 48 | 0.65 | 23 | 180° about z |

The rigid milk carton represents a nearly empty package (48 g including the
remaining contents). Its body exceeds the 80 mm jaw opening. The contact model
uses a 2.2 mm thick vertical seal at the top, with parallel sides extending
5 mm below the visible fold before the sloping shoulders start. This approximates
compression at the crease when pinched. The source mesh and outside dimensions
are unchanged apart from visual decimation. The reference picks up the seal
between both pads and carries the carton across the table.

### Credits

Source and attribution follow the [OrganizeIt asset register](https://huggingface.co/datasets/JunshanHuang/OrganizeIt-Dataset/blob/main/asset_licenses.csv).
Where a row says release, the listed credit and terms apply to the distribution.
The [dataset notices](https://huggingface.co/datasets/JunshanHuang/OrganizeIt-Dataset/blob/main/NOTICES.md)
describe the limits of attribution for individual upstream meshes. Trademarks
belong to their respective owners.

- `bread` (bread-1-1) · `robotwin:glb:075_bread:5` · [RoboTwin 2.0](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/tree/main) · [MIT](https://opensource.org/license/mit) (release). RoboTwin 2.0 / 075_bread:5 (MIT release)
- `plate` (plate-1-1) · `sgbot:obj:plate:4` · [SG-Bot dataset](https://sites.google.com/view/sg-bot/dataset) · [MIT](https://opensource.org/license/mit) (release). SG-Bot dataset / plate/plate_4 (MIT release) | Texture by Google Research / Room_Essentials_Salad_Plate_Turquoise (CC BY 4.0)
- `mug` (mug-1-1) · `robotwin:glb:021_cup:2` · [RoboTwin 2.0](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/tree/main) · [MIT](https://opensource.org/license/mit) (release). RoboTwin 2.0 / 021_cup:2 (MIT release)
- `phone` (phone-1-1) · `robotwin:glb:077_phone:1` · [RoboTwin 2.0](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/tree/main) · [MIT](https://opensource.org/license/mit) (release). RoboTwin 2.0 / 077_phone:1 (MIT release)
- `cereal_box` (cereal_box-1-1) · `objaverse:obj:cereal:0` · [RoboCasa / Objaverse](https://huggingface.co/datasets/robocasa/robocasa-assets/tree/main) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) (release). RoboCasa robocasa-assets / Objaverse / cereal_0 (CC-BY-4.0 release)
- `bowl` (bowl-1-1) · `sgbot:obj:bowl:4` · [SG-Bot dataset](https://sites.google.com/view/sg-bot/dataset) · [MIT](https://opensource.org/license/mit) (release). SG-Bot dataset / bowl/bowl_4 (MIT release) | Texture by Google Research / Cole_Hardware_Bowl_Scirocco_YellowBlue (CC BY 4.0)
- `milk` (milk-1-1) · `robotwin:glb:038_milk-box:0` · [RoboTwin 2.0](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/tree/main) · [MIT](https://opensource.org/license/mit) (release). RoboTwin 2.0 / 038_milk-box:0 (MIT release)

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
