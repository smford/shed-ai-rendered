# Furnished Workshop & Future Sleeping-Accommodation Compliance Simulation

This directory contains a dedicated copy of the `8000 × 4000 × 3000 mm` UK garden outbuilding model and prompt, extended to simulate furnishing and verify full compliance with **UK Building Regulations for future sleeping accommodation (Granny Annex conversion)**.

> The unfurnished structural shell & core remains untouched in the repository root ([`../uk-garden-outbuilding.igz`](../uk-garden-outbuilding.igz) and [`../PROMPT.md`](../PROMPT.md)).

![Furnished Plan Cutaway](docs/renders/01_furnished_plan_cutaway.png)

---

## Stage 1 Complete — Bathroom Sanitaryware (`2100 × 1200 mm`)

Modelled on 4 dedicated BIM layers (`27_Bath_Shower_Enclosure` through `30_Bath_Services_PartF`, bringing the model to **984 component groups across 30 BIM layers**):

| Bathroom Plan & Interior Views | |
| :---: | :---: |
| ![Shower & Vanity Eye-Level](docs/renders/04_bathroom_eye_level.png) | ![WC & Concealed Flush Plate](docs/renders/05_bathroom_wc_view.png) |
| ![3D Bathroom Cutaway](docs/renders/02_bathroom_3d_cutaway.png) | ![Shower Enclosure & Rainfall Head](docs/renders/03_bathroom_vanity_wc_cutaway.png) |

### Verified UK Building Regulations Compliance (Bathroom — Sleeping Accommodation Ready)

| Regulation / Standard | Requirement for Sleeping Accommodation | Modelled Specification & Verified Clearance | Status |
| :--- | :--- | :--- | :---: |
| **Approved Doc M4(1)** *(Diagram 1.3 — WC Frontal Access)* | `≥ 750 mm` clear in front of WC pan | **`780 mm`** clear (`X = 1069` shower glass to `X = 1849` WC front) via `520 mm` back-to-wall pan + `80 mm` concealed cistern inside `106 mm` Right partition stud cavity | PASS |
| **Approved Doc M4(1)** *(Diagram 1.3 — WC Side Clearance)* | `≥ 450 mm` clear from WC centreline to walls/obstructions | **`480 mm`** to rear wall (`Y = 3251..3731`), **`720 mm`** to front wall, **`460 mm`** to vanity front (`Y = 2791`) — **`750 × 900 mm` WC zone 100% unobstructed** | PASS |
| **Approved Doc M4(1)** *(Door Swing & Width)* | Non-inward swing (outward/sliding) + `≥ 750 mm` clear opening | Pocket sliding door (zero inward swing); `762 mm` clear opening *(requires flush-retract pocket kit; see upgrade note below)* | PASS* |
| **BS 6465-2** *(Basin Activity Zone)* | `≥ 700 mm` clear standing space in front of basin | `450 × 260 mm` floor-standing vanity on front partition (`X = 1115..1565`, rim `820 mm` above FFL) → **`940 mm`** clear standing space (`Y = 2791..3731`) | PASS |
| **Approved Doc G** *(Water Efficiency & Hot Water Safety)* | `≤ 125 L/person/day` + anti-scald control | Dual-flush `4 / 2.6 L` concealed cistern, `≤ 6 L/min` aerated mono basin mixer, TMV2/TMV3 thermostatic shower mixer | PASS |
| **Approved Doc F** *(Bathroom Ventilation)* | `≥ 15 L/s` intermittent extract + `≥ 7600 mm²` door undercut | `15 L/s` rear-wall extract fan (`X = 1700, Z = 2331`) with `100 mm` duct & anthracite external cowl + **`10 mm` door undercut** (`762 × 10 = 7620 mm²`) | PASS |
| **Approved Doc K** *(Glazing Safety)* | Safety glazing in shower screens | `8 mm` BS EN 12150 toughened sliding glass enclosure (`1950 mm` high, `262–346 mm` clear below sloped roof joists) | PASS |
| **Approved Doc P / BS 7671** *(Section 701 Electrical Zones)* | Non-IPX4 accessories outside Zone 2 (`> 600 mm` from shower) | Extract fan sited `631 mm` horizontally clear of shower enclosure (**Outside Zones**); `525 mm` solid left service wall (`X = 269..794`) for recessed feeds | PASS |

### Whole-Building Items to Track for Future Sleeping-Accommodation Conversion
1. **Pocket Door Leaf Upgrade Option (`M4(1)`):** A `762 mm` (`2'6"`) pocket door clears `750 mm` only when fitted with a flush-retract pocket cassette and recessed edge pull (leaving zero proud leaf). Upgrading to an **`838 mm` (`2'9"`) leaf** gives `~810 mm` clear even with a standard protruding door stop, while still leaving `373 mm` of solid service wall on the left.
2. **Part B Fire Safety (Surface Spread of Flame & Detection):** Raw OSB3 is Euroclass `D-s2,d0`, which satisfies small rooms `≤ 4 m²` (the `2.52 m²` bathroom), whereas a habitable sleeping room `> 4 m²` requires Euroclass `C-s3,d2` on walls/ceilings (achievable via a clear Class B/C intumescent lacquer on the OSB3 walls, or plasterboard) plus interlinked mains LD2 smoke/heat detection.
3. **Part H Drainage (Foul & Surface Water):** Connect WC, basin, and shower to an approved foul drain (gravity soil pipe or BS EN 12050 pumping/macerator station) and provide a **BRE Digest 365 soakaway** (`≥ 5 m` from buildings) for the `32.36 m²` (`> 25 m²`) roof catchment.
4. **Part M4(1) Step-Free Entrance Approach:** Pair the `22 mm` low-profile French door threshold with an external ramped landing (`≤ 1:12` gradient, `1200 × 1200 mm` level landing) up to FFL `Z = 231 mm`.
5. **Planning & Building Control:** Converting from Class 6 workshop/gym to sleeping accommodation requires a Change of Use / Full Building Regulations application (including Part O overheating assessment for the large south/front glazing if facing south/west).

---

## Contents
- [`uk-garden-outbuilding.igz`](uk-garden-outbuilding.igz) — Live IngeTrazo furnished model (30 BIM layers, 984 component groups).
- [`PROMPT.md`](PROMPT.md) — Updated master prompt including Task 8 (furnished habitable-compliant bathroom).
- [`exports/uk-garden-outbuilding-furnished.glb`](exports/uk-garden-outbuilding-furnished.glb) — Exported 3D glTF binary model.
- [`scripts/add_furnished_bathroom_ingetrazo.py`](scripts/add_furnished_bathroom_ingetrazo.py) — Standalone IngeTrazo script that adds the M4(1)/Part G/Part F bathroom fit-out onto the shell model.
- [`docs/renders/`](docs/renders/) — Plan cutaway, 3D cutaways, and eye-level interior verification renders.
