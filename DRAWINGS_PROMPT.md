# Architectural & Technical Drawing Package Prompt (UK CIAT Standard)

Use this prompt to regenerate or update the complete **10-Stakeholder UK Architectural & Technical Drawing Package** (ISO A3 Landscape PDFs + SVG sources + CSV schedules) for the **Detached Hobby Workshop & Home Gym (Future-Proofed for Habitable Conversion)**.

---

```markdown
# Role & Objective
Act as a **UK Chartered Architectural Technologist (CIAT)**. Using the verified 3D BIM geometry and specifications in this repository (`uk-garden-outbuilding.igz` & `PROMPT.md`, plus the habitable-compliance upgrades validated in `furnished/PROMPT.md`), produce a complete, scaled **UK Architectural & Technical Drawing Package (ISO A3 Landscape PDFs + SVG sources + CSV Schedules)** tailored to all 10 stakeholder groups below.

## Core Design & Regulatory Strategy (CRITICAL — DO NOT VIOLATE)
1. **Strict Unfurnished Incidental Use on All Drawings:**
   * All plans MUST be drafted as an **Unfurnished Detached Hobby Workshop & Home Gym** with an internal **Workshop Washroom / WC & Shower** (`2100 × 1200 mm`), strictly incidental to the enjoyment of the main dwelling.
   * **DO NOT** draw, label, or imply a bedroom, bed, sofa, kitchen, hob, oven, kitchen sink, bedroom partition wall, or "Granny Annex / Sleeping Accommodation" on any Planning, Building Control, or Neighbour drawing (to ensure unambiguous incidental status and avoid separate Council Tax banding).
2. **Future-Proofed to Full Habitable Standard (Zero Structural Changes Required Later):**
   * Without showing residential fit-out, engineer and specify the **shell, openings, fabric, and concealed service routes** to full UK Habitable Building Regulations standards (**Parts A, B, F, G, H, K, L, M, P, Q**) from day one:
     * **Accessible Doors:** Specify the upgraded **`838 mm` (`2'9"`)** pocket door to the Washroom/WC (with `10 mm` Part F undercut) and maintain the verified `2100 × 1200 mm` clear internal layout (long side on rear wall) so Part M4(1) sanitary clearances fit without moving partitions.
     * **Solid Future Partition Landing Pier:** Maintain the exact front solid stud pier (`X = 5000..5350 mm`) between the French doors and Right Window/Clerestory, and note structural floor/ceiling capacity for future non-loadbearing internal partitioning without altering any opening or steel stud.
     * **Habitable Structural Loads & Backing:** Specify LGSF framing and ground screws for habitable domestic floor/roof loads plus continuous rear-wall structural backing/noggings (`X = 2511..5030 mm`, high & low level) — annotated as *"Heavy workshop shelving & plant backing"* (future-ready for services/cylinder without structural alteration).
     * **Part B Fire & Egress:** Euroclass A1 non-combustible steel cladding on all 3 boundary walls (`1000 mm` setback); both `1000 × 1905 mm` front windows specified with **side-hung Part B fire-escape egress hinges** (clear opening `≥ 0.33 m²`, `≥ 450 × 450 mm`, sill `195 mm` above FFL) and Part K safety glass; BS 5839-6 LD2 interlinked mains alarm points pre-wired.
     * **Part L Fabric & Part F/Q Glazing:** `U = 0.15 W/m²K` Kingspan KS1000RW roof, `100 mm` Rockwool + `50 mm` continuous PIR walls & floor, continuous VCL, PAS 24 (Part Q) doors & windows (`U = 1.2 W/m²K`) with habitable-sized integrated trickle vents, `15 L/s` rear-wall washroom extract fan, plus a capped insulated `125 mm` rear-wall duct sleeve (`X = 3900 mm`, annotated as *"Workshop dust/fume extraction spare sleeve"*).
     * **Parts G & H Drainage / Hot Water:** BRE Digest 365 rainwater soakaway (`≥ 5 m` from buildings, covering the `32.36 m² > 25 m²` Approved Doc H3 roof plan area), foul drainage to the rear-left washroom with an accessible capped spare waste branch along the rear wall (annotated as *"Workshop utility sink future stub"*), and `80 L` horizontal unvented G3 hot-water provision (for gym shower/washroom) with tundish & `D2` rear-wall discharge.

