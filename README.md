# UK Garden Outbuilding — 3D Parametric BIM/CAD Model

Component-level 3D parametric architectural model of an **`8000 × 4000 × 3000 mm`** UK garden outbuilding (**Hobby Workshop & Home Gym**, future-proofed for a **Granny Annex** conversion), engineered to CIAT architectural detailing standards and constructed in **IngeTrazo**.

**Live Interactive 3D Showcase (GitHub Pages):** [https://stephenford.org/shed-ai-rendered/](https://stephenford.org/shed-ai-rendered/) *(auto-deployed on push to `main` via [`.github/workflows/pages.yml`](.github/workflows/pages.yml))*

![Exterior Front Isometric](docs/renders/01_exterior_front_iso.png)

## Key Project Metrics
| Parameter | Verified Value | Compliance / Note |
| :--- | :--- | :--- |
| **External Footprint** | `8000 mm (X) × 4000 mm (Y)` | `32.00 m²` gross external area |
| **Net Internal Floor Area** | `7462 mm × 3475 mm =` **`25.93 m²`** | Strictly `< 30 m²` UK Building Regulations Class 6 threshold |
| **Maximum Roof Height** | **`3000 mm`** (`Z = 3.000 m` at front edge `Y = 0`) | Continuous `4.0°` monopitch falling `280 mm` to `Z = 2720 mm` at rear (`Y = 4000`) |
| **Finished Floor Level (FFL)** | **`Z = 231 mm`** | `50 mm` air gap + `3 mm` pest barrier + `106 mm` LGSF + `50 mm` PIR + `22 mm` Egger Protect |
| **Boundary Setbacks** | `1000 mm` Left (`X = -1000`), Right (`X = 9000`), Rear (`Y = 5000`) | **`890 mm` (`89 cm`)** verified clearance from `110 mm` rear gutter (`Y = 4110`) to rear boundary |
| **Bathroom Enclosure** | **`2100 mm (X) × 1200 mm (Y)`** (`2.52 m²` internal clear) | Back-left corner (long side along rear wall), `142 mm` partitions with `762 × 1981 mm` pocket sliding door in front wall & `525 mm` left service wall |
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
- [`PROMPT.md`](PROMPT.md) — Updated master CIAT 3D BIM/CAD build prompt with verified coordinates and re-oriented bathroom specification.
- [`uk-garden-outbuilding.igz`](uk-garden-outbuilding.igz) — Native IngeTrazo 3D BIM/CAD model (plain JSON format for Git version control, with 26 BIM layers and 927 component groups).
- [`docs/SPECIFICATION_AND_COMPLIANCE.md`](docs/SPECIFICATION_AND_COMPLIANCE.md) — Complete CIAT dimensional verification table, 26-layer BIM schedule, Bill of Quantities / Material Schedule, thermal build-ups, and UK Building Regulations compliance report (Parts A, B, F, K, L, M & `< 30 m²` threshold).
- [`exports/uk-garden-outbuilding.glb`](exports/uk-garden-outbuilding.glb) — Full 3D glTF binary export with materials and glazing transparency.
- [`scripts/build_outbuilding_ingetrazo.py`](scripts/build_outbuilding_ingetrazo.py) — Self-contained parametric Python script to regenerate the complete 26-layer model inside IngeTrazo.
- [`docs/renders/`](docs/renders/) — High-resolution exterior, interior, elevation, and plan-cutaway renders exported directly from IngeTrazo.
