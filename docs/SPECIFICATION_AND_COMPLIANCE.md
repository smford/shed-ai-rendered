# CIAT Architectural Specification, Dimensional Verification & UK Building Regulations Compliance

**Project:** UK Garden Outbuilding — Hobby Workshop & Home Gym (Future-Proofed for Granny Annex Conversion)  
**CAD/BIM Platform:** IngeTrazo (Z-up, 26 BIM Layers, 927 Modelled Component Groups)  
**Coordinate Origin `(0, 0, 0)`:** Front-left external corner of the building at ground level.

---

## 1. Complete Dimensional Verification Table

| Element / Check | Target Specification | Modelled / Verified Value | Status |
| :--- | :--- | :--- | :---: |
| **External Footprint (`X × Y`)** | `8000 × 4000 mm` | `X = 0..8000 mm`, `Y = 0..4000 mm` (`32.00 m²` GEA) | PASS |
| **Site Boundary Setbacks** | `1000 mm` Left, Right, Rear | Left `X = -1000`, Right `X = 9000`, Rear `Y = 5000` | PASS |
| **Ground Screw Grid** | 15 screws (`5 × 3`), `Z = 0..50 mm` | `X = [150, 2075, 4000, 5925, 7850]` × `Y = [150, 2000, 3850]`, `Z = 0..50 mm` | PASS |
| **Pest-Barrier Sheet** | `3 mm` black plastic, `8000 × 4000 mm` | `8000 × 4000 × 3 mm`, `Z = 50..53 mm` | PASS |
| **Floor LGSF Joists** | `106 mm` @ `400 mm` c/c, `Z = 53..159 mm` | 4 rim beams + 19 interior joists @ `400 mm` c/c + 20 mid-span bridging blocks (`Y = 2000`), `Z = 53..159 mm` | PASS |
| **Floor Insulation** | `100 mm` Rockwool + `50 mm` PIR | 40 Rockwool batts (`Z = 53..153 mm`) + 16 staggered PIR boards (`Z = 159..209 mm`) | PASS |
| **Subfloor & FFL** | `22 mm` Egger Protect, **FFL = `231 mm`** | 28 staggered boards (`7710 × 3723 mm`, `X = 145..7855`, `Y = 132..3855`), `Z = 209..231 mm` | PASS |
| **Front Wall Total Stack** | `256 mm` (`Y = 0..256 mm`) | `20` Cedar + `25` HB + `25` VB + `50` PIR + `12` Ext OSB + `106` LGSF + VCL + `18` Int OSB = **`256 mm`** | PASS |
| **Left / Right / Rear Wall Stack** | `269 mm` each | `33` Steel + `25` HB + `25` VB + `50` PIR + `12` Ext OSB + `106` LGSF + VCL + `18` Int OSB = **`269 mm`** | PASS |
| **Net Internal Floor Area** | `7462 × 3475 mm = 25.93 m²` (`< 30 m²`) | `X = 269..7731` (`7462 mm`) × `Y = 256..3731` (`3475 mm`) = **`25.930 m²`** | PASS |
| **Roof Pitch & Drop** | `4.0°` (`-280 mm` across `4000 mm`) | Continuous slope `-0.070` (`4.00°`), dropping `280 mm` from `Y = 0` to `Y = 4000` | PASS |
| **Max Roof Height (Front)** | **`Z = 3000 mm`** | Top of Kingspan crowns & `220 mm` front fascia at `Y = 0`: **`Z = 3000.0 mm`** (bounds max `Z = 3.000 m`) | PASS |
| **Rear Roof Top Edge** | **`Z = 2720 mm`** (`Y = 4000`) | `Z = 2720.0 mm` at `Y = 4000`, `2716.85 mm` at `Y = 4045` rear drip edge | PASS |
| **Roof Joist Underside** | `Z = 2739` (`Y=0`) → `Z = 2459` (`Y=4000`) | `2739 mm` (`2508 mm` above FFL) at `Y = 0` → `2459 mm` (`2228 mm` above FFL) at `Y = 4000` | PASS |
| **Central Entrance Door** | `2000 × 2100 mm` (`X = 3000..5000`, `Z = 231..2331`) | `2000 × 2100 mm`, Anthracite `#2B2E33`, 2-leaf French door, low threshold, 2× trickle vents | PASS |
| **Symmetrical Front Windows** | `1000 × 1905 mm` (`Z = 426..2331`) | Left `X = 1000..2000`, Right `X = 6000..7000`; sill **`195 mm`** above FFL; head flush at **`Z = 2331 mm`** | PASS |
| **Three Clerestory Windows** | `2000 × 300 mm` (`Z = 2439..2739`), `108 mm` transom | `X = 650..2650`, `3000..5000`, `5350..7350`; **`108 mm`** transom above `Z = 2331`; **`41 mm`** cedar band below `Z = 2780` fascia | PASS |
| **Kingspan Roof Overhang** | `45 mm` past rear cladding (`Y = 4000..4045`) | 8 × `1000 mm` modular KS1000RW panels (`120 mm` core + `35 mm` crowns = `155 mm`) spanning `Y = 0..4045 mm` | PASS |
| **Rear Gutter & Clearance** | `110 mm` gutter (`Y = 4000..4110`), **`890 mm`** to boundary | `110 × 75 mm` black box gutter (`Y = 4000..4110`) → `5000 - 4110 =` **`890 mm` (`89 cm`)** clearance | PASS |
| **Internal OSB3 Wall Lining** | Vertical `1220 × 18 mm` (`#C8A26E`), zero-gap butt joints | 20 vertical sheet columns (34 individual solid wall panels + reveal liners) on external walls; **ceiling completely unlined** | PASS |
| **Plywood Skirting & Sill Gap** | `18 × 145 mm` (`Z = 231..376`), `50 mm` below window sills | `Z = 231..376 mm` throughout main room & bathroom; gap to `Z = 426` sills = **`50 mm`** exact | PASS |
| **Bathroom Internal Clear** | `2100 mm (X) × 1200 mm (Y)` (`2.52 m²`, long side along rear wall) | `X = 269..2369` (`2100 mm`) × `Y = 2531..3731` (`1200 mm`), `142 mm` overall partition thickness (`2133 mm` open floor clear in front of bathroom) | PASS |
| **Pocket Sliding Door & Service Wall** | `762 × 1981 mm` door + `525 mm` solid service wall in `2100 mm` front partition | Solid left service wall `X = 269..794` (**`525 mm`**) + pocket cassette `X = 794..1607` (`813 mm`) + clear doorway `X = 1607..2369` (`762 mm`, `Z = 231..2212`) | PASS |