## Project Configuration (Edit Before Running)
* **Project Title:** [Proposed Detached Hobby Workshop & Home Gym (Incidental Outbuilding)]
* **Site Address & Postcode:** [TBC — Site Address & Postcode]
* **Client Name:** [TBC]
* **True North Orientation:** [TBC — Confirm True North on Site]
* **Distance to Main Dwelling:** [TBC — Confirm Distance to Main Dwelling]
* **Existing Ground Levels:** [Datum ±0.000 = Existing Ground Level (TBC on Site Survey)]
* **Local Planning Authority:** [TBC — Local Planning Authority]

## Drawing Standards, Organization & Workflow Rules
1. **ISO A3 Landscape (`420 × 297 mm`):** True UK metric architectural scales (`1:200`, `1:100`, `1:50`, `1:20`, `1:10`), graphic **metric scale bar**, **North arrow**, and **BS EN ISO 19650-style title block** (Project, Audience/Pack, Drawing Title, Drawing No., Scale @ A3, Rev `P01`, Status, Date, *"Do Not Scale — Work to Figured Dimensions"*).
2. **Exact Verified Dimensions:** Use exact model coordinates (`8000 × 4000 × 3000 mm`, FFL `+231 mm`, `4.0°` pitch, `2720 mm` rear eaves, `890 mm` rear gutter clearance, `25.93 m²` GIA, `7710 × 3723 mm` steel frame footprint, `2100 × 1200 mm` washroom, `838 mm` pocket door).
3. **Output Folder Structure:** Save under `drawings/` with one subfolder per audience (`01-planning/` through `10-neighbour-conveyancing/`) plus a master `drawings/DRAWING_REGISTER.md`.
4. **Phased Execution with Stop-Gates:** Produce **one pack at a time** (unless instructed to run all packs). Visually inspect every rendered sheet for text overlap, clipping, and legibility before stopping, reporting the sheets created, and waiting for confirmation to proceed to the next pack.

---

## Stakeholder Drawing Packs to Produce

### Pack 1 — Local Council: Planning Permission (`01-planning/`)
*Status: `FOR PLANNING` — Clean external appearance, massing, materials & boundary setbacks ONLY. Zero framing clutter, zero residential/kitchen cues.*
* **PL-01 — Site / Block Plan (`1:200`) & OS Location Plan Placeholder (`1:1250`):** `8000 × 4000 mm` footprint, `45 mm` rear roof overhang & `110 mm` gutter (`Y = 4110 mm`), exact setbacks (`1000 mm` walls Left/Right/Rear, `890 mm` rear gutter), North arrow, distance-to-dwelling placeholder, red/blue line notes.
* **PL-02 — Proposed Unfurnished Floor Plan & Roof Plan (`1:50` / `1:100`):** Open Hobby Workshop & Home Gym (`23.16 m²` main open space) + Washroom/WC (`2.52 m²`, `25.93 m²` total GIA), `838 mm` pocket door, external footprint (`32.00 m²`), roof plan area (`32.36 m²`), `4.0°` fall arrow, rear gutter & downpipe.
* **PL-03 — Proposed Elevations — Front, Rear, Left & Right (`1:100`):** Ground level (`±0.000`), FFL (`+0.231`), max front height (`+3.000 m`), rear eaves (`+2.720 m`), boundary lines shown, external materials annotated (Western Red Cedar front `#A66E38`; Anthracite Grey RAL 7016 trapezoidal steel sides/rear; Anthracite Black PAS 24 glazing & `220 mm` fascia/verges).
* **PL-04 — Planning Design, Incidental Use & Material Schedule:** Concise table of areas, heights, setbacks, external finishes, surface-water soakaway intent, and incidental non-residential use statement.

### Pack 2 — Local Council: Building Control (`02-building-control/`)
*Status: `FOR BUILDING CONTROL (VOLUNTARY HABITABLE-GRADE FABRIC SPEC)` — Unfurnished layout engineered to full UK Building Regulations (Parts A, B, F, G, H, K, L, M, P, Q).*
* **BC-01 — Detailed GA Floor Plan (`1:50`):** Full internal/external dimension chains, wall/partition type tags, `838 mm` washroom pocket door with `10 mm` Part F undercut, washroom Part M4(1) clearance envelope, Part B egress window specs, BS 5839-6 LD2 alarm positions, `15 L/s` extract fan, trickle vent annotations, and unlined ceiling note.
* **BC-02 — Cross Section A-A & Longitudinal Section B-B (`1:50`):** Complete Z-datum stack (`0` screws → `50` air gap → `53` pest barrier → `159` LGSF floor → `209` PIR → `231` FFL → `2739`/`2459` joist soffits → `3000`/`2720` roof), clear headrooms (`2508 mm` front / `2228 mm` rear), `4.0°` pitch, exposed roof joists, and `890 mm` rear boundary clearance.
* **BC-03 — Typical Construction Details (`1:10` / `1:20`):**
  1. Ground Screw, Pest Barrier, Floor Chassis & Front Western Red Cedar Wall Junction (`50 mm` ventilated cavity, continuous thermal envelope).
  2. Boundary Wall Build-up (Euroclass A1 `33 mm` steel cladding, counter-battens, `50 mm` continuous PIR, `12 mm` OSB3, `106 mm` LGSF + `100 mm` Rockwool, VCL, `18 mm` OSB3 + `145 mm` skirting).
  3. Front Clerestory Header / `220 mm` Fascia Detail & Rear `45 mm` Overhang / `110 mm` Gutter / Boundary Detail.
