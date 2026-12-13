"""Generate accurate per-variant PROMPT.md files for all 5 dimensional variants (unfurnished & furnished)."""

from __future__ import annotations

import sys
from pathlib import Path

REPO_ROOT = Path("/Users/asc/git/shed-ai-rendered")
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from drawings_lib import HEIGHT_VARIANTS, HeightVariant  # noqa: E402

SUBTITLES = {
    "3.0m": "Compact garden proportion (8×4×3.0 m, 25.93 m² GIA) with 300 mm clerestories",
    "3.5m": "Elevated mid-loft volume (8×4×3.5 m, 25.93 m² GIA) with 600 mm clerestories & 3.01 m ceiling",
    "4.0m": "Dramatic studio-loft volume (8×4×4.0 m, 25.93 m² GIA) with 950 mm clerestories & 3.51 m ceiling",
    "8x4.5x3.5m": "Maximum sub-30 m² footprint (8×4.5×3.5 m, 29.66 m² GIA < 30 m²) with 20 ground screws & 150 mm roof joists",
    "8x5x3.5m": "Full 40 m² studio & NDSS 2-person double bedroom annex (8×5×3.5 m, 33.39 m² GIA > 30 m² mandatory BC)",
}


def render_prompt(v: HeightVariant, furnished: bool) -> str:
    mode_scope = (
        "2. **Modeling Scope (Furnished / Habitable-Ready Simulation):** Construct the complete structural shell & core (Tasks 1–7), then furnish the interior (Task 8+) to verify full compliance with **UK Building Regulations for future sleeping accommodation / Granny Annex conversion** (Approved Documents B, F, G, H, K, L, M4(1), P & BS 6465-2)."
        if furnished
        else "2. **Strict Modeling Scope:** Model **ONLY** the structural foundations, LGSF framing, insulation/membranes, battens, external cladding, roof panels/trims/gutter, doors/windows, internal OSB wall sheets, skirting, and full-height bathroom partition walls (with `838mm` pocket door). **Do NOT** model furniture, gym equipment, workbenches, sanitaryware, or electrical accessories."
    )

    h_front = int(v.max_h)
    h_rear = int(v.rear_eaves)
    ext_d = int(v.ext_d)
    bound_rear = int(v.bound_rear)
    int_y1 = int(v.int_y1)
    int_d = int(v.int_d)
    rw_y0 = int(v.rw_y0)
    rw_y1 = int(v.rw_y1)
    str_d = int(v.str_y1 - 132)
    roof_drop = int(round(v.ext_d * 0.07))
    z_jb_front = int(v.z_joist_bot(0.0))
    z_jb_rear = int(v.z_joist_bot(v.ext_d))
    front_j_132 = round(v.z_joist_bot(132.0), 1)
    front_j_238 = round(v.z_joist_bot(238.0), 1)
    rear_j_y0 = round(v.z_joist_bot(v.rw_y0), 1)
    rear_j_y1 = round(v.z_joist_bot(v.rw_y1), 1)
    transom_h = int(v.transom_h)
    cler_h = int(v.cler_h)
    cler_b = int(v.cler_b)
    cler_t = int(v.cler_t)
    fascia_bot = int(v.fascia_bot_front)
    frieze_h = int(v.upper_cedar_frieze)
    clr_front = int(v.clear_front)
    clr_rear = int(v.clear_rear)
    screw_ys_str = ", ".join(str(int(round(y))) for y in v.screw_ys)
    bath_y0 = int(v.bath_y0)
    bath_y1 = int(v.bath_y1)
    bath_pf0 = int(v.bath_part_front_y0)
    bath_pf1 = int(v.bath_part_front_y1)
    bath_clear_front = int(v.bath_part_front_y0 - 256)
    kit_y0 = int(v.int_y1 - 600)
    wc_cy = int(v.bath_y0 + 720)
    bc_threshold_note = (
        f"strictly `< 30 m²` Class 6 Building Control exempt footprint threshold (`{30.0 - v.gia_m2:.2f} m²` headroom)"
        if v.gia_m2 < 30.0
        else "exceeds `30 m²` Class 6 threshold → **Mandatory Full Building Regulations Approval** from day one"
    )

    extra_wall_note = (
        f"   * **Tall-Wall Lateral Restraint (`{v.tag}`):** Install continuous horizontal LGSF mid-height nogging rows at `Z = 1500mm` across all four external walls and full-height internal partitions to control stud slenderness."
        if h_front > 3000
        else "   * **Standard Stud Height (`3.0m`):** Full-height continuous C-studs between floor rim-beam and sloped roof ring-header / rear top plate."
    )
    extra_osb_note = (
        "   * **Two-Tier Vertical OSB3 Layout:** Because internal wall height exceeds standard `2440mm` UK sheet length (`Z = 231` to `Z = 2671` lower tier), fit full-height `1220 × 2440mm` lower sheets topped by trimmed upper-tier vertical OSB3 strips up to the sloped `4.0°` roof joists, with a crisp horizontal butt-joint seam line at `Z = 2671mm`."
        if h_front > 3000
        else "   * Orient all sheets **vertically** (`1220mm` wide × full wall height, trimmed to the `4.0°` rake on side walls)."
    )

    planning_note = (
        "Exceeds 2.5 m Class E Permitted Development limit within 2.0 m of a boundary — requires Full Householder Planning Permission."
        if h_front == 3000
        else f"Max height `{h_front}mm` (`{v.tag}`) exceeds the 2.5 m boundary PD limit; Full Householder Planning Permission is required."
    )

    base = f"""# Role & Execution Mode — {v.label} ({'Furnished Annex Simulation' if furnished else 'Unfurnished Shell & Core'})
Act as a **UK Chartered Architectural Technologist (CIAT) and 3D BIM/CAD Modeller**. Your objective is to construct an accurate, component-level 3D parametric model of the **{v.label}** variant (`8000 × {ext_d} × {h_front} mm`) of the UK garden outbuilding (Hobby Workshop & Home Gym, future-proofed for a Granny Annex conversion) inside **ingetrazo** using its MCP integration.

## Model Efficiency & Workflow Rules (CRITICAL)
1. **Use Pre-Calculated Coordinates:** All structural dimensions, layer thicknesses, and `(X, Y, Z)` millimeter coordinates are pre-calculated in the Master Coordinate Table below. Do NOT waste tokens recalculating offsets—execute MCP geometry calls directly from these exact values.
{mode_scope}
3. **Phased Execution with Mandatory Stop-Gates:** Execute **one task phase at a time**. At the end of each phase, **STOP**, report a concise completion summary (components created, key dimensions verified, and any clearance checks), and **wait for my explicit confirmation** before starting the next phase.

---

## Master Coordinate & Dimension Reference (All Units in Millimeters — Variant `{v.tag}`)
* **Variant Summary:** **{v.label}** — {SUBTITLES[v.tag]}. {planning_note}
* **Coordinate Origin `(0, 0, 0)`:** Front-left external corner of the building at ground level.
  * **`X`-axis (Length):** `0` (Left external face) to `8000` (Right external face).
  * **`Y`-axis (Depth):** `0` (Front external cedar face) to **`{ext_d}`** (Rear external anthracite steel face).
  * **`Z`-axis (Height):** `0` (Ground level) up to **`{h_front}`** (Maximum front roofline).
* **Boundary Setbacks:** Left boundary at `X = -1000`, Right boundary at `X = 9000`, Rear boundary at `Y = {bound_rear}` (`1000mm` clearance on all three boundary sides; `890mm` from rear box gutter).
* **Vertical Elevation (`Z`) Stack:**
  * `Z = 0` to `Z = 50`: Exposed ground screw heads (`50mm` air gap beneath chassis).
  * `Z = 50` to `Z = 53`: `3mm` solid black recycled-plastic pest-barrier sheet (`8000 × {ext_d}`).
  * `Z = 53` to `Z = 159`: `106mm` LGSF floor joists (`400mm` centres) + `100mm` Rockwool (`0.038 W/mK`), structural core footprint `7710 × {str_d}` (`X = 145..7855`, `Y = 132..{rw_y1}`) aligned over `{v.screw_count}` ground screws (`5 × {len(v.screw_ys)}` grid).
  * `Z = 159` to `Z = 209`: `50mm` rigid PIR insulation (`R = 2.25 m²K/W`).
  * `Z = 209` to `Z = 231`: `22mm` Egger Protect structural subfloor → **Finished Floor Level (FFL) = `Z = 231`**.
  * **Roof Slope & Heights:** Single continuous plane falling `4.0°` (`slope = -0.070`) from front (`Y = 0`) to rear (`Y = {ext_d}`), dropping `{roof_drop}mm` across `{ext_d}mm`.
    * Front roof top edge (`Y = 0`): **`Z = {h_front}`** | Underside of front roof joists: **`Z = {z_jb_front}`** (`{clr_front}` clear above FFL).
    * Rear roof top edge (`Y = {ext_d}`): **`Z = {h_rear}`** | Underside of rear roof joists: **`Z = {z_jb_rear}`** (`{clr_rear}` clear above FFL).
    * Roof assembly: `120mm` Kingspan QuadCore KS1000RW trapezoidal panels (`+35mm` ribs = `155mm` total, U-value `0.15 W/m²K`, Anthracite Black) over **`{int(v.roof_joist_d)}mm` LGSF roof joists (`{int(v.roof_joist_cc)}mm` centres)**.
* **Front Elevation Proportioning (`{v.tag}`):**
  * Lower French Door & Side Window Heads: **`Z = 2331`** (fixed across all heights).
  * Solid Cedar Transom Band above lower heads: **`{transom_h}mm`** (`Z = 2331` to `Z = {cler_b}`).
  * Three Proportioned Clerestory Windows (`2000mm` wide): **`{cler_h}mm`** high (`Z = {cler_b}` to `Z = {cler_t}`).
  * Upper Cedar Frieze between clerestory head and `220mm` Anthracite fascia (`Z = {fascia_bot}..{h_front}`): **`{frieze_h}mm`** (`Z = {cler_t}` to `Z = {fascia_bot}`).
* **Wall Layering Stacks (Outside → Inside):**
  * **Front Wall (`Y = 0` to `Y = 256`, total `256mm`):** `20mm` vertical Western Red Cedar cladding (`#A66E38`, `Y = 0..20`) → `25mm` horizontal timber battens (`Y = 20..45`) → `25mm` vertical timber counter-battens (`Y = 45..70`) → `50mm` PIR (`R = 2.25 m²K/W`, `Y = 70..120`) → `12mm` external OSB3 sheathing (`Y = 120..132`) → `106mm` LGSF C-studs (`600mm` centres, `Y = 132..238`) + `100mm` Rockwool (`0.038 W/mK`) → Vapour Control Layer (VCL) → `18mm` internal OSB3 sheets (`Y = 238..256`).
  * **Left, Right & Rear Walls (`269mm` total thickness):** `33mm` non-combustible Anthracite Grey trapezoidal steel cladding (`#2B2E33`) → `25mm` horizontal timber battens → `25mm` vertical timber counter-battens → `50mm` PIR → `12mm` external OSB3 sheathing → `106mm` LGSF C-studs (`600mm` centres) + `100mm` Rockwool → VCL → `18mm` internal OSB3 sheets.
    * Left internal face `X = 269` | Right internal face `X = 7731` | Front internal face `Y = 256` | Rear internal face `Y = {int_y1}`.
  * **Internal Dimensions:** `7462mm (X) × {int_d}mm (Y)` = **`{v.gia_m2:.2f} m²`** internal floor area ({bc_threshold_note}).

---

## Sequential Task Breakdown

### Task 1: Site Boundaries, Ground Screws & Floor Assembly
1. Draw site reference boundary lines at `X = -1000`, `X = 9000`, and `Y = {bound_rear}` on `Z = 0`.
2. Place **`{v.screw_count}` ground screws** in a `5 × {len(v.screw_ys)}` grid (`X = 150, 2075, 4000, 5925, 7850` × `Y = {screw_ys_str}`) rising from `Z = 0` to `Z = 50`.
3. Model the `3mm` plastic pest-barrier sheet (`Z = 50` to `53`, footprint `8000 × {ext_d}`).
4. Model the `106mm` LGSF perimeter ring-beam, intermediate bridging over internal screw rows, and floor joists at **`400mm` centres** (`Z = 53` to `159`, structural footprint `7710 × {str_d}`: `X = 145..7855`, `Y = 132..{rw_y1}`) with `100mm` Rockwool infill, topped by `50mm` PIR boards (`Z = 159` to `209`) and `22mm` Egger Protect subfloor (`Z = 209` to `231`, FFL).

### Task 2: External LGSF Wall Framing & Sloped Roof Joists
1. Model the four external `106mm` LGSF stud walls (`600mm` centres, with double boxed `106mm` king posts at all window/door jambs and clerestory piers), following the continuous `4.0°` roof joist underside plane `z = {z_jb_front} - 0.07·y`:
   * Front wall (`Y = 132` to `238`): Top underside meets sloped front roof ring-header (`Z = {z_jb_front}` at `Y = 0`; `{front_j_132}..{front_j_238}` at `Y = 132..238`).
   * Rear wall (`Y = {rw_y0}` to `{rw_y1}`): Top underside meets sloped roof joists (`Z = {z_jb_rear}` at `Y = {ext_d}`; `{rear_j_y0}..{rear_j_y1}` at `Y = {rw_y0}..{rw_y1}`).
   * Left (`X = 145` to `251`) and Right (`X = 7749` to `7855`) raked walls sloping at `4.0°` between front and rear walls.
{extra_wall_note}
2. Model **`{int(v.roof_joist_d)}mm` LGSF roof joists** at **`{int(v.roof_joist_cc)}mm` centres** spanning front-to-back at a `4.0°` pitch, complete with heavy-duty boxed headers over all front openings (`Z = 2331..{cler_b}` transom band + `Z = {cler_t}..{z_jb_front}` continuous front roof ring-header).
3. Pack all wall and roof framing cavities with `100mm` Rockwool insulation.

### Task 3: Front Elevation Doors & Windows (Main + Proportioned Clerestories)
1. **Central Entrance Door (Anthracite Black `#2B2E33`, PAS24, U=1.2 W/m²K, integrated trickle vents):** `2000mm` wide (`X = 3000` to `5000`) × `2100mm` high (`Z = 231` to `2331`).
2. **Two Symmetrical Front Windows (Anthracite Black, PAS24, Part K safety glass, Part B egress hinges, U=1.2 W/m²K, trickle vents):**
   * Left Window: `X = 1000` to `2000` (`1000mm` wide) × `1905mm` high (`Z = 426` to `2331`, sill `195mm` above FFL, head flush with door at `Z = 2331`).
   * Right Window: `X = 6000` to `7000` (`1000mm` wide) × `1905mm` high (`Z = 426` to `2331`).
3. **Three Proportioned Clerestory Windows (Anthracite Black, U=1.2 W/m²K, trickle vents):** Each `2000mm` wide × **`{cler_h}mm`** high (`Z = {cler_b}` to `{cler_t}`, separated from lower heads by a `{transom_h}mm` cedar transom):
   * Clerestory Left: `X = 650` to `2650`
   * Clerestory Centre: `X = 3000` to `5000`
   * Clerestory Right: `X = 5350` to `7350`

### Task 4: External Sheathing, PIR, Counter-Battens & Cladding
1. Wrap the exterior of all four stud walls down to the `Z = 53` pest barrier with `12mm` OSB3 sheathing and `50mm` continuous PIR cold-bridge insulation (plus vapour-open breather membrane on the cold side).
2. Install two counter-directional layers of **`25mm × 50mm` timber battens** (`25mm` vertical counter-battens + `25mm` horizontal cladding battens = `50mm` ventilated cavity) on all four walls.
3. Apply external cladding:
   * **Front Wall (`Y = 0` to `20`):** `20mm` thick vertical Western Red Cedar boards (`#A66E38`), single flat continuous elevation with zero steps.
   * **Left, Right & Rear Walls:** `33mm` thick non-combustible Euroclass A1 Anthracite Grey trapezoidal steel cladding (`#2B2E33`).

### Task 5: Roof Panels, Fascia/Verge Trims & Rear Gutter
1. Install `120mm` Kingspan QuadCore KS1000RW trapezoidal roof panels (`+35mm` crowns = `155mm` total, Anthracite Black `#2B2E33`) at a `4.0°` slope, extending **`45mm` past the rear cladding** (`Y = {ext_d}` to `Y = {int(v.y_roof_overhang)}`, drained roof plan area `{v.roof_plan_m2:.2f} m²`).
2. Install **`220mm` deep** Anthracite Black folded metal fascia and verge trims around the roof perimeter so the highest front point sits at exactly **`Z = {h_front}`** (leaving `{frieze_h}mm` cedar frieze clearance above the `Z = {cler_t}` clerestory heads).
3. Mount a `110mm` wide black gutter along the rear overhang (`Y = {ext_d}` to `Y = {int(v.y_gutter_out)}`), verifying **`890mm` (`89cm`) clearance** to the rear boundary (`Y = {bound_rear}`).

### Task 6: Internal OSB Wall Sheets, Skirting & Unlined Ceiling
1. Install the Vapour Control Layer (VCL) on the warm face of the external wall studs.
2. Line all four internal walls (leaving the **ceiling completely unlined** with exposed roof joists and underside of Kingspan panels) using **`18mm` light-brown OSB3 sheets (`#C8A26E`)**:
{extra_osb_note}
   * Model **each sheet as an individual solid panel** with **zero-gap butt joints** and a **crisp, visible dark seam line (`1.5px` / dark edge stroke)** so every individual sheet layout is clearly visible.
3. Install `18mm` thick × `145mm` high plywood skirting (`Z = 231` to `Z = 376`) along the base of all internal walls, verifying the `50mm` gap below the front window sills (`Z = 426`).

### Task 7: Full-Height Back-Left Bathroom Partition & Upgraded `838mm` Pocket Door
1. Construct the compact bathroom partition walls in the **back-left corner**, orientated with the **long side (`2100mm`) against the rear wall** and the **short side (`1200mm`) against the left wall**, giving internal clear dimensions of **`2100mm` (`X`) × `1200mm` (`Y`)** (`2.52 m²`, leaving `{bath_clear_front}mm` clear workshop floor space in front of the bathroom), running **full height** cleanly up to the sloped `4.0°` roof joists:
   * **Front partition wall** (`142mm` overall thickness, `Y = {bath_pf0}` to `{bath_pf1}`, spanning `X = 269` to `2511`; bathroom inner face along `Y = {bath_y0}`).
   * **Right return partition wall** (`142mm` overall thickness, `X = 2369` to `2511`, spanning `Y = {bath_pf0 + 18}` to `{int_y1}`; bathroom inner face along `X = 2369`).
   * Frame with `106mm` LGSF studs at **`400mm` centres** (raked to the `4.0°` roof joists), clad both sides with `18mm` vertical butt-jointed light-brown OSB3 sheets (`142mm` overall partition thickness), and finish both sides with `18 × 145mm` plywood skirting.
2. Integrate the standardised **`838mm` (`2ft 9in`) wide × `1981mm` high** Part M4(1)/M4(2)-compliant pocket sliding door cassette inside the **`2100mm` front partition wall (`Y = {bath_pf0}..{bath_pf1}`)** (applied to BOTH Unfurnished and Furnished builds):
   * **Solid service-run stud wall (left end, meeting the left external wall):** `X = 269` to `642` (**`373mm`** solid stud wall for plumbing, extract, and electrical service runs).
   * **Pocket door steel cassette (centre):** `X = 642` to `1531` (`889mm`, housing the sliding door leaf as it slides left into the wall).
   * **Clear pocket doorway (right end, opening directly into main workshop):** `X = 1531` to `2369` (`838mm` nominal opening → `~800–818mm` usable clear width ≥ `750mm` M4(1) & `775mm` M4(2)) × `Z = 231` to `2212` (`1981mm` high) with `10mm` Part F undercut (`8,380 mm²`).
"""

    if not furnished:
        return base + f"\n3. **STOP & DELIVER FINAL SUMMARY:** Present the complete dimensional verification table (`{v.gia_m2:.2f} m²` GIA), material quantities, and UK Building Regulations compliance summary (Parts A, B, F, K, L & `30 m²` threshold).\n"

    furnished_tasks = f"""
### Task 8: Furnished Bathroom Sanitaryware (Sleeping-Accommodation / M4(1) / Part G / Part F Compliant)
Model all three bathroom fixtures inside the `2100mm (X: 269..2369) × 1200mm (Y: {bath_y0}..{bath_y1})` back-left bathroom to comply with **Approved Document M4(1) Diagram 1.3**, **Approved Document G**, **Approved Document F**, **Approved Document K**, **BS 7671 Section 701 (Part P)**, and **BS 6465-2**:
1. **Walk-In / Sliding Rectangular Shower (`1200 × 800mm`, Left End `X = 269..1069`, `Y = {bath_y0}..{bath_y1}`):**
   * Low-profile `35mm` stone-resin shower tray (`Z = 231..266`) with `90mm` chrome waste.
   * `1950mm` high `8mm` Part K toughened glass sliding enclosure along `X = 1047..1069` (`Z = 266..2216`).
   * TMV2/TMV3 anti-scald thermostatic bar mixer (`Z = 1281`), chrome riser rail, and `220mm` overhead rainfall drencher (`Z = 2095`) on the left wall (`X = 269`).
2. **Back-to-Wall WC + Concealed `80mm` Dual-Flush Cistern (Right Partition Wall `X = 2369`, Centerline `Y = {wc_cy}`):**
   * Slimline `80mm` concealed steel frame & `4/2.6 L` Part G dual-flush cistern housed inside the `106mm` Right partition stud cavity (`X = 2397..2477`), with chrome dual-flush plate at `Z = 1231..1391`.
   * Short-projection `520 × 360 × 420mm` ceramic back-to-wall pan (`X = 1849..2369`), verifying **`780mm`** frontal clearance (`≥ 750mm` M4(1)), **`480mm`** rear side clearance (`≥ 450mm` M4(1)), and **`460mm`** clearance to vanity front (`≥ 450mm` M4(1)).
3. **Compact Floor-Standing Vanity Unit & Ceramic Hand Basin (`400 × 260mm`, Front Partition Wall `Y = {bath_y0}`, `X = 1100..1500`):**
   * Floor-standing slimline cabinet (`Y = {bath_y0}..{bath_y0 + 260}`, `31mm` clear margin each side between shower glass `X = 1069` and `838mm` doorway `X = 1531`) topped by gloss white moulded ceramic basin (rim **`820mm`** above FFL, `Z = 1051`), Part G `≤ 6 L/min` mono mixer tap, and `400 × 650mm` framed mirror.
4. **Part F Mechanical Extract Fan (`15 L/s`) & Door Undercut:**
   * `150 × 150mm` axial extract fan on rear external wall (`X = 1700`, `Y = {int_y1}`, `Z = 2331`, `631mm` clear of shower → BS 7671 Outside Zones) with `100mm` wall duct and external anthracite gravity cowl (`Y = {ext_d}..{ext_d + 40}`).

### Task 9: Option 1 Granny Annex Fit-Out — Full-Height Bedroom Partition, Rear Galley Kitchen, Living/Dining & Part B LD2 Fire Detection
1. **Full-Height Acoustic Bedroom Partition Wall & Inward-Swinging `838mm` Hinged Door (`X = 5030..5130`, `Y = 256..{int_y1}`):**
   * `100mm` acoustic partition (`18mm` vertical butt-jointed `#C8A26E` OSB3 + `64mm` studs @ `400mm` c/c & acoustic Rockwool + `18mm` OSB3), running **full height** raked at `4.0°` cleanly up to the underside of the sloped roof joists (`Z = {z_jb_front} - 0.07·y`), landing cleanly on the solid front structural pier (`X = 5000..5350`, zero window/clerestory clash).
   * Inward-swinging `838 × 1981mm` solid-core hinged bedroom door (`Y = 360..1198`, `10mm` Part F undercut = `8,380 mm²`), resting cleanly against the `870mm` front wall strip (`X = 5130..6000`).
2. **Double Bedroom (`2601 × {int_d}mm = {v.bedroom_m2:.2f} m²`, `X = 5130..7731`, `Y = 256..{int_y1}`):**
   * UK Double Bed (`1450 × 2000mm` frame, `1350 × 1900mm` mattress) with headboard on the rear wall (`Y = {int_y1}`), `575mm` walk-around space + `450 × 400mm` bedside tables on both sides, `{int_d - 2000}mm` foot clearance, and `1200 × 550 × 2100mm` double wardrobe against the right wall.
3. **`2400mm` Linear Rear Galley Kitchen (`X = 2511..5030`, `Y = {kit_y0}..{int_y1}`, back-to-back with Bathroom):**
   * 4 × `600mm` standard UK modules: Sink Base → Prep/Drawers → Built-in Electric Oven + Induction Hob + **Part F `30 L/s` externally ducted cooker hood (`125mm` rear duct)** → Tall Fridge-Freezer (`1980mm` high).
   * **Slimline `80L` Horizontal Electric Unvented Hot Water Cylinder (`1066 × 275 × 506mm`, `3.0 kW / 16A`)** mounted structurally to the rear wall (`X = 2580..3646`, `Z = 1880..2386`), oak floating shelf, `16A` DP isolator, visible air-gap tundish, and `22mm` copper D2 rear wall discharge at `Z = 140mm`.
4. **Open-Plan Living & Dining Area (`X = 269..5030`, `Y = 256..{kit_y0}`):**
   * `1800 × 860mm` 2-seater sofa against left wall, `500 × 900mm` oak coffee table, wall-mounted `43"` TV + floating media console on the solid bedroom partition wall, and `900 × 750mm` 2-person dining table + 2 chairs.
5. **Part B Fire Detection (BS 5839-6 Grade D1, Category LD2) & Average UK Adult Male Scale Reference (`1755 mm`):**
   * 3 interlinked mains-powered ceiling/joist alarms mounted cleanly at roof joist underside (`z = {z_jb_front} - 0.07·y`): Kitchen Heat, Living Optical Smoke, and Bedroom Optical Smoke.
   * `1755 mm` (`5' 9"`, ONS average UK adult male) standing scale figure on `Z = 231` FFL inside the central living/workshop volume for accurate visual headroom & spatial scale.
"""
    return base + furnished_tasks


def main() -> None:
    for tag, v in HEIGHT_VARIANTS.items():
        for furnished in (False, True):
            sub = "furnished" if furnished else "unfurnished"
            out = REPO_ROOT / "variants" / tag / sub / "PROMPT.md"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(render_prompt(v, furnished), encoding="utf-8")
            print(f"Wrote {out.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