---

## 2. BIM Layer Organisation & Component Quantities (Bill of Materials)

| Layer ID | Layer Name | Component Summary & Quantities |
| :---: | :--- | :--- |
| `01` | `01_Site_Boundaries` | 3 boundary reference ribbons + CAD edges (`X = -1000`, `X = 9000`, `Y = 5000`) |
| `02` | `02_Ground_Screws` | **15** galvanised steel ground screws (Ø76 mm shaft + Ø140 mm top flange, `Z = 0..50 mm`) |
| `03` | `03_Floor_Pest_Barrier` | **1** solid black recycled-plastic sheet (`8000 × 4000 × 3 mm`, `32.00 m²`) |
| `04` | `04_Floor_LGSF_Frame` | **4** perimeter rim beams + **19** `106 × 50 mm` floor joists @ `400 mm` c/c + **20** mid-span bridging blocks |
| `05` | `05_Floor_Insulation_Rockwool` | **40** batts of `100 mm` Rockwool (`0.038 W/mK`, `~26.5 m²` net infill) |
| `06` | `06_Floor_Insulation_PIR` | **16** staggered `50 mm` rigid PIR boards (`R = 2.25 m²K/W`, `28.70 m²` net) |
| `07` | `07_Floor_Subfloor` | **28** staggered `22 mm` Egger Protect P5 T&G boards (`2400 × 600 mm` module, `28.70 m²` net) |
| `08` | `08_Wall_LGSF_Frame` | **39** standard `106 × 50 mm` C-studs + **10** double boxed `106 × 100 mm` king posts + **3** boxed transom headers + tracks |
| `09` | `09_Wall_Insulation_Rockwool` | **40** wall cavity batts (`100 mm` Rockwool, `0.038 W/mK`) |
| `10` | `10_Roof_LGSF_Joists` | **15** `106 × 50 mm` sloped roof joists (13 interior @ `600 mm` c/c + 2 verge joists) + **1** full-width boxed front roof ring-header + **1** rear rim joist |
| `11` | `11_Roof_Insulation_Rockwool` | **14** sloped roof cavity batts (`100 mm` Rockwool, `0.038 W/mK`) |
| `12` | `12_Doors_Windows` | **1** French double entrance door (`2000 × 2100`), **2** tall windows (`1000 × 1905`), **3** clerestory windows (`2000 × 300`), drip cills, reveals, 7× trickle vents |
| `13` | `13_Ext_OSB3_Sheathing` | `12 mm` external OSB3 structural sheathing wrapping all 4 elevations (`~51.2 m²` net) |
| `14` | `14_Ext_PIR_Insulation` | `50 mm` continuous external PIR cold-bridge wrap across all 4 elevations (`~51.9 m²` net) |
| `15` | `15_Ext_Timber_Battens` | **54** vertical `25 × 50 mm` counter-battens + **35** horizontal `25 × 50 mm` cladding battens (`50 mm` ventilated cavity) |
| `16` | `16_Ext_Cladding_Cedar` | **64** vertical `20 × 125 mm` Western Red Cedar boards (`#A66E38`, 150 cut segments, single flat continuous front elevation) |
| `17` | `17_Ext_Cladding_Steel` | `33 mm` Anthracite Grey trapezoidal steel cladding (`#2B2E33`) on Left, Right & Rear walls (3 valley pans + 79 vertical ribs + 2 corner flashings) |
| `18` | `18_Roof_Kingspan_Panels` | **8** × `1000 mm` modular Kingspan QuadCore KS1000RW panels (`120 mm` core + 24 × `35 mm` trapezoidal crowns = `155 mm`, `32.36 m²`) |
| `19` | `19_Roof_Fascia_Verge_Trims` | `220 mm` deep folded metal Anthracite Black front fascia, left/right raked verges, top cappings & rear eaves closure |
| `20` | `20_Roof_Rear_Gutter` | `8000 mm` × `110 mm` black squareline box gutter, 2 stop ends, 11 fascia brackets & 68 mm rear-left downpipe |
| `21` | `21_Int_VCL_Membrane` | Continuous Vapour Control Layer (VCL) on warm inner face of all 4 external stud walls |
| `22` | `22_Int_OSB3_Wall_Sheets` | **20** vertical `1220 mm` sheet columns (34 solid `18 mm` `#C8A26E` OSB3 panels with zero-gap butt joints) + internal opening reveal liners |
| `23` | `23_Int_Skirting` | **12** runs of `18 × 145 mm` plywood skirting (`Z = 231..376 mm`) across main room and bathroom |
| `24` | `24_Bathroom_Partition_LGSF` | **12** `106 × 50 mm` LGSF partition studs @ `400 mm` c/c + bottom/raked top tracks |
| `25` | `25_Bathroom_Partition_OSB` | **10** vertical `18 mm` `#C8A26E` OSB3 panels (both faces of both `142 mm` bathroom partition walls) |
| `26` | `26_Bathroom_Pocket_Door` | Steel pocket cassette frame (`813 mm`), overhead track header (`1593 mm`), timber jamb/head linings & `762 × 1981 × 40 mm` flush door leaf with stainless pulls |

