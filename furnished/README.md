# Furnished Granny Annex & Future Sleeping-Accommodation Simulation

This directory contains a dedicated copy of the `8000 × 4000 × 3000 mm` UK garden outbuilding model and prompt, fully furnished as an **Option 1 Future Granny Annex** (**Back-Left Bathroom + `2400 mm` Rear Galley Kitchen + Open-Plan Living/Dining + Partitioned `9.04 m²` Double Bedroom**) and checked against **UK Building Regulations for sleeping accommodation**.

> The unfurnished structural shell & core remains untouched in the repository root ([`../uk-garden-outbuilding.igz`](../uk-garden-outbuilding.igz) and [`../PROMPT.md`](../PROMPT.md)).

![Full Granny Annex Plan Cutaway](docs/renders/01_furnished_plan_cutaway.png)

![3D Dollhouse Cutaway](docs/renders/08_annex_3d_dollhouse.png)

---

## Visual Verification Plates (**1,129 Component Groups across 36 BIM Layers**)

| Living, Dining & `2400 mm` Galley Kitchen | Double Bedroom (`9.04 m²`, UK Double Bed) |
| :---: | :---: |
| ![Living & Kitchen](docs/renders/06_living_kitchen_interior.png) | ![Double Bedroom](docs/renders/07_bedroom_interior.png) |

| Front-Left Lounge & Sofa Zone | Bathroom Shower & `400 mm` Vanity |
| :---: | :---: |
| ![Living Sofa View](docs/renders/09_living_sofa_view.png) | ![Bathroom Eye Level](docs/renders/04_bathroom_eye_level.png) |

| Bathroom WC & Concealed Flush Plate | `80 L` Slimline Unvented Cylinder & Part G3 Safety Group |
| :---: | :---: |
| ![Bathroom WC](docs/renders/05_bathroom_wc_view.png) | ![80L Cylinder & G3 Tundish](docs/renders/10_kitchen_hot_water_g3.png) |

| Rear Exterior Services (Part F Cowls & G3 `22 mm` Copper Discharge) | Bathroom 3D Cutaway (`838 mm` Pocket Door) |
| :---: | :---: |
| ![Rear Exterior Services](docs/renders/11_rear_services_g3_partf.png) | ![Bathroom 3D Cutaway](docs/renders/02_bathroom_3d_cutaway.png) |

---

## Space Allocation & Verified Dimensions (`25.93 m²` Net Internal)

| Zone | Clear Coordinates (mm) | Net Area | Key Fitted Components & Clearances |
| :--- | :--- | :---: | :--- |
| **Back-Left Bathroom** | `X = 269..2369` × `Y = 2531..3731` (`2100 × 1200`) | `2.52 m²` | `1200 × 800` sliding shower, `520 × 360` back-to-wall WC (`80 mm` concealed cistern), `400 × 260` floor-standing vanity, `838 mm` pocket door, `15 L/s` rear extract fan |
| **Partitioned Double Bedroom** | `X = 5130..7731` × `Y = 256..3731` (`2601 × 3475`) | **`9.04 m²`** | `100 mm` acoustic partition on solid `X = 5000..5350` pier, inward-swinging `838 mm` hinged door (`32 mm` clear of window), UK Double bed (`1450 × 2000` frame) with **`575 mm` walk-around on BOTH sides** + **`1475 mm`** clear at foot, `1200 × 550` wardrobe |
| **Rear Galley Kitchen & Open-Plan Living/Dining** | `X = 269..5030` (excl. bathroom box) | **`13.64 m²`** | `2400 mm` kitchen (`4 × 600` modules: sink back-to-back with bathroom, prep/drawers, oven+hob+`30 L/s` ducted hood, tall fridge-freezer), `1800 × 860` sofa, coffee table, `900 × 750` 2-seat dining table, `43"` TV + floating media unit |
| **Internal Partition Footprints** | Bathroom (`142 mm`) + Bedroom (`100 mm`) | `0.73 m²` | Total net internal envelope = **`25.93 m²`** (`< 30 m²` shell exemption while used as Workshop/Gym) |

---

## Verified UK Building Regulations Compliance (Sleeping-Accommodation Ready)

