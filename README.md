# ZENTREKS samples and engineering benchmarks

**Northern Edge Robotics & Fabrication** — ZENTREKS is a proprietary local-first multidisciplinary CAD and engineering desktop application powered by NEGK, for Windows x64.

[Download ZENTREKS Core and start a 30-day trial](https://northernedgerobotics.ca/zentreks#download) · [Learning Centre](https://northernedgerobotics.ca/learn/zentreks/) · [Published benchmark measurements and real viewport recording](https://northernedgerobotics.ca/zentreks#benchmarks) · [Report an issue](https://github.com/northernedge-rf/zentreks-samples/issues)

No executable, customer model, internal kernel source, activation credentials or unreleased product files are included here. Inspect the files before installing; a payment card is not required for the trial. Internet access is required for trial activation and revalidation.

## Native ZENTREKS projects and measured results

[Open the 30 December validation report](validation/2026-12-30/README.md) for native files, a desktop screenshot, reference dimensions, raw timings and reproduction steps.

[Thin Wall Sleeve](native/Thin-Wall-Sleeve.vforge) · [Fork Plate](native/Fork-Plate.vforge) · [Stepped Hub](native/Stepped-Hub.vforge) · [Roller Study](native/Roller-Study.vforge)

Development build 1613 rebuilt 21 native bodies across four projects and preserved their measured properties after reopening. The three independent STEP fixtures passed checksum verification but failed solid import. The report records both outcomes.

## Evaluation inputs

| File | What to inspect |
|---|---|
| [Practice Disc.vforge](Practice%20Disc.vforge) | Published native ZENTREKS Learning Centre project |
| [thin-wall-sleeve.step](thin-wall-sleeve.step) | 60 mm outer diameter, 59.6 mm inner diameter, 40 mm length; 0.2 mm nominal radial wall |
| [tangent-fillet-block.step](tangent-fillet-block.step) | 60 × 40 × 12 mm block with R5 vertical edge blends |
| [boolean-perforated-plate.step](boolean-perforated-plate.step) | 100 × 70 × 12 mm plate with 20 patterned holes, intersecting slot and bore |

The three STEP models are **new synthetic benchmark inputs generated independently using CadQuery 2.7.0 / Open CASCADE**, not ZENTREKS exports. Each was exported, re-imported, verified as a single valid solid, and compared to its original volume. [The fixture manifest](fixture-manifest.json) records file SHA-256 hashes, reference volume, surface area and bounding dimensions. No ZENTREKS import, Boolean solve, export, tolerance or run-time outcome has yet been established for these STEP fixtures. We welcome reproducible reports; please name the application/build and distinguish input import from geometry operations.

```sh
python verify_evidence.py
# Optional independent regeneration (requires CadQuery 2.7.0):
python generate_step_fixtures.py
```

Regenerated STEP export bytes may differ because headers contain creation timestamps. Compare geometric results and reference tolerances rather than demanding identical exported-file hashes across runs. For the published fixtures, the recorded hashes must match exactly.

## Published development benchmark — December 28, 2026

Test system: Intel Core i7-9750H, GTX 1660 Ti, 16 GB RAM, Windows 11. This is a single-system development experiment, **not a benchmark of the current shipping installer** and not a certification of all geometry workloads. The raw data and method are included.

### CPU mass properties — median milliseconds (lower is better)

| Mesh triangles | ZENTREKS dev 1539 | Trimesh |
|---:|---:|---:|
| 12 | 0.276 | 0.650 |
| 192 | 3.444 | 0.925 |
| 1,728 | 33.958 | 2.818 |
| 6,912 | 162.591 | 11.530 |

The smallest mesh favored ZENTREKS; Trimesh was faster on the three denser meshes. Both calculated the benchmark's volume, center of mass and inertia within the test tolerances. Twenty timed repetitions per model followed four warmups. [Raw CPU results](mass.json) · [Test method](method.txt) · [Follow-up development retest](retest.json).

The method includes a reference comparison using Trimesh. Re-running the proprietary native adapter requires the internal development environment; it is not part of this repository, so the original comparative experiment cannot be independently repeated in full from this repository alone.

### Viewport orbit — development build 1539

| Display mode | Average FPS | p95 frame time (ms) |
|---|---:|---:|
| Solid | 81.4 | 17.0 |
| Shaded | 75.0 | 18.0 |
| Wireframe | 63.4 | 25.1 |
| X-ray | 73.5 | 18.9 |
| Solid again | 71.1 | 20.2 |

Three solids; 7,212 triangles; 1059 × 626 viewport. One scripted orbit pass with a screen recording and telemetry enabled. Different models, hardware, settings and frame synchronization will affect results. [Raw viewport logs](viewport.json) · [Full recording](https://releases.northernedgerobotics.ca/benchmarks/2026-12-28-z1539/zentreks-gtx1660ti.mp4).

## Report reproducible results

Use [Issues](https://github.com/northernedge-rf/zentreks-samples/issues) for bugs, fixture reports and feature requests. See [CONTRIBUTING.md](CONTRIBUTING.md) for the information to include. **Never post customer or proprietary geometry, licence keys, private logs or credentials.** Contact engineering privately at [Northern Edge](https://northernedgerobotics.ca/contact.html) when a report contains confidential information.

Copyright Northern Edge Robotics & Fabrication. ZENTREKS and NEGK remain proprietary. This public repository does not release the application or kernel source, and does not grant an open-source licence to the proprietary product.