---

## 3. UK Building Regulations & Planning Compliance Summary

### Building Regulations Exemption Threshold (`< 30 m²` Class 6) & Future Annex Readiness
- **Internal Floor Area = `25.93 m²`** (`7.462 m × 3.475 m`), strictly under the **`30 m²` Building Regulations Schedule 2 Class 6** threshold for detached single-storey outbuildings (currently used as Workshop / Home Gym without sleeping accommodation).
- **Future-Proofed for Granny Annex Conversion:** Thermal envelope, structural framing, fire-resistant boundary cladding, safety glazing, and trickle ventilation are all specified to **Full Building Regulations Habitable / Annex Standards**, avoiding costly retrospective upgrades if converted to a self-contained annexe (with planning permission and Building Control Change of Use approval) in the future.

### Part A — Structure
- **Foundations:** 15 galvanised steel ground screws in a symmetrical `5 × 3` grid (`1925 mm × 1850 mm` max centres) directly beneath the `106 mm` LGSF perimeter ring-beam and mid-span `Y = 2000` solid-bridged spine line, providing `50 mm` under-chassis airflow above ground.
- **Superstructure:** `106 mm` Light Gauge Steel Frame (LGSF) floor joists @ `400 mm` c/c, wall studs @ `600 mm` c/c, and sloped roof joists @ `600 mm` c/c aligned directly over rear wall studs (direct inline Eurocode 3 load path).
- **Front Elevation Load Transfer:** Heavy-duty double boxed `106 × 100 mm` king posts flank all door, window, and clerestory piers, carrying three `106 mm` boxed transom headers and a continuous full-width boxed `106 mm` front roof ring-header over all three `2000 mm` clerestory spans.