| Regulation / Standard | Statutory Requirement | Modelled Specification & Verified Compliance | Status |
| :--- | :--- | :--- | :---: |
| **Approved Doc B** *(Means of Escape — Inner Bedroom)* | Ground-floor bedroom off open-plan kitchen/living requires escape window (`≥ 0.33 m²`, `≥ 450 × 450 mm`, sill `≤ 1100 mm`) | Right Front Window (`1000 × 1905 mm`, sill `195 mm`) massively exceeds minimum *(fit easy-open side-hung egress hinge with keyless release)* | PASS |
| **Approved Doc B** *(Fire Detection — BS 5839-6)* | Interlinked mains Grade D1 Category LD2 alarms | Layer `35_PartB_Fire_Detection_LD2`: 1× Kitchen Heat Alarm + 1× Living Optical Smoke Alarm + 1× Bedroom Optical Smoke Alarm | PASS |
| **Approved Doc B** *(Surface Spread of Flame)* | `Euroclass C-s3,d2` wall/ceiling linings in habitable rooms `> 4 m²` | Raw OSB3 (`D-s2,d0`) passes inside `2.52 m²` bathroom; apply certified **clear Class B/C intumescent lacquer** to living/bedroom OSB3 (or plasterboard) on conversion | ACTION ON CONVERSION |
| **Approved Doc F** *(Ventilation)* | Kitchen `≥ 30 L/s` externally ducted hood (or `60 L/s` fan); Bathroom `≥ 15 L/s`; `≥ 7600 mm²` door undercuts | `30 L/s` kitchen hood (`700 mm` above hob) & `15 L/s` bathroom fan both duct straight out rear wall to anthracite cowls; **`10 mm` undercuts** on both `838 mm` doors (**`8,380 mm²`** each) + 7 front trickle vents | PASS |
| **Approved Doc G / G3** *(Hot Water & Sanitation)* | Dedicated kitchen sink, `≤ 125 L/person/day`, TMV scald control, G3 unvented safety group (`> 15 L`) | **Layer `36_HotWater_Unvented_80L_G3`:** `80 L` horizontal slimline electric unvented cylinder (`3 kW / 16 A`, `~140 L` mixed shower capacity), `8 L` potable expansion vessel, PRV manifold, visible air-gap tundish & `22 mm` copper D2 rear discharge (`Z = 140 mm` wall-turned elbow) + TMV2/3 shower mixer *(requires G3-certified installer)* | PASS |
| **Approved Doc K** *(Glazing Safety)* | Safety glazing in low-level windows, doors & shower enclosures | Part K safety glass on French doors, `195 mm`-sill windows, and `8 mm` toughened sliding shower enclosure | PASS |
| **Approved Doc M4(1) / M4(2)** *(Visitable Access)* | `≥ 750 mm` clear internal doors, outward/sliding WC door, `≥ 750 mm` WC frontal & `≥ 450 mm` side clearance, step-free entrance approach | `838 mm` doors (`~800–818 mm` clear) on bathroom & bedroom; WC has **`780 mm`** frontal, **`480 mm`** rear, and **`460 mm`** vanity clearances; pair `22 mm` French door threshold with external ramped landing (`≤ 1:12`) on conversion | PASS |
| **Approved Doc P / BS 7671** *(Sec. 701 Electrical Zones)* | Non-IPX4 accessories `> 600 mm` outside shower | Bathroom extract fan sited **`631 mm`** clear of shower (**Outside Zones**); `373 mm` solid left service wall | PASS |
| **Approved Doc H & O** *(Drainage & Overheating)* | Foul connection + BRE 365 soakaway (`> 25 m²` roof); Part O check if south/west glazed | Shared rear foul manifold (bathroom + kitchen sink); allow BRE 365 soakaway `≥ 5 m` from buildings for `32.36 m²` roof; check Part O solar control if front faces South/West | ACTION ON CONVERSION |

---

## Contents
- [`uk-garden-outbuilding.igz`](uk-garden-outbuilding.igz) — Live IngeTrazo furnished Granny Annex model (**36 BIM layers, 1,129 component groups**).
- [`PROMPT.md`](PROMPT.md) — Complete master build prompt including Tasks 8 & 9 (plus Option 1 `80 L` G3 hot water).
- [`exports/uk-garden-outbuilding-furnished.glb`](exports/uk-garden-outbuilding-furnished.glb) — Exported 3D glTF binary model.
- [`scripts/add_furnished_bathroom_ingetrazo.py`](scripts/add_furnished_bathroom_ingetrazo.py) — Standalone bathroom sanitaryware script.
- [`scripts/add_furnished_annex_living_bedroom_ingetrazo.py`](scripts/add_furnished_annex_living_bedroom_ingetrazo.py) — Standalone Option 1 bedroom partition, `2400 mm` galley kitchen, living/dining & Part B LD2 alarm script.
- [`scripts/add_hot_water_g3_80l_ingetrazo.py`](scripts/add_hot_water_g3_80l_ingetrazo.py) — Standalone Option 1 `80 L` slimline unvented hot water cylinder & Approved Document G3 safety assembly script.
- [`docs/renders/`](docs/renders/) — Complete suite of plan cutaways, 3D dollhouse cutaway, and eye-level interior verification renders.
