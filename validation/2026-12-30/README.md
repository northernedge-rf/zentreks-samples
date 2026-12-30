# ZENTREKS native CAD validation

**30 December 2026 · ZENTREKS development build 1613 · Windows 11 x64**

Four native projects opened in the desktop application. NEGK rebuilt and validated all 21 bodies. After applying the models to the project, saving copies and reopening them, the body counts, surface areas and volumes still matched. **All three STEP imports failed.** The native sleeve and the imported sleeve are separate tests.

[Measured results and input hashes](results.json) · [Raw CPU timings](mass-repeat.json) · [File checksums](SHA256SUMS) · [Baseline commit](https://github.com/northernedge-rf/zentreks-samples/commit/f699c092cdba7e5361a2a1ebf199aa76890ca308)

![ZENTREKS displaying two races and sixteen rollers in the native NEGK part workspace](roller-study.png)

## Open a project and reproduce the checks

1. Download a linked project below. Open the file in ZENTREKS on Windows and enter the NEGK part workspace. The saved component definitions rebuild there. The general sketch body counter can be zero before the workspace loads.
2. Check the component tree, validation verdict and dimensions in millimetres. Use **Area / Volume** on each component and sum the values for the roller study.
3. Choose **Apply to Project**, save a separate copy, close it, reopen it and repeat. Keep the original as the control. Compare full-precision values with the JSON file. The desktop may round the displayed numbers.

| Native project | Bodies | Volume (mm³) | Surface area (mm²) | Reopen |
|---|---:|---:|---:|---|
| [Thin Wall Sleeve](../../native/Thin-Wall-Sleeve.vforge) | 1 | 1,502.937925 | 15,104.526151 | Pass |
| [Fork Plate](../../native/Fork-Plate.vforge) | 1 | 49,520.000000 | 11,920.274170 | Pass |
| [Stepped Hub](../../native/Stepped-Hub.vforge) | 1 | 46,369.907567 | 14,099.467829 | Pass |
| [Roller Study](../../native/Roller-Study.vforge) | 18 | 52,957.701698 | 25,225.983699 | Pass |

These are new synthetic examples. The automated check used the ZENTREKS document loader, desktop part workspace and its body measurement routines. It required VALID, structural consistency, successful geometry rebuild and agreement with independent dimensional formulas to relative tolerance 1e-9 or absolute tolerance 1e-8. It did not calculate properties from the display mesh. Files store model definitions for the part workspace. They contain no application binaries or implementation source.

### Reference dimensions

- **Thin Wall Sleeve** uses a 60 mm OD, 59.6 mm ID and 40 mm length. Its 0.2 mm wall tests the difference between nearly equal radii. The analytical volume is π × (30² − 29.8²) × 40.
- **Fork Plate** starts as an 80 × 60 mm profile. Subtract a 40 × 42 mm opening and two 5 × 5 mm right triangles, then extrude 16 mm. The section area is 3,095 mm². Surface area equals twice that area plus the perimeter times the depth.
- **Stepped Hub** revolves a closed profile about Z. Outer radii are 36, 24 and 18 mm over successive lengths of 6, 14 and 10 mm, with a 12 mm bore radius throughout. Sum annular volumes. Include the shoulders and bore wall in the surface.
- **Roller Study** has two 16 mm tall rings with inner/outer radii of 34/40 and 17/24 mm. Sixteen rollers of radius 4.8 mm and length 14 mm occupy a 29 mm pitch radius. Sum the disjoint cylinders and rings. This is a geometry and clearance example. No load, contact, service life or manufacturing approval is implied.

The original [Practice Disc](../../Practice%20Disc.vforge) also loaded and retained its R20 circle after saving and reopening. The file has one sketch and zero solids.

## STEP import failures

The three original inputs passed the published SHA-256 checks. The development solid importer rejected each on its first attempt with “STEP topology not supported or inconsistent.” No solid was accepted, so imported volume, area, bounds and successful solve times remain unavailable.

| Input | FACE_BOUND records | Explicit FACE_OUTER_BOUND records | Outcome |
|---|---:|---:|---|
| [thin-wall-sleeve.step](../../thin-wall-sleeve.step) | 6 | 0 | Rejected |
| [tangent-fillet-block.step](../../tangent-fillet-block.step) | 10 | 0 | Rejected |
| [boolean-perforated-plate.step](../../boolean-perforated-plate.step) | 70 | 0 | Rejected |

The failing importer check expects a designated outer boundary. These fixtures use generic face bounds. This identifies the first incompatibility. It does not establish that the files are invalid or that a single change would make them import successfully. A follow-up should determine boundary containment geometrically, reject ambiguous loops and rerun all three files against the published references.

On Windows, automatic line-ending conversion also changed all three fixture byte lengths in the first checkout. The repository now treats STEP and native project files as byte-preserved data. Use a fresh checkout and run the existing verifier from the repository root. It checks fixture bytes and historical timing statistics. It does not execute the desktop tests.

## CPU mass properties

The [published method](../../method.txt) ran against both implementations on identical input hashes. The test checked volume, centre of mass and inertia on every run with relative tolerance 1e-9 and absolute tolerance 1e-10. Each case used four warmups and 20 alternating-order timed runs. Lower times are faster.

| Triangles | ZENTREKS median ms | Trimesh median ms | ZENTREKS p95 ms | Trimesh p95 ms |
|---:|---:|---:|---:|---:|
| 12 | 0.638 | 1.948 | 0.878 | 3.897 |
| 192 | 6.985 | 2.584 | 9.800 | 4.168 |
| 1,728 | 64.721 | 7.271 | 104.193 | 8.978 |
| 6,912 | 266.651 | 27.017 | 351.470 | 33.245 |

ZENTREKS was faster on the smallest case. Trimesh was faster on the other three. Other regression and encoding processes were active. These timings describe that run only. Do not compare them directly to an idle machine or infer a version-to-version speed change.

The tests ran on an Intel Core i7-9750H, GTX 1660 Ti, Windows 11 Home build 26300 and 16 GB RAM, with Python 3.14.7, NumPy 2.5.5, SciPy 1.18.1 and Trimesh 4.7.4. The private adapter is required for the two-engine timing run. The shipping installer, licensing, viewport FPS and end-user installation were outside this validation.