* **BC-04 — Building Regulations Compliance Matrix (Parts A, B, F, G, H, K, L, M, P, Q):** Element U-values, non-combustible boundary fire compliance, Part H3 soakaway (`32.36 m² > 25 m²`, `≥ 5 m` from buildings), Part G3 hot-water safety & `D2` discharge schematic.

### Pack 3 — LGSF Manufacturer & Structural Engineer (`03-lgsf-manufacturer/`)
*Status: `FOR STRUCTURAL TENDER & DETAILING (Not for Manufacture until LGSF Engineer Part A Sign-Off)`*
* **ST-01 — Structural Grid & Floor Chassis Framing Plan (`1:50`):** `7710 × 3723 mm` steel chassis (`X = 145..7855, Y = 132..3855`), `106 mm` perimeter ring-beam, floor joists @ `400 mm` c/c, bearing points over the `5 × 3` ground screw grid, noted for habitable domestic imposed loads (`1.5 kN/m²` + future non-loadbearing partition allowance).
* **ST-02 — Roof Joist & Header Framing Plan (`1:50`):** `106 mm` roof joists @ `600 mm` c/c @ `4.0°` slope, heavy boxed headers over front openings & clerestories, rear eaves bearing line.
* **ST-03 — Unfolded External Wall Panel Framing Elevations (`1:50`):** Front, Rear, Left (raked `4.0°`), and Right (raked `4.0°`) stud elevations showing `600 mm` stud centres, double boxed `106 mm` king posts, boxed lintels, exact Structural Openings (SO), `108 mm` clerestory transom, solid front pier (`X = 5000..5350`), and rear-wall heavy backing/nogging zone (`X = 2511..5030`).
* **ST-04 — Internal Washroom Partition Framing & Steel Schedule (`1:50` + CSV):** `106 mm` studs @ `400 mm` c/c for `2100 × 1200 mm` washroom (`Front Y = 2389..2531`, `Right X = 2369..2511`), **`838 mm` pocket door cassette framing** (`373 mm` left service wall + `889 mm` cassette + `838 mm` clear opening), concealed cistern stud bay (`X = 2369`), plus `LGSF_OPENINGS_AND_MEMBERS.csv`.

### Pack 4 — Ground Screw & Foundation Installer (`04-foundations-groundscrews/`)
*Status: `FOR FOUNDATION TENDER & SETTING OUT`*
* **FD-01 — Ground Screw Setting-Out Plan & Bearing Detail (`1:50` & `1:10`):** Exact `(X, Y)` coordinates of all **15 ground screws** (`X = 150, 2075, 4000, 5925, 7850` × `Y = 150, 2000, 3850`), exact distances from Left/Right/Rear site boundaries (`1150 mm`), top-of-bracket datum (`Z = +50 mm` creating `50 mm` ventilated under-chassis gap), diagonal check dimensions, load-table placeholder for Structural Engineer sign-off, and underground service/drainage clearance checks.

### Pack 5 — Window & Door Fabricator (`05-glazing-doors/`)
*Status: `FOR GLAZING TENDER & FABRICATION VERIFICATION`*
* **GL-01 — External Window & Door Schedule (`1:25` Elevations + `GLAZING_SCHEDULE.csv`):** All 6 front-elevation units — Central French/Entrance Door (`2000 × 2100 mm`, `Z = 231..2331`), 2× Main Windows (`1000 × 1905 mm`, `Z = 426..2331`, sill `195 mm` above FFL, **Part B side-hung egress hinges**, Part K toughened/laminated safety glass), 3× Clerestory Windows (`2000 × 300 mm`, `Z = 2439..2739`) — with exact Structural Opening (SO) vs frame sizes, Anthracite Black RAL 7016 finish, `U = 1.2 W/m²K`, PAS 24 / Part Q certification, and habitable-sized trickle vent equivalent areas (`mm²`).