### Part B — Fire Safety (Boundary Protection)
- **Setbacks:** Building walls sit exactly **`1000 mm`** from the Left (`X = -1000`), Right (`X = 9000`), and Rear (`Y = 5000`) site boundaries (with `890 mm` clear from the rear gutter).
- **Non-Combustible Boundary Elevations:** Because the Left, Right, and Rear elevations sit at the `1.0 m` boundary line, all three boundary-facing walls are clad exclusively in **`33 mm` non-combustible Anthracite Grey trapezoidal steel (Euroclass A1)**, satisfying Approved Document B Volume 1 external fire spread / unprotected area requirements (and Class 6 "substantially non-combustible materials" criteria). Combustible Western Red Cedar is restricted strictly to the front garden-facing elevation (`Y = 0`), away from all three boundaries.

### Part F — Ventilation
- **Background Ventilation:** Integrated **Part F trickle vents** are incorporated into the heads of the Central Entrance Door (2× vents), both tall front windows (2× vents), and all three clerestory windows (3× vents), providing continuous controllable background airflow for gym/workshop occupancy and future habitable use.
- **Extract Readiness:** The `525 mm` solid left stud wall inside the `2100 × 1200 mm` bathroom (`X = 269..794`, meeting the left external wall) and unobstructed rear boundary wall provide dedicated space for a future `100 mm` mechanical extract fan duct plus water/soil service risers.

### Part K — Protection from Falling, Collision and Impact
- **Critical Glazing Locations:** The Central Entrance Door glazing (`Z = 231..2331 mm`) and both symmetrical Front Windows (sill at `Z = 426 mm`, **`195 mm` above FFL**, well below the `800 mm` Part K threshold) are specified with **BS EN 12150 / BS EN 12600 toughened/laminated safety glass** (and PAS24 security rating for Approved Document Q readiness).

### Part L — Conservation of Fuel and Power (Estimated Elemental U-Values)
| Building Element | Thermal Build-up | Estimated U-Value | Part L Target (New / Annex) |
| :--- | :--- | :---: | :---: |
| **Roof** | `120 mm` Kingspan QuadCore KS1000RW (`U = 0.15 W/m²K`) + `100 mm` Rockwool (`0.038 W/mK`) between `106 mm` LGSF joists | **`~0.11 W/m²K`** (Kingspan panel alone `0.15`) | `≤ 0.16 W/m²K` |
| **External Walls** | `50 mm` continuous external PIR (`R = 2.25 m²K/W`, eliminating steel cold-bridging) + `100 mm` Rockwool (`0.038 W/mK`) between `106 mm` LGSF studs + `12 mm` ext OSB + VCL + `18 mm` int OSB | **`~0.20 W/m²K`** | `≤ 0.26 W/m²K` |
| **Suspended Floor** | `50 mm` continuous PIR (`R = 2.25 m²K/W`) over `100 mm` Rockwool (`0.038 W/mK`) between `106 mm` LGSF joists + `22 mm` Egger Protect + `3 mm` wind-tight pest sheet | **`~0.19 W/m²K`** | `≤ 0.18–0.22 W/m²K` |
| **Doors & Windows** | Thermally broken Anthracite aluminium frames, low-E double glazing | **`1.20 W/m²K`** | `≤ 1.40 W/m²K` |

### Permitted Development (Class E) Height Note
- Maximum overall height at the front edge is **`3000 mm` (`3.0 m`)** with a monopitch (`4.0°`) roof. Under England's Town and Country Planning (GPDO) Schedule 2 Part 1 Class E, an outbuilding within `2.0 m` of a site boundary is capped at `2.5 m` under Permitted Development; therefore, at `3.0 m` height with `1.0 m` boundary setbacks, either **Householder Planning Permission** (already required for any future self-contained Granny Annex use) or a `> 2.0 m` boundary setback applies.
