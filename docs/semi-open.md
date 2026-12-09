# Semi-open Fold · forward pivot study

The controller, detachable front keeper and assumed hand support line retain their Fold positions. The screen and pivot move 25 mm towards the player in every pose. Two outboard pivot seats, 176 mm apart, carry the lid through short side walls into a low rear crossmember. A thin partial deck joins those walls to the underside rails. The rear grip tips, front face and central underside stay open. The moving lid uses the original perimeter and four corner retainers, with separate outboard hinge necks in place of its full-width spine.

## Same-grip comparison
Both calculations use identical device masses, material densities, support line and gravity. The rear structure adds approximately 59 g of full-solid PETG equivalent. The revised moving frame saves approximately 23 g. This increases the overall estimate from 1.221 to 1.257 kg, excluding unmodelled fasteners, liners and torque hardware.

| Opening | Original wrist moment, both hands | Forward pivot |
|---|---:|---:|
| 90° | 0.761 Nm | 0.555 Nm |
| 105° | 0.928 Nm | 0.721 Nm |
| 120° | 1.065 Nm | 0.858 Nm |

At 105° the estimated horizontal distance from the combined CG to the assumed hand line decreases from 77.4 to 58.5 mm. Wrist moment decreases by 22%. Required static hinge holding torque is almost unchanged at 0.43 Nm for the pair. The wrist estimate is independent of the hinge bearing reaction. In the closed pose the lid projects 25 mm farther towards the player; the moment at the same hand line increases from 0.183 to 0.385 Nm.

## Reproduce and inspect
From the repository root with the documented CadQuery environment:
```sh
PYTHONPATH=src python -m deck_pro.fold --semi-open /path/to/SC_solid_stp_20260429.stp exports/semi-open
python -m pytest -q
```

[STEP and separate meshes](../exports/semi-open) · [Measured neutral-shell gaps](../exports/semi-open/clearance.csv) · [Load cases](../exports/semi-open/balance.csv) · [Original Fold](fold.md)

Grip comfort, finger clearance behind the triggers, antenna keep-outs and thermal behaviour require physical checks. The neutral CAD shell excludes articulated button and stick travel. The base still needs fitted liners, mechanical stops and rated metal torque hinges before load testing with an inert tablet. No hardware strength or reliable capture under real hand loads has been demonstrated. Valve controller exterior by Valve Corporation, transformed for the combined assembly and preview, CC BY-NC-SA 4.0. See the [license](../exports/fold/Valve-license.txt).

## Collision checks

The minimum lid-to-controller gap was 6.041 mm at closure and 10.254 mm at 105°. Seven sampled poses cover 0° through 135°. The lower saddle has 1.422 mm of clearance and the front keeper 1.882 mm. The separate articulation test compares the lid frame and tablet against both lower housing components in 5° steps. The side walls occupy space beside the shoulder buttons; the remaining hand space is visible in the [underside view](../exports/previews/semi-open-underside.png).