### Pack 6 — Roofing & Cladding Suppliers (`06-roofing-cladding/`)
*Status: `FOR ENVELOPE & CLADDING TENDER`*
* **RC-01 — Roof Panel Layup, Flashing Profiles & Cladding Zones (`1:50` & `1:10` + `CLADDING_SCHEDULE.csv`):** Kingspan QuadCore KS1000RW (`120 mm` core + `35 mm` ribs, `U = 0.15 W/m²K`, Anthracite Black) panel length `4045 mm` @ `4.0°` (`32.44 m²` sloped area), `220 mm` deep folded metal fascia & verge trim profiles, `110 mm` rear gutter & downpipe brackets (`Y = 4000..4110`), net/gross cladding areas split between **Front Western Red Cedar (`20 mm` vertical boards)** and **Left/Right/Rear Euroclass A1 `33 mm` Anthracite trapezoidal steel**.

### Pack 7 — M&E Contractors: Electrician, Plumber/G3 & Groundworks (`07-mep-drainage/`)
*Status: `FOR M&E & DRAINAGE TENDER (FUTURE-PROOFED SERVICES)`*
* **ME-01 — Electrical, Fire Alarm & Ventilation Schematic (`1:50`):** Armoured SWA sub-main entry & consumer unit (sized with spare ways for future expansion), BS 7671 bathroom zones (`Zone 0/1/2/Outside`), `16 A` radial + DP isolator for `80 L` unvented water heater, BS 5839-6 LD2 interlinked mains smoke/heat alarm layout, `15 L/s` rear-wall washroom extract fan (`X = 1700`, Outside Zones), and capped insulated `125 mm` rear-wall spare extract duct sleeve (`X = 3900`).
* **ME-02 — Plumbing, G3 Hot Water & Foul/Surface Drainage Schematic (`1:50`):** Cold main entry, `80 L` horizontal wall-mounted G3 unvented cylinder (serving gym shower & washroom) with visible tundish & `22 mm` copper `D2` rear-wall safe discharge (`Z = 140 mm`), foul drainage outlet from rear-left washroom + accessible capped spare rear waste stub (`X = 2511..3500`), and rear gutter downpipe routing to a **BRE Digest 365 soakaway (`≥ 5 m` from all buildings)**.

### Pack 8 — SAP / Energy Assessor (`08-energy-sap/`)
*Status: `THERMAL FABRIC DOSSIER (FUTURE PART L / SAP READINESS)`*
* **EN-01 — Thermal Envelope & Airtightness Continuity Plan/Section (`1:50` + `THERMAL_ELEMENTS_SAP.csv`):** Continuous red thermal boundary line & blue VCL airtightness line across floor/walls/roof, exact net opaque & glazed areas by orientation, full multi-layer material thicknesses & λ-values, `50 mm` continuous external PIR thermal-bridge mitigation notes, glazing U-value & g-value placeholders, and hot-water cylinder/ventilation inputs ready for future SAP assessment without opening up any fabric.

### Pack 9 — Quantity Surveyor / Builders' Merchant (`09-quantities-tendering/`)
*Status: `FOR COST ESTIMATION & MATERIAL TAKE-OFF`*
* **QS-01 — Internal OSB3 Panel Layout & Material Take-Off Summary (`1:50` + `BILL_OF_QUANTITIES.csv`):** Individual vertical `1220 mm` OSB3 internal sheet layouts (including raked side walls & washroom partitions), plus a structured CSV Bill of Quantities covering ground screws, pest barrier, LGSF summary, `100 mm` Rockwool (`m²`), `50 mm` PIR (`m²`), `22 mm` Egger Protect (`m²`), `12 mm` & `18 mm` OSB3 (sheet counts + 10% wastage), `25 × 50 mm` timber battens (linear m), cedar cladding, steel cladding, Kingspan panels, trims, gutter, and `145 mm` plywood skirting.

### Pack 10 — Neighbours, Conveyancer, Lender & Insurer (`10-neighbour-conveyancing/`)
*Status: `FOR INFORMATION & PROPERTY RECORD`*
* **NC-01 — Neighbour Consultation & Property Record Summary Sheet (`1:100` / `1:200`):** Clean, jargon-free visual summary showing exact boundary clearances (`1000 mm` walls, `890 mm` rear gutter — zero boundary encroachment or overhang), modest `3.0 m` max front height tapering down to `2.72 m` at the rear boundary, high-quality Western Red Cedar & Anthracite finishes, non-combustible boundary elevations, and a completion-certificate checklist box (Planning/LDC, Building Control, Part P, G3, Structural Calcs) for future conveyancing.
```
