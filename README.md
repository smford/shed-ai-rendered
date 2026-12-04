# UK Garden Outbuilding — 3D Parametric BIM/CAD Model

Component-level 3D parametric architectural model of an **`8000 × 4000 × 3000 mm`** UK garden outbuilding (**Hobby Workshop & Home Gym**, future-proofed for a **Granny Annex** conversion), engineered to CIAT architectural detailing standards and constructed in **IngeTrazo**.

![Exterior Front Isometric](docs/renders/01_exterior_front_iso.png)

## Key Project Metrics
| Parameter | Verified Value | Compliance / Note |
| :--- | :--- | :--- |
| **External Footprint** | `8000 mm (X) × 4000 mm (Y)` | `32.00 m²` gross external area |
| **Net Internal Floor Area** | `7462 mm × 3475 mm =` **`25.93 m²`** | Strictly `< 30 m²` UK Building Regulations Class 6 threshold |
| **Maximum Roof Height** | **`3000 mm`** (`Z = 3.000 m` at front edge `Y = 0`) | Continuous `4.0°` monopitch falling `280 mm` to `Z = 2720 mm` at rear (`Y = 4000`) |
| **Finished Floor Level (FFL)** | **`Z = 231 mm`** | `50 mm` air gap + `3 mm` pest barrier + `106 mm` LGSF + `50 mm` PIR + `22 mm` Egger Protect |
| **Boundary Setbacks** | `1000 mm` Left (`X = -1000`), Right (`X = 9000`), Rear (`Y = 5000`) | **`890 mm` (`89 cm`)** verified clearance from `110 mm` rear gutter (`Y = 4110`) to rear boundary |
| **Bathroom Enclosure** | **`1200 mm × 2100 mm`** (`2.52 m²` internal clear) | Back-left corner, `142 mm` partition with `762 × 1981 mm` pocket sliding door & `525 mm` rear service wall |
| **BIM Model Complexity** | **927 modelled component groups** across **26 BIM layers** | Zero clashes; every structural/thermal/cladding layer toggleable |

---

## Visual Verification Plates

| Front Orthographic Elevation | Rear Isometric & Gutter Clearance (`890 mm`) |
| :---: | :---: |
| ![Front Elevation](docs/renders/02_exterior_front_elevation.png) | ![Rear Isometric](docs/renders/03_exterior_rear_iso.png) |

| Interior — Bathroom Partition & Pocket Door | Interior — Front Glazing, Skirting (`50 mm` gap) & Unlined Ceiling |
| :---: | :---: |
| ![Interior Bathroom](docs/renders/04_interior_bathroom_pocket_door.png) | ![Interior Front](docs/renders/05_interior_front_elevation.png) |

### Architectural Plan Cutaway (Roof Layers Hidden)
![Plan Cutaway](docs/renders/06_plan_cutaway.png)

---

## Repository Contents
- [`docs/SPECIFICATION_AND_COMPLIANCE.md`](docs/SPECIFICATION_AND_COMPLIANCE.md) — Complete CIAT dimensional verification table, 26-layer BIM schedule, Bill of Quantities / Material Schedule, thermal build-ups, and UK Building Regulations compliance report (Parts A, B, F, K, L, M & `< 30 m²` threshold).
- [`exports/uk-garden-outbuilding.glb`](exports/uk-garden-outbuilding.glb) — Full 3D glTF binary export with materials and glazing transparency.
- [`scripts/build_outbuilding_ingetrazo.py`](scripts/build_outbuilding_ingetrazo.py) — Self-contained parametric Python script to regenerate the complete 26-layer model inside IngeTrazo.
- [`docs/renders/`](docs/renders/) — High-resolution exterior, interior, elevation, and plan-cutaway renders exported directly from IngeTrazo.

> **Note on Native `.igz` Document Saving:** The live IngeTrazo window currently has MCP bridge saving disabled (`saving_allowed: false`). To save the native `.igz` file directly into this repository, press `Cmd+S` in IngeTrazo (or enable *"Allow the agent to save the document"* in IngeTrazo's AI tab) and save to `uk-garden-outbuilding.igz`.
