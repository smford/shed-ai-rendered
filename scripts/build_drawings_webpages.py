"""
Build the complete 5-Option Website documentation portal:
  - site/compare/index.html                       (Side-by-Side 5-Combination Comparison)
  - site/drawings/index.html                      (Master 5-Option Drawings Signpost & 10×5 Matrix)
  - site/drawings/<tag>/index.html                (5 Dedicated Variant Signpost Pages)
  - site/drawings/<tag>/<slug>/index.html         (50 Dedicated Pack Pages with Cross-Option Switching)
  - site/drawings/<slug>/index.html               (Backwards-compatible redirects from v1.0.0 URLs to 3.0m)
"""

from __future__ import annotations

import csv
import html
import sys
from pathlib import Path

REPO_ROOT = Path("/Users/asc/git/shed-ai-rendered")
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from drawings_lib import HEIGHT_VARIANTS, HeightVariant  # noqa: E402

VARIANTS_ROOT = REPO_ROOT / "variants"
SITE_ROOT = REPO_ROOT / "site"
SITE_DRAWINGS = SITE_ROOT / "drawings"
SITE_COMPARE = SITE_ROOT / "compare"
HEIGHT_ORDER = ["3.0m", "3.5m", "4.0m", "8x4.5x3.5m", "8x5x3.5m"]
PILL_META = {
    "3.0m": ("8×4×3.0m", "25.9m²"),
    "3.5m": ("8×4×3.5m", "25.9m²"),
    "4.0m": ("8×4×4.0m", "25.9m²"),
    "8x4.5x3.5m": ("8×4.5×3.5m", "29.7m²"),
    "8x5x3.5m": ("8×5×3.5m", "33.4m²"),
}


def esc(s: object) -> str:
    return html.escape(str(s), quote=True)


def read_csv_rows(path: Path) -> list[list[str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.reader(f))


def get_boq_lookup(tag: str) -> dict[str, dict[str, str]]:
    p = VARIANTS_ROOT / tag / "drawings" / "09-quantities-tendering" / "BILL_OF_QUANTITIES.csv"
    rows = read_csv_rows(p)
    headers = rows[0]
    out: dict[str, dict[str, str]] = {}
    for r in rows[1:]:
        d = dict(zip(headers, r))
        out[d["Item_Description"]] = d
    return out


def get_cladding_lookup(tag: str) -> dict[str, dict[str, str]]:
    p = VARIANTS_ROOT / tag / "drawings" / "06-roofing-cladding" / "CLADDING_SCHEDULE.csv"
    rows = read_csv_rows(p)
    headers = rows[0]
    return {r[0]: dict(zip(headers, r)) for r in rows[1:]}


def get_packs_for_variant(v: HeightVariant) -> list[dict]:
    h_m = f"{v.max_h / 1000:.2f} m"
    rear_m = f"{v.rear_eaves / 1000:.2f} m"
    ext_d_mm = int(v.ext_d)
    str_d_mm = int(v.str_y1 - 132)
    cler_mm = int(v.cler_h)
    transom_mm = int(v.transom_h)
    frieze_mm = int(v.upper_cedar_frieze)
    clr_f = int(v.clear_front)
    clr_r = int(v.clear_rear)
    glaz_m2 = f"{v.total_so_glazing_m2:.2f} m²"
    cedar_net = f"{v.front_wall_net_m2:.2f} m²"
    steel_tot = f"{v.rear_wall_m2 + 2 * v.side_wall_m2:.2f} m²"
    tall_wall = v.max_h > 3000.0
    bc_regime = (
        f"Mandatory Full Building Regulations package ({v.gia_m2:.2f} m² GIA > 30 m² Class 6 threshold)"
        if v.gia_m2 >= 30.0
        else f"Voluntary habitable-grade Building Control package ({v.gia_m2:.2f} m² GIA < 30 m² Class 6 threshold)"
    )
    screw_grid = f"5×{len(v.screw_ys)}"
    rj_count = len(v.roof_joist_xs)
    rj_d = int(v.roof_joist_d)
    rj_cc = int(v.roof_joist_cc)
    nogging_note = (
        "Includes continuous horizontal mid-height LGSF noggings at Z = +1500 mm across all walls & full-height partitions for stud slenderness control."
        if tall_wall
        else "Standard single-tier stud height between floor rim-beam and sloped roof ring-header / rear top plate."
    )
    osb_note = (
        "Two-tier vertical 18 mm OSB3 sheet layout (2440 mm lower tier Z = 231..2671 + trimmed upper tier to sloped roof joists) with crisp butt-joint seams."
        if tall_wall
        else "Single-tier vertical 18 mm OSB3 sheet layout trimmed cleanly to the 4.0° sloped roof joists with zero-gap butt joints."
    )

    return [
        {
            "num": "01",
            "slug": "01-planning",
            "category": "council",
            "category_label": "Local Council",
            "audience": "Local Council — Planning Permission",
            "short_title": "Planning Permission Pack",
            "status": "For Planning",
            "scales": "1:200 · 1:1250 · 1:100 · 1:50",
            "summary": f"Clean Householder Planning submission pack for the {v.label} option (8000 × {ext_d_mm} mm, {h_m} front / {rear_m} rear), focused strictly on external massing, Western Red Cedar & Anthracite finishes, {cler_mm} mm clerestories, 1000 mm / 890 mm boundary setbacks, and unambiguous incidental Workshop & Home Gym use.",
            "highlights": [
                f"Drafted strictly as an Unfurnished Hobby Workshop & Home Gym ({v.workshop_m2:.2f} m²) + Washroom/WC (2.52 m², 838 mm pocket door) = {v.gia_m2:.2f} m² GIA — zero residential or kitchen cues.",
                f"Overall front roofline {h_m} tapering at 4.0° to {rear_m} rear eaves, with {cler_mm} mm proportioned clerestories ({transom_mm} mm cedar transom, {frieze_mm} mm upper cedar frieze).",
                "Confirms 1000 mm setbacks on Left, Right & Rear boundaries and 890 mm clear setback from the rear box gutter — zero boundary encroachment and zero side/rear windows.",
                "Includes a dedicated 1:1250 Ordnance Survey Location Plan placeholder box and on-site BRE 365 soakaway intent ready for Planning Portal validation.",
            ],
            "tbc_notes": [
                "Insert a licensed 1:1250 Ordnance Survey Location Plan extract before submitting on the UK Planning Portal.",
                "Confirm Site Address, Postcode, True North compass orientation, distance to main dwelling, and existing ground slope.",
            ],
            "sheets": [
                ("PL-01", "Proposed Site / Block Plan & OS Location Placeholder", "1:200 & 1:1250", "PL-01_Site_Block_Plan", f"Site block plan showing 8000 × {ext_d_mm} mm ({v.gea_m2:.2f} m² GEA) footprint, 1000 mm / 890 mm boundary setbacks, indicative BRE 365 soakaway ≥ 5.0 m clear, and 1:1250 OS Location Plan placeholder."),
                ("PL-02", "Proposed Unfurnished Floor Plan & Roof Plan", "1:50 & 1:100", "PL-02_Proposed_Floor_and_Roof_Plan", f"Clean open Workshop & Gym + Washroom/WC layout ({v.gia_m2:.2f} m² GIA) with standardised 838 mm pocket door, paired with 1:100 Kingspan KS1000RW 4.0° monopitch roof plan ({v.roof_plan_m2:.2f} m² drained plan area)."),
                ("PL-03", f"Proposed Elevations ({v.label}: {h_m} Front / {rear_m} Rear)", "1:100", "PL-03_Proposed_Elevations", f"All four elevations showing +{h_m} max front height, +{rear_m} rear eaves, {cler_mm} mm clerestories, Western Red Cedar front facade, and Euroclass A1 Anthracite steel boundary walls."),
                ("PL-04", "Planning Design, Incidental Use & Material Schedule", "NTS", "PL-04_Planning_Design_and_Materials", "Summary tables of areas, heights, setbacks, external finishes, Planning Portal submission checklist, and formal Incidental Non-Residential Use statement."),
            ],
            "csv": None,
        },
        {
            "num": "02",
            "slug": "02-building-control",
            "category": "council",
            "category_label": "Local Council",
            "audience": "Local Council — Building Control",
            "short_title": "Building Control Full Plans",
            "status": "For Building Control",
            "scales": "1:50 · 1:10" + (" · 1:20" if tall_wall else ""),
            "summary": f"{bc_regime} proving Parts A, B, C, F, G, H, K, L, M, P & Q compliance across the unfurnished shell so future habitable Change of Use requires zero structural rework.",
            "highlights": [
                "Detailed 1:50 GA Floor Plan tagging Wall Types W1 (256 mm Cedar), W2 (269 mm Euroclass A1 Steel), and full-height P1 (142 mm Washroom with 838 mm pocket door), Part M4(1) clearances, Part B egress windows, LD2 alarms, and Part F ventilation.",
                f"Full Cross Section A-A & Longitudinal Section B-B detailing every Z-datum from ±0.000 GL through FFL +0.231 m up to +{h_m} Kingspan crests (clear ceiling {clr_f} → {clr_r} mm, {rj_d} mm roof joists @ {rj_cc} c/c).",
                f"Enlarged construction details covering Ground Screw / Floor / Front Wall base, 269 mm Euroclass A1 Boundary Wall horizontal section, Front {cler_mm} mm Clerestory Header & 220 mm Fascia, and Rear 45 mm Overhang / 110 mm Gutter.",
                f"Complete Parts A–Q compliance matrix, Part L elemental U-value table (0.11–0.20 W/m²K), Part G3 hot-water schematic, and Part H3 soakaway specification ({v.roof_plan_m2:.2f} m² drained roof).",
            ],
            "tbc_notes": [
                "Attach stamped Part A Eurocode 3 calculations from the appointed LGSF manufacturer's Chartered Structural Engineer (especially tall-wall wind/slenderness & longer roof span checks) and ground screw torque certificates.",
                "Retain dated BREL photographic evidence of the continuous 50 mm PIR, 100 mm Rockwool, and warm-side VCL during construction for future Part L/SAP sign-off.",
            ],
            "sheets": [
                ("BC-01", "Detailed General Arrangement Floor Plan", "1:50", "BC-01_Detailed_GA_Floor_Plan", "Annotated technical GA plan with wall/partition type tags, 838 mm pocket door + 10 mm Part F undercut, Part M4(1) washroom zone, Part B egress windows, LD2 alarms, 15 L/s fan, Ø125 mm spare duct sleeve, and solid front pier."),
                ("BC-02", "Cross Section A-A & Longitudinal Section B-B", "1:50", "BC-02_Sections_AA_and_BB", f"Front-to-rear ({ext_d_mm} mm) and left-to-right sections detailing the complete 0–{int(v.max_h)} mm elevation stack, 4.0° slope, full-height washroom partition, {rj_d} mm unlined roof joists, and 890 mm rear gutter clearance."),
                ("BC-03", "Typical Construction Details (Base, Wall, Clerestory & Gutter)", "1:10 / 1:20", "BC-03_Typical_Construction_Details", f"Enlarged details of (01) Ground Screw / Floor / Front Wall base, (02) 269 mm Euroclass A1 Boundary Steel Wall horizontal section, (03A) Front {cler_mm} mm Clerestory Header & 220 mm Fascia, and (03B) Rear Overhang & Gutter."),
                ("BC-04", "UK Building Regulations Compliance Matrix & G3 / H3 Schematics", "NTS", "BC-04_Building_Regs_Compliance_Matrix", "Approved Documents A–Q compliance matrix, Part L elemental U-value table, Part G3 horizontal 80 L cylinder + tundish + D2 discharge schematic, and Part H3 BRE 365 soakaway note."),
            ],
            "csv": None,
        },
        {
            "num": "03",
            "slug": "03-lgsf-manufacturer",
            "category": "structure",
            "category_label": "Structure & Envelope",
            "audience": "LGSF Manufacturer & Structural Engineer",
            "short_title": "LGSF Steel Frame Tender Pack",
            "status": "For Structural Tender",
            "scales": "1:50 · 1:25",
            "summary": f"Pure structural steel geometry ({v.label}) for cold-formed 106 mm / {rj_d} mm Light Gauge Steel Frame (LGSF) pricing, roll-forming detailing, and Eurocode 3 Part A structural engineering sign-off.",
            "highlights": [
                f"7710 × {str_d_mm} mm structural steel floor chassis (X=145..7855, Y=132..{int(v.str_y1)}) with 19 joists @ 400 mm c/c and bridging spines aligned over the {screw_grid} ({v.screw_count}) ground screw grid.",
                f"{rj_count} sloped {rj_d} mm roof joists @ {rj_cc} mm c/c carried at the front by a continuous full-width boxed {rj_d} mm ring-header over all three 2000 mm clerestories.",
                f"Unfolded elevations of all 4 external wall panels showing all 10 double boxed king posts, {transom_mm} mm transom headers, solid future-partition pier (X=5000..5350), and rear backing zone. {nogging_note}",
                "Full-height washroom partition framing (WP-01 / WP-02) detailing the standardised 838 mm pocket cassette bay (373 + 889 + 838 mm) and 505 mm concealed cistern bay.",
            ],
            "tbc_notes": [
                "NOT FOR MANUFACTURE UNTIL STRUCTURAL SIGN-OFF: Final steel section gauges, lip dimensions, tall-wall wind-post checks, roof joist deflection (L/360), web stiffeners over ground screws, and screw schedules must be engineered and stamped by the LGSF supplier's Chartered Structural Engineer.",
                "Design floor chassis for habitable domestic imposed loads (≥ 1.5 kN/m² + 0.5 kN/m² partition allowance + 2.0 kN point load).",
            ],
            "sheets": [
                ("ST-01", "Structural Grid, Floor Chassis & Ground Screw Reactions", "1:50", "ST-01_Structural_Grid_and_Floor_Chassis", f"Floor perimeter ring-beam (7710 × {str_d_mm} mm), 19 interior 106×50 mm joists @ 400 mm c/c, bridging spine(s), and {v.screw_count} ({screw_grid}) ground screw reaction coordinates."),
                ("ST-02", "Roof Joist & Boxed Header Framing Plan (4.0° Pitch)", "1:50", "ST-02_Roof_Joist_and_Header_Plan", f"{rj_count} sloped {rj_d} mm roof joists @ {rj_cc} mm c/c, continuous 7710 mm boxed front ring-header spanning three 2000 mm clerestories, king-post bearing points, and rear rim joist."),
                ("ST-03", f"Unfolded External LGSF Wall Panel Framing ({v.label})", "1:50", "ST-03_External_Wall_Panel_Elevations", f"Front (WF-01), Rear (WR-01), Left raked (WL-01), and Right raked (WRt-01) panel frames scaled to 8000 × {ext_d_mm} × {int(v.max_h)} mm with exact stud centres, king posts, solid pier, and lateral noggings."),
                ("ST-04", "Full-Height Washroom Partition Framing & Opening Schedule", "1:50" if tall_wall else "1:25", "ST-04_Internal_Partition_Framing_and_Schedule", "Elevations of full-height Washroom Front (WP-01 with 889 mm steel pocket cassette + 838 mm clear doorway) and Right Return (WP-02 with 505 mm cistern bay) plus Structural Openings table."),
            ],
            "csv": ("LGSF_OPENINGS_AND_MEMBERS.csv", f"LGSF Structural Members & Openings Schedule — {v.label} (CSV)"),
        },
        {
            "num": "04",
            "slug": "04-foundations-groundscrews",
            "category": "structure",
            "category_label": "Structure & Envelope",
            "audience": "Ground Screw & Foundation Installer",
            "short_title": "Ground Screw Setting-Out Pack",
            "status": "For Foundation Tender",
            "scales": "1:50 · 1:10",
            "summary": f"Exact setting-out grid for all {v.screw_count} hot-dip galvanised helical ground screws ({screw_grid} grid), {v.diag_check_mm} mm diagonal squaring check, 1150 mm boundary clearances, and +50 mm laser-levelled bracket bearing detail.",
            "highlights": [
                f"All {v.screw_count} screw coordinates figured cleanly: X = 150, 2075, 4000, 5925, 7850 × Y = {', '.join(str(int(round(y))) for y in v.screw_ys)} mm.",
                f"Built-in diagonal squaring verification ({v.diag_check_mm} mm across 7700 × {int(v.screw_ys[-1] - 150)} mm perimeter grid) for accurate site setting out.",
                "1150 mm clearance from Left, Right & Rear boundaries to screw centres — ample room for handheld or mini-excavator torque drivers.",
                f"1:10 bearing detail showing Ø140 mm flange at Z = +50 mm, 3 mm pest barrier sheet, and bolted 106 mm LGSF floor rim-beam (verify uplift/wind reactions for {v.label}).",
            ],
            "tbc_notes": [
                "Perform CAT & Genny underground service scan and confirm foul/water routes clear of rear screws before installation.",
                f"Provide site torque / pull-out load test certificate (BS EN ISO 1461) matched to the {v.label} Part A wind uplift & gravity reaction loads.",
            ],
            "sheets": [
                ("FD-01", "Ground Screw Setting-Out Plan & Bearing Detail", "1:50 & 1:10", "FD-01_Ground_Screw_Setting_Out_Plan", f"1:50 {v.screw_count}-screw ({screw_grid}) setting-out grid with boundary offsets & {v.diag_check_mm} mm diagonal check, 1:10 screw head bearing detail, load-table placeholders, and mandatory pre-installation checks."),
            ],
            "csv": None,
        },
        {
            "num": "05",
            "slug": "05-glazing-doors",
            "category": "structure",
            "category_label": "Structure & Envelope",
            "audience": "Window & Door Fabricator",
            "short_title": "Glazing & Door Schedule",
            "status": "For Glazing Tender",
            "scales": "1:25",
            "summary": f"Complete fabrication schedule for all 6 front-elevation Anthracite Black (RAL 7016) aluminium units ({glaz_m2} total SO) — featuring 2000 × {cler_mm} mm clerestories, Uw ≤ 1.2 W/m²K, PAS 24, Part K safety glazing, Part B egress hinges, and 32,000 mm² trickle vents.",
            "highlights": [
                f"1:25 external elevations of D1 (2000 × 2100 mm low-threshold French door), W1 & W2 (1000 × 1905 mm tall windows), and C1–C3 (2000 × {cler_mm} mm clerestories, Z = {int(v.cler_b)}..{int(v.cler_t)} mm).",
                "W1 & W2 explicitly specify side-hung 90° Part B fire-escape egress hinges (≥ 0.33 m² clear opening, sill 195 mm above FFL) so future sleeping use requires zero glazing replacement.",
                "Part K toughened/laminated safety glass mandated on D1, W1 & W2 (below 800 mm critical height) plus PAS 24 security certification.",
                f"Total glazed Structural Opening area = {glaz_m2} across 6 units, with integrated head trickle vents delivering 32,000 mm² total Equivalent Area (Part F habitable-ready).",
            ],
            "tbc_notes": [
                "Fabricator to verify exact Structural Opening (SO) site measurements and apply standard 10 mm manufacturing fitting tolerance prior to glass ordering.",
                "Supply FENSA / Certass certificate and manufacturer Uw & g-value datasheets for Building Control & Part O solar gain check.",
            ],
            "sheets": [
                ("GL-01", f"External Window & Door Schedule ({v.label} · {cler_mm} mm Clerestories)", "1:25", "GL-01_Window_and_Door_Schedule", f"1:25 elevated drawings of D1, W1/W2, and 2000 × {cler_mm} mm C1–C3 clerestories with opening swing indicators, trickle vents, and complete schedule table."),
            ],
            "csv": ("GLAZING_SCHEDULE.csv", f"External Glazing & Ironmongery Schedule — {v.label} (CSV)"),
        },
        {
            "num": "06",
            "slug": "06-roofing-cladding",
            "category": "structure",
            "category_label": "Structure & Envelope",
            "audience": "Roofing & Cladding Suppliers",
            "short_title": "Roofing, Flashings & Cladding",
            "status": "For Envelope Tender",
            "scales": "1:50 · 1:10",
            "summary": f"Envelope supply pack ({v.label}) covering the 8 modular Kingspan QuadCore KS1000RW roof panels ({v.roof_sloped_m2:.2f} m² sloped, {v.roof_sloped_len_mm} mm sheet length), 220 mm folded metal fascia/verge profiles, 110 mm rear box gutter, {cedar_net} net Western Red Cedar front, and {steel_tot} Euroclass A1 boundary steel.",
            "highlights": [
                f"Modular 1:50 Kingspan KS1000RW layup (8 × 1000 × {v.roof_sloped_len_mm} mm true sloped length @ 4.0°, {v.roof_sloped_m2:.2f} m² sloped area, U = 0.15 W/m²K, white internal liner for unlined ceiling).",
                f"1:10 folded metal flashing profiles for the 220 mm front fascia (8.02 m), 220 mm raked verges (2 × {v.roof_sloped_len_mm / 1000:.2f} m), and 110 × 75 mm rear box gutter.",
                f"Exact {v.label} net cladding split: {cedar_net} net vertical Western Red Cedar front vs. {steel_tot} Euroclass A1 Anthracite trapezoidal steel across Left, Right & Rear boundary walls.",
            ],
            "tbc_notes": [
                "Confirm Euroclass A1 non-combustible certification for all three boundary steel cladding elevations (1.0 m boundary rule).",
                "Include stainless lost-head nails for Western Red Cedar and colour-matched RAL 7016 fasteners + cavity insect mesh strips.",
            ],
            "sheets": [
                ("RC-01", f"Roof Panel Layup, Flashing Profiles & Cladding Zones ({v.label})", "1:50 & 1:10", "RC-01_Roof_Layup_Flashings_and_Cladding", "1:50 Kingspan KS1000RW layup plan, 1:10 folded fascia/verge/gutter profiles, and dimension-adjusted cladding/roofing area supply schedule."),
            ],
            "csv": ("CLADDING_SCHEDULE.csv", f"Roofing, Cladding & Flashings Supply Schedule — {v.label} (CSV)"),
        },
        {
            "num": "07",
            "slug": "07-mep-drainage",
            "category": "trades",
            "category_label": "Trades & Energy",
            "audience": "M&E Contractors (Part P, Part G3 & Groundworks)",
            "short_title": "M&E, G3 Hot Water & Drainage",
            "status": "For M&E & Drainage Tender",
            "scales": "1:50 · 1:200",
            "summary": f"Two-sheet services & drainage pack ({v.label}) for Electrician (Part P / BS 7671), Plumber/G3 Installer (80 L unvented cylinder), and Groundworks (foul sewer + BRE Digest 365 rainwater soakaway for {v.roof_plan_m2:.2f} m² roof).",
            "highlights": [
                "ME-01 details the 63 A-capable armoured SWA sub-main, 10-way RCBO Consumer Unit (3 spare ways), BS 7671 Section 701 bathroom zones, BS 5839-6 LD2 interlinked fire alarms, 15 L/s washroom fan (Outside Zones), and capped Ø125 mm spare rear duct sleeve.",
                f"ME-02 details the rear-wall bolted 80 L horizontal G3 unvented cylinder, visible tundish, 22 mm copper D2 discharge (Z = +140 mm), back-to-back washroom foul drain + capped spare rear waste stub, and 1:200 BRE 365 soakaway schematic ({v.roof_plan_m2:.2f} m² roof, ≥ 5.0 m clear).",
                "Zero punctures through warm-side VCL or 50 mm external PIR — surface/dado cable routes and pre-installed rear wall sleeves.",
            ],
            "tbc_notes": [
                "Confirm existing domestic foul manhole invert level, electrical earthing arrangement (PME vs TT), and SWA volt-drop on site.",
                "Perform BRE Digest 365 percolation trial pit prior to final soakaway crate sizing; issue Part P (NICEIC/NAPIT) & G3 certificates on completion.",
            ],
            "sheets": [
                ("ME-01", "Electrical, Fire Alarm (LD2) & Ventilation Schematic", "1:50", "ME-01_Electrical_Fire_and_Ventilation", "1:50 plan showing RCBO Consumer Unit, SWA sub-main, BS 7671 bathroom zones 0/1/2/Outside, 16 A water heater isolator, LD2 interlinked fire alarms, 15 L/s fan, and capped Ø125 mm spare rear sleeve."),
                ("ME-02", "Plumbing, Part G3 Hot Water & Foul / Surface Drainage", "1:50 & 1:200", "ME-02_Plumbing_G3_and_Drainage", "1:50 plumbing & foul drainage layout (80 L horizontal G3 cylinder, D2 rear exit, washroom & capped spare rear waste stub) plus 1:200 BRE 365 soakaway siting schematic."),
            ],
            "csv": None,
        },
        {
            "num": "08",
            "slug": "08-energy-sap",
            "category": "trades",
            "category_label": "Trades & Energy",
            "audience": "SAP / Energy Assessor",
            "short_title": "SAP & Part L Thermal Dossier",
            "status": "Thermal Fabric Dossier",
            "scales": "1:50",
            "summary": f"Thermal envelope & airtightness continuity dossier ({v.label}, {v.gia_m2:.2f} m² GIA) proving that the unfurnished build already satisfies UK Part L new-dwelling elemental U-value targets — with exact wall/glazing areas ({glaz_m2} glazed) ready for SAP & Part O entry.",
            "highlights": [
                "Continuous Red Thermal Loop (50 mm floor PIR + 50 mm continuous external wall PIR + 120 mm Kingspan KS1000RW + 100 mm Rockwool) and Blue VCL Airtightness Loop.",
                "Estimated U-values: Roof 0.11 W/m²K (0.15 panel alone), Walls 0.20 W/m²K, Floor 0.19 W/m²K, Glazing 1.20 W/m²K — every element meets Part L new-dwelling thresholds.",
                f"Heated internal volume scales cleanly with dimensions ({v.int_volume_m3:.1f} m³ for {v.label}; total glazing {glaz_m2} — check Part O solar gain if south/west-facing).",
                "Exported CSV lists every exact net opaque & glazed area, thickness, λ-value, and U-value for direct SAP software entry.",
            ],
            "tbc_notes": [
                f"Confirm True North glazing orientation (Part O solar gain check is especially relevant with {glaz_m2} front glazing) and manufacturer glazing g-value datasheet.",
                "Maintain dated photographic evidence (BREL record) of insulation & taped VCL laps during construction.",
            ],
            "sheets": [
                ("EN-01", f"Thermal Envelope & Airtightness Continuity ({v.label})", "1:50", "EN-01_Thermal_Envelope_and_Airtightness", f"1:50 cross section illustrating continuous red thermal boundary and blue VCL airtightness line, complete {v.label} SAP element table, and {v.int_volume_m3:.1f} m³ heated volume metrics."),
            ],
            "csv": ("THERMAL_ELEMENTS_SAP.csv", f"SAP / Part L Thermal Element Inputs — {v.label} (CSV)"),
        },
        {
            "num": "09",
            "slug": "09-quantities-tendering",
            "category": "cost",
            "category_label": "Cost & Property",
            "audience": "Quantity Surveyor / Builders' Merchant",
            "short_title": "OSB3 Panel Layout & BOQ",
            "status": "For Cost Estimation",
            "scales": "1:50",
            "summary": f"Complete Bill of Quantities for the {v.label} variant ({v.gia_m2:.2f} m² GIA) derived directly from the 3D BIM geometry, paired with unfolded 1:50 layouts of every individual vertical 1220 mm × 18 mm OSB3 wall and full-height partition sheet.",
            "highlights": [
                f"Unfolded 1:50 internal OSB3 cutting layouts for Front, Rear, Left & Right raked walls, and both faces of the full-height Washroom partitions. {osb_note}",
                f"Full 19-line {v.label} Bill of Quantities CSV covering {v.screw_count} ground screws, pest barrier, Rockwool, continuous PIR, Egger Protect, 12 mm & 18 mm OSB3 sheets, battens, cladding, Kingspan panels, 838 mm pocket kit, and skirting.",
                "Includes explicit 10–15% cutting/wastage allowances for accurate merchant quoting and cost comparison across all 5 size/height options.",
            ],
            "tbc_notes": [
                "Price specialist sub-packages separately using their dedicated tender packs: LGSF kit (Pack 03), Glazing (Pack 05), Kingspan/Cladding (Pack 06), and M&E/Soakaway (Pack 07).",
            ],
            "sheets": [
                ("QS-01", f"Internal 18 mm OSB3 Panel Layout & Material Take-Off ({v.label})", "1:50", "QS-01_OSB3_Panel_Layout_and_Takeoff", f"Unfolded 1:50 layouts of all butt-jointed vertical 18 mm OSB3 internal sheets ({v.label}) alongside summary material take-off table."),
            ],
            "csv": ("BILL_OF_QUANTITIES.csv", f"Complete Bill of Quantities with Wastage Allowances — {v.label} (CSV)"),
        },
        {
            "num": "10",
            "slug": "10-neighbour-conveyancing",
            "category": "cost",
            "category_label": "Cost & Property",
            "audience": "Neighbours, Conveyancer, Lender & Insurer",
            "short_title": "Neighbour & Property Record",
            "status": "For Information & Record",
            "scales": "1:200 · 1:100",
            "summary": f"Jargon-free consultation and property record sheet ({v.label}) reassuring adjoining neighbours on setbacks, privacy, and zero encroachment, while providing a completion-certificate checklist for future conveyancing and insurance.",
            "highlights": [
                "Clear 1:200 visual proof of 1.00 m wall setbacks on all 3 boundaries and 0.89 m rear gutter clearance — zero overhang or rainwater run-off onto neighbour land.",
                f"1:100 Front Cedar and {ext_d_mm} mm Side Raked profile clearly showing the {h_m} front height tapering at 4.0° down to {rear_m} at the rear boundary with ZERO side or rear windows.",
                "Explains low-impact screw pile installation (no deep concrete trenches near boundary tree roots) and Euroclass A1 fire-safe boundary steel.",
                "Built-in 7-item Conveyancing & Insurer Completion Certificate Checklist (Planning Permission, Building Control, Part A SE Calcs, Part P EIC, Part G3, FENSA/PAS 24, BREL thermal photos).",
            ],
            "tbc_notes": [
                "Update Site Address and True North before sharing with adjoining neighbours or filing in your property conveyancing folder.",
            ],
            "sheets": [
                ("NC-01", f"Neighbour Consultation & Property Record ({v.label})", "1:200 & 1:100", "NC-01_Neighbour_and_Property_Record", f"Clean visual boundary setback plan, {h_m}/{rear_m} height & finish elevations, 6 key neighbour reassurances, and property conveyancing/insurer completion checklist."),
            ],
            "csv": None,
        },
    ]


def render_header(
    root_rel: str,
    active_nav: str,
    active_height: str | None,
    height_link_fn,
    compare_href: str,
    brand_sub: str = "CIAT Parametric BIM/CAD · 5 Size & Height Combinations",
) -> str:
    nav_links = [
        (f"{root_rel}index.html" + (f"?height={active_height}" if active_height in HEIGHT_VARIANTS else ""), "3D Walkthrough", active_nav == "3d"),
        (compare_href, "Compare All 5", active_nav == "compare"),
        (f"{root_rel}site-fit/index.html", "Site Fit (Parcel)", active_nav == "site-fit"),
        (f"{root_rel}drawings/index.html", "Drawing Packs (10)", active_nav == "drawings"),
    ]
    nav_html = "\n        ".join(
        f'<a href="{esc(href)}"{" style=\"color:var(--cedar-dark);font-weight:700;\"" if is_act else ""}>{esc(label)}</a>'
        for href, label, is_act in nav_links
    )

    pills = []
    for tag in HEIGHT_ORDER:
        short_lbl, gia_sub = PILL_META[tag]
        is_act = active_height == tag
        cls = "height-pill is-active" if is_act else "height-pill"
        aria = ' aria-current="page"' if is_act else ""
        href = height_link_fn(tag)
        pills.append(
            f'<a class="{cls}" href="{esc(href)}"{aria}>{esc(short_lbl)} <small>· {esc(gia_sub)}</small></a>'
        )
    compare_cls = "height-pill is-compare is-active" if active_height == "compare" else "height-pill is-compare"

    return f"""  <header class="site-header">
    <div class="container header-inner">
      <div class="brand">
        <a href="{esc(root_rel)}index.html" style="display:flex;align-items:center;gap:0.75rem;text-decoration:none;color:inherit;">
          <span class="brand-mark" aria-hidden="true"></span>
          <div>
            <p class="brand-title">UK Garden Outbuilding</p>
            <p class="brand-sub">{esc(brand_sub)}</p>
          </div>
        </a>
      </div>
      <nav class="header-nav" aria-label="Primary">
        {nav_html}
        <a class="nav-repo" href="https://github.com/smford/shed-ai-rendered" target="_blank" rel="noopener">GitHub Repo</a>
      </nav>
    </div>
    <div class="height-bar" role="region" aria-label="Building size and height variant switcher">
      <div class="container height-bar-inner">
        <div class="height-bar-group">
          <span class="height-bar-label">Design Option:</span>
          {''.join(pills)}
        </div>
        <div class="height-bar-group">
          <a class="{compare_cls}" href="{esc(compare_href)}">⇄ Compare All 5</a>
        </div>
      </div>
    </div>
  </header>"""


def render_footer(root_rel: str, subtitle: str) -> str:
    return f"""  <footer class="site-footer">
    <div class="container footer-inner">
      <p style="margin:0;">{esc(subtitle)}</p>
      <p style="margin:0;">
        <a href="{esc(root_rel)}index.html">← 3D BIM Showcase</a> ·
        <a href="{esc(root_rel)}compare/index.html">Compare All 5</a> ·
        <a href="{esc(root_rel)}site-fit/index.html">Site Fit (Parcel)</a> ·
        <a href="{esc(root_rel)}drawings/index.html">Drawing Packs Hub</a> ·
        <a href="https://github.com/smford/shed-ai-rendered/blob/main/DRAWINGS_PROMPT.md" target="_blank" rel="noopener">DRAWINGS_PROMPT.md</a>
      </p>
    </div>
  </footer>"""


def render_dialog() -> str:
    return """  <dialog id="sheet-lightbox" class="sheet-dialog" closedby="any">
    <div class="sheet-dialog-bar">
      <h3 data-dlg-title>Preview</h3>
      <div class="sheet-dialog-actions">
        <a class="btn-sm btn-svg" data-dlg-svg href="#" target="_blank" rel="noopener">Open Full Image / SVG</a>
        <a class="btn-sm btn-pdf" data-dlg-pdf href="#" download>Download A3 PDF</a>
        <button type="button" class="sheet-dialog-close" data-dlg-close>Close ✕</button>
      </div>
    </div>
    <div class="sheet-dialog-body">
      <img data-dlg-img src="" alt="">
    </div>
  </dialog>"""


def render_csv_section(tag: str, pack_slug: str, csv_info: tuple[str, str] | None) -> str:
    if not csv_info:
        return ""
    csv_name, csv_title = csv_info
    csv_path = VARIANTS_ROOT / tag / "drawings" / pack_slug / csv_name
    rows = read_csv_rows(csv_path)
    if not rows:
        return ""
    headers = rows[0]
    body_rows = rows[1:]
    th_html = "".join(f"<th>{esc(h.replace('_', ' '))}</th>" for h in headers)
    tr_html = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in body_rows)
    return f"""    <section id="schedule-csv" class="section" style="padding-top:0;">
      <div class="container">
        <div class="csv-wrap">
          <div class="csv-head">
            <h3>{esc(csv_title)} ({len(body_rows)} Rows)</h3>
            <a class="btn-sm btn-pdf" href="./{esc(csv_name)}" download>Download {esc(csv_name)}</a>
          </div>
          <div class="table-scroll">
            <table class="csv-table">
              <thead><tr>{th_html}</tr></thead>
              <tbody>
                {tr_html}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </section>"""


# ==============================================================================
# 1. SIDE-BY-SIDE COMPARISON PAGE (site/compare/index.html)
# ==============================================================================
def build_compare_page() -> None:
    boq = {tag: get_boq_lookup(tag) for tag in HEIGHT_ORDER}
    clad = {tag: get_cladding_lookup(tag) for tag in HEIGHT_ORDER}

    def boq_order(tag: str, substr: str) -> str:
        for k, d in boq[tag].items():
            if substr in k:
                return f"{d['Order_Quantity']} {d['Unit']} (net {d['Net_Quantity']})"
        return "—"

    iso_cards = []
    plan_cards = []
    elev_cards = []
    eye_cards = []
    cut_cards = []

    for tag in HEIGHT_ORDER:
        v = HEIGHT_VARIANTS[tag]
        iso_src = f"../variants/{tag}/renders/01_exterior_front_iso.png"
        eye_src = f"../variants/{tag}/renders/05_interior_eyelevel_front.png"
        cut_src = f"../variants/{tag}/renders/06_interior_cutaway_furnished.png"
        plan_svg = f"../drawings/{tag}/01-planning/PL-02_Proposed_Floor_and_Roof_Plan.svg"
        plan_pdf = f"../drawings/{tag}/01-planning/PL-02_Proposed_Floor_and_Roof_Plan.pdf"
        elev_svg = f"../drawings/{tag}/01-planning/PL-03_Proposed_Elevations.svg"
        elev_pdf = f"../drawings/{tag}/01-planning/PL-03_Proposed_Elevations.pdf"

        if v.gia_m2 >= 30.0:
            badge_cls = "compare-badge is-bc-warn"
            badge_txt = f"{v.gia_m2:.2f} m² · Mandatory BC"
        elif tag == "8x4.5x3.5m":
            badge_cls = "compare-badge is-sweet"
            badge_txt = f"{v.gia_m2:.2f} m² · Max <30m²"
        else:
            badge_cls = "compare-badge"
            badge_txt = f"{int(v.max_h)} / {int(v.rear_eaves)} mm"

        iso_cards.append(
            f"""          <article class="compare-card">
            <div class="compare-card-head">
              <h3>{esc(v.label)}</h3>
              <span class="{badge_cls}">{esc(badge_txt)}</span>
            </div>
            <button type="button" class="image-trigger" data-sheet-open
              data-sheet-title="{esc(v.label)} — Exterior Front Isometric (8000 × {int(v.ext_d)} × {int(v.max_h)} mm)"
              data-sheet-svg="{esc(iso_src)}" data-sheet-pdf="">
              <img src="{esc(iso_src)}" alt="{esc(v.label)} exterior front isometric render" width="1600" height="900">
            </button>
            <div class="compare-card-body">
              <dl class="compare-specs-mini">
                <div><dt>Net Internal Area</dt><dd>{v.gia_m2:.2f} m² ({'&lt;30m²' if v.gia_m2 < 30 else '&gt;30m² BC'})</dd></div>
                <div><dt>Clear Ceiling</dt><dd>{int(v.clear_front)} → {int(v.clear_rear)} mm</dd></div>
                <div><dt>Clerestories / Screws</dt><dd>{int(v.cler_h)} mm · {v.screw_count} screws</dd></div>
                <div><dt>Roof Joists / Bedroom</dt><dd>{int(v.roof_joist_d)}@{int(v.roof_joist_cc)} · {v.bedroom_m2:.2f} m²</dd></div>
              </dl>
              <div class="compare-actions">
                <a class="btn-sm-link is-primary" href="../index.html?height={esc(tag)}">Explore in 3D →</a>
                <a class="btn-sm-link" href="../drawings/{esc(tag)}/index.html">10 Drawing Packs</a>
              </div>
            </div>
          </article>"""
        )

        plan_cards.append(
            f"""          <article class="compare-card">
            <div class="compare-card-head">
              <h3>{esc(v.short_dims)} — PL-02</h3>
              <span class="{badge_cls}">{v.gia_m2:.2f} m² GIA</span>
            </div>
            <button type="button" class="image-trigger svg-elev-trigger" data-sheet-open
              data-sheet-title="{esc(v.label)} — PL-02 Proposed Floor & Roof Plan (Scale 1:50 & 1:100 @ A3)"
              data-sheet-svg="{esc(plan_svg)}" data-sheet-pdf="{esc(plan_pdf)}">
              <img src="{esc(plan_svg)}" alt="{esc(v.label)} PL-02 scaled floor and roof plan" loading="lazy">
            </button>
            <div class="compare-card-body">
              <p class="pack-summary">Internal clear <code>7462 × {int(v.int_d)} mm</code> ({v.gia_m2:.2f} m² GIA; {v.workshop_m2:.2f} m² main space + 2.52 m² washroom) and {v.roof_plan_m2:.2f} m² drained roof plan.</p>
              <div class="compare-actions">
                <a class="btn-sm-link is-primary" href="{esc(plan_pdf)}" download>Download PL-02 PDF</a>
                <a class="btn-sm-link" href="../drawings/{esc(tag)}/01-planning/index.html">Pack 01 Planning</a>
              </div>
            </div>
          </article>"""
        )

        elev_cards.append(
            f"""          <article class="compare-card">
            <div class="compare-card-head">
              <h3>{esc(v.short_dims)} — PL-03</h3>
              <span class="compare-badge">{int(v.max_h)} → {int(v.rear_eaves)} mm</span>
            </div>
            <button type="button" class="image-trigger svg-elev-trigger" data-sheet-open
              data-sheet-title="{esc(v.label)} — PL-03 Proposed Elevations (Scale 1:100 @ A3)"
              data-sheet-svg="{esc(elev_svg)}" data-sheet-pdf="{esc(elev_pdf)}">
              <img src="{esc(elev_svg)}" alt="{esc(v.label)} PL-03 scaled architectural elevations" loading="lazy">
            </button>
            <div class="compare-card-body">
              <p class="pack-summary">True-scale 1:100 elevations confirming 8000 × {int(v.ext_d)} mm depth, {int(v.cler_h)} mm clerestory band, {int(v.transom_h)} mm transom, and 4.0° fall to +{int(v.rear_eaves)} mm rear eaves.</p>
              <div class="compare-actions">
                <a class="btn-sm-link is-primary" href="{esc(elev_pdf)}" download>Download PL-03 PDF</a>
                <a class="btn-sm-link" href="../drawings/{esc(tag)}/01-planning/index.html">Pack 01 Planning</a>
              </div>
            </div>
          </article>"""
        )

        eye_cards.append(
            f"""          <article class="compare-card">
            <div class="compare-card-head">
              <h3>{esc(v.short_dims)} — Eye-Level</h3>
              <span class="compare-badge">{v.int_volume_m3:.1f} m³ Volume</span>
            </div>
            <button type="button" class="image-trigger" data-sheet-open
              data-sheet-title="{esc(v.label)} — Interior Eye-Level with 1.76 m UK Adult Male Scale Reference"
              data-sheet-svg="{esc(eye_src)}" data-sheet-pdf="">
              <img src="{esc(eye_src)}" alt="{esc(v.label)} interior person eye-level view with 1.76m scale figure" width="1600" height="900" loading="lazy">
            </button>
            <div class="compare-card-body">
              <p class="pack-summary">Matched 1.6 m eye-level camera with <code>1.76 m</code> UK adult male scale figure showing {int(v.clear_front)} → {int(v.clear_rear)} mm clear ceiling &amp; {int(v.roof_joist_d)} mm joists @ {int(v.roof_joist_cc)} c/c.</p>
            </div>
          </article>"""
        )

        cut_cards.append(
            f"""          <article class="compare-card">
            <div class="compare-card-head">
              <h3>{esc(v.short_dims)} — Furnished</h3>
              <span class="compare-badge">Bedroom {v.bedroom_m2:.2f} m²</span>
            </div>
            <button type="button" class="image-trigger" data-sheet-open
              data-sheet-title="{esc(v.label)} — Furnished Annex Cutaway ({v.gia_m2:.2f} m² GIA · {v.bedroom_m2:.2f} m² Double Bedroom)"
              data-sheet-svg="{esc(cut_src)}" data-sheet-pdf="">
              <img src="{esc(cut_src)}" alt="{esc(v.label)} furnished annex overhead cutaway" width="1600" height="900" loading="lazy">
            </button>
            <div class="compare-card-body">
              <p class="pack-summary">Future Granny Annex fit-out with M4(1) bathroom (838 mm pocket door), 2400 mm rear galley kitchen, expanded lounge, and <strong>{v.bedroom_m2:.2f} m²</strong> double bedroom{' (meets UK NDSS 11.5 m² 2-person double!)' if v.bedroom_m2 >= 11.5 else ''}.</p>
            </div>
          </article>"""
        )

    vs = [HEIGHT_VARIANTS[t] for t in HEIGHT_ORDER]
    comparison_rows = [
        ("External Footprint (W × D)", *[f"8000 × {int(v.ext_d)} mm ({v.gea_m2:.1f} m²)" for v in vs]),
        ("Net Internal Floor Area (GIA)", *[f"{v.gia_m2:.2f} m² ({'<30m²' if v.gia_m2 < 30 else '>30m²'})" for v in vs]),
        ("Class 6 Building Control Threshold", *["Exempt shell (<30 m²)*" if v.gia_m2 < 30 else "Mandatory Full BC (>30 m²)" for v in vs]),
        ("Boundary Setbacks (Walls / Gutter)", *["1000 mm / 890 mm" for _ in vs]),
        ("Max Front / Rear Roofline (4.0°)", *[f"{int(v.max_h)} / {int(v.rear_eaves)} mm" for v in vs]),
        ("Clear Ceiling (Front → Rear)", *[f"{int(v.clear_front)} → {int(v.clear_rear)} mm" for v in vs]),
        ("Internal Heated Volume (SAP)", *[f"{v.int_volume_m3:.1f} m³" for v in vs]),
        ("Future Double Bedroom Area", *[f"{v.bedroom_m2:.2f} m²" + (" (NDSS 2p ✓)" if v.bedroom_m2 >= 11.5 else "") for v in vs]),
        ("Open Workshop / Gym Area (excl. WC)", *[f"{v.workshop_m2:.2f} m²" for v in vs]),
        ("Ground Screw Foundation Grid", *[f"{v.screw_count} screws (5×{len(v.screw_ys)})" for v in vs]),
        ("LGSF Roof Joists (4.0° Monopitch)", *[f"{len(v.roof_joist_xs)}× {int(v.roof_joist_d)} mm @ {int(v.roof_joist_cc)} c/c" for v in vs]),
        ("Drained Roof Plan Area (Part H3)", *[f"{v.roof_plan_m2:.2f} m² (BRE 365)" for v in vs]),
        ("3× Front Clerestories (2000 wide)", *[f"{int(v.cler_h)} mm high" for v in vs]),
        ("Total Glazing Structural Opening", *[f"{v.total_so_glazing_m2:.2f} m²" for v in vs]),
        ("Bathroom Pocket Door (M4(1)/M4(2))", *["838 × 1981 mm" for _ in vs]),
        ("Front Western Red Cedar (Net)", *[f"{clad[t]['Front Wall']['Net_Area_m2']} m²" for t in HEIGHT_ORDER]),
        ("Euroclass A1 Steel (3 Boundary Walls)", *[f"{v.rear_wall_m2 + 2 * v.side_wall_m2:.2f} m²" for v in vs]),
        ("18 mm Internal OSB3 (Order +10%)", *[boq_order(t, "18mm OSB3") for t in HEIGHT_ORDER]),
        ("50 mm Continuous PIR (Order +10%)", *[boq_order(t, "50mm Rigid PIR") for t in HEIGHT_ORDER]),
        ("100 mm Rockwool (Order +10%)", *[boq_order(t, "100mm Rockwool") for t in HEIGHT_ORDER]),
        ("UK Planning Permission Route",
         "Full Householder (>2.5m near boundary) — lowest profile",
         "Full Householder — balanced mid-loft profile",
         "Full Householder — tallest profile; check overshadowing",
         "Full Householder — 36 m² footprint; sweet-spot <30 m² GIA",
         "Full Householder — 40 m² footprint; check garden scale & 50% curtilage"),
    ]
    rows_html = "\n".join(
        "              <tr><td><strong>" + esc(r[0]) + "</strong></td>" + "".join(f"<td>{esc(c)}</td>" for c in r[1:]) + "</tr>"
        for r in comparison_rows
    )

    header = render_header(
        root_rel="../",
        active_nav="compare",
        active_height="compare",
        height_link_fn=lambda tag: f"../index.html?height={tag}",
        compare_href="./index.html",
        brand_sub="5-Option Size & Height Comparison · 8×4×3m to 8×5×3.5m",
    )

    page = f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Compare All 5 Size &amp; Height Combinations — UK Garden Outbuilding</title>
  <meta name="description" content="Side-by-side visual, floor plan, elevation, structural, Building Control (<30m² vs >30m²), and Planning comparison across all 5 UK garden outbuilding options.">
  <link rel="stylesheet" href="../styles.css">
  <link rel="stylesheet" href="../drawings/drawings.css">
</head>
<body>
{header}

  <main>
    <section class="drawings-hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="../index.html">3D BIM Showcase</a>
          <span aria-hidden="true">/</span>
          <span>Compare All 5 Options</span>
        </nav>
        <p class="eyebrow">5-Combination Architectural Feasibility Study · 8 m Width · 4.0° Roof Pitch · 1.76 m UK Scale Reference</p>
        <h1>Side-by-Side Comparison: All 5 Size &amp; Height Combinations</h1>
        <p class="lead">
          Compare the three <code>8×4 m</code> height variants (<code>3.0 m</code>, <code>3.5 m</code>, <code>4.0 m</code> — all <code>25.93 m²</code> GIA) alongside the two expanded <code>3.5 m</code> depth options:
          <strong><code>8×4.5×3.5 m</code></strong> (<code>29.66 m²</code> — maximum footprint strictly under the <code>30 m²</code> Class 6 Building Control threshold) and
          <strong><code>8×5×3.5 m</code></strong> (<code>33.39 m²</code> — mandatory Full Building Control, delivering an <code>11.64 m²</code> UK NDSS 2-person double bedroom).
        </p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="#visual-comparison">Exterior &amp; Plans Comparison</a>
          <a class="btn btn-secondary" href="#engineering-matrix">5-Column Engineering Matrix</a>
          <a class="btn btn-secondary" href="../drawings/index.html">All 100 Drawing Sheets</a>
        </div>
      </div>
    </section>

    <section id="visual-comparison" class="section">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="eyebrow">01 · Matched Exterior Isometric (Row 1: 8×4 m Heights · Row 2: 4.5 m &amp; 5.0 m Depths)</p>
            <h2>Exterior Massing, Footprints &amp; Structural Specs</h2>
          </div>
        </div>
        <div class="compare-grid">
{chr(10).join(iso_cards)}
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="eyebrow">02 · True-Scale 1:50 Floor &amp; 1:100 Roof Plans (PL-02)</p>
            <h2>Floorplate Growth: 25.93 m² → 29.66 m² → 33.39 m²</h2>
          </div>
        </div>
        <div class="compare-grid">
{chr(10).join(plan_cards)}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="eyebrow">03 · True-Scale 1:100 Planning Elevation Sheets (PL-03)</p>
            <h2>Scaled Architectural Elevations &amp; Raked Side Profiles</h2>
          </div>
        </div>
        <div class="compare-grid">
{chr(10).join(elev_cards)}
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="eyebrow">04 · Matched 1.6 m Eye-Level Camera with 1755 mm (5'9&quot;) Average UK Adult Male</p>
            <h2>Interior Volume, Ceiling Headroom &amp; Sense of Scale</h2>
          </div>
        </div>
        <div class="compare-grid">
{chr(10).join(eye_cards)}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="eyebrow">05 · Matched Overhead Dollhouse Cutaway (Furnished Granny Annex)</p>
            <h2>Living Zone &amp; Future Double Bedroom Proportions</h2>
          </div>
        </div>
        <div class="compare-grid">
{chr(10).join(cut_cards)}
        </div>
      </div>
    </section>

    <section id="engineering-matrix" class="section section-alt">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="eyebrow">06 · Live BIM &amp; Schedule Data Across All 5 Combinations</p>
            <h2>Master Engineering, Material Take-Off, Building Control &amp; Planning Matrix</h2>
          </div>
        </div>
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th>Parameter / Trade Metric</th>
                <th>8×4×3.0 m</th>
                <th>8×4×3.5 m</th>
                <th>8×4×4.0 m</th>
                <th>8×4.5×3.5 m</th>
                <th>8×5×3.5 m</th>
              </tr>
            </thead>
            <tbody>
{rows_html}
            </tbody>
          </table>
        </div>
        <p style="margin-top:0.75rem;font-size:0.85rem;color:var(--ink-muted);">
          * Even where a shell is under 30 m² GIA (Class 6 Building Control exempt as a standalone workshop), voluntary Full Building Control approval is strongly recommended if you want hassle-free future Granny Annex conversion without opening up walls/foundations later.
        </p>
      </div>
    </section>
  </main>

{render_dialog()}
{render_footer("../", "UK Garden Outbuilding 5-Option Comparison (8×4×3m · 3.5m · 4m · 8×4.5×3.5m · 8×5×3.5m) · Derived Directly from BIM Models & Rev P02 Schedules")}
  <script type="module" src="../drawings/drawings.js"></script>
</body>
</html>
"""
    SITE_COMPARE.mkdir(parents=True, exist_ok=True)
    (SITE_COMPARE / "index.html").write_text(page, encoding="utf-8")


# ==============================================================================
# 2. MASTER 5-OPTION DRAWINGS SIGNPOST (site/drawings/index.html)
# ==============================================================================
def build_master_drawings_signpost() -> None:
    height_cards = []
    for tag in HEIGHT_ORDER:
        v = HEIGHT_VARIANTS[tag]
        preview_svg = (
            f"./{tag}/01-planning/PL-02_Proposed_Floor_and_Roof_Plan.svg"
            if v.ext_d > 4000
            else f"./{tag}/01-planning/PL-03_Proposed_Elevations.svg"
        )
        short_lbl, _ = PILL_META[tag]
        badge_cls = "compare-badge is-bc-warn" if v.gia_m2 >= 30 else ("compare-badge is-sweet" if tag == "8x4.5x3.5m" else "compare-badge")
        height_cards.append(
            f"""          <article class="compare-card">
            <div class="compare-card-head">
              <h3>{esc(v.label)}</h3>
              <span class="{badge_cls}">{v.gia_m2:.2f} m² GIA</span>
            </div>
            <a class="pack-thumb-link" href="./{esc(tag)}/index.html" aria-label="Open {esc(v.label)} Drawing Packs">
              <span class="pack-num-badge">{esc(short_lbl)} · 20 A3</span>
              <img src="{esc(preview_svg)}" alt="Drawing preview for {esc(v.label)}">
            </a>
            <div class="compare-card-body">
              <dl class="compare-specs-mini">
                <div><dt>Roofline (F / R)</dt><dd>{int(v.max_h)} / {int(v.rear_eaves)} mm</dd></div>
                <div><dt>Clear Ceiling</dt><dd>{int(v.clear_front)} → {int(v.clear_rear)} mm</dd></div>
                <div><dt>Ground Screws</dt><dd>{v.screw_count} (5×{len(v.screw_ys)} grid)</dd></div>
                <div><dt>Roof Joists</dt><dd>{int(v.roof_joist_d)} mm @ {int(v.roof_joist_cc)} c/c</dd></div>
              </dl>
              <div class="compare-actions">
                <a class="btn-sm-link is-primary" href="./{esc(tag)}/index.html">Open {esc(short_lbl)} Packs →</a>
                <a class="btn-sm-link" href="../index.html?height={esc(tag)}">3D View</a>
              </div>
            </div>
          </article>"""
        )

    # 10 x 5 Stakeholder Quick-Jump Matrix
    base_packs = get_packs_for_variant(HEIGHT_VARIANTS["3.0m"])
    matrix_rows = []
    for p in base_packs:
        sheets_str = ", ".join(s[0] for s in p["sheets"])
        if p["csv"]:
            sheets_str += " + CSV"
        links = "".join(
            f'<td><a class="btn-sm btn-svg" href="./{esc(tag)}/{esc(p["slug"])}/index.html">Open →</a></td>'
            for tag in HEIGHT_ORDER
        )
        matrix_rows.append(
            f"""              <tr>
                <td><span class="sheet-code">PACK {esc(p['num'])}</span></td>
                <td><strong>{esc(p['audience'])}</strong><br><span class="scale-tag">{esc(sheets_str)}</span></td>
                <td><span class="status-pill">{esc(p['status'])}</span></td>
                {links}
              </tr>"""
        )

    header = render_header(
        root_rel="../",
        active_nav="drawings",
        active_height=None,
        height_link_fn=lambda tag: f"./{tag}/index.html",
        compare_href="../compare/index.html",
        brand_sub="5-Option Architectural Drawing Packs · 100 A3 Sheets + 25 CSVs",
    )

    page = f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Architectural Drawing Packs Hub (All 5 Options) — UK Garden Outbuilding</title>
  <meta name="description" content="Master signpost to all 50 stakeholder architectural drawing packs (100 ISO A3 vector PDFs, 100 SVGs, and 25 CSV schedules) across all 5 size and height combinations.">
  <link rel="stylesheet" href="../styles.css">
  <link rel="stylesheet" href="./drawings.css">
</head>
<body>
{header}

  <main>
    <section class="drawings-hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="../index.html">3D BIM Showcase</a>
          <span aria-hidden="true">/</span>
          <span>Architectural Drawing Packs Hub</span>
        </nav>
        <p class="eyebrow">UK CIAT Technical Documentation · Rev P02 · 5 Combinations × 10 Stakeholder Packs</p>
        <h1>5-Option Architectural Drawing Packs Hub</h1>
        <p class="lead">
          Choose any of the <strong>5 size &amp; height combinations</strong> below to browse its complete 10-stakeholder architectural package, or use the quick-jump matrix to open any stakeholder pack directly. Inside every pack page, the top Design Option Bar switches directly to the <em>same</em> pack across all 5 combinations.
        </p>

        <div class="strategy-banner">
          <div>
            <h3>1. Strict Unfurnished Incidental Use (All 5 Options)</h3>
            <p>All Planning, Building Control &amp; Neighbour sheets depict an open <strong>Hobby Workshop &amp; Home Gym</strong> + full-height <strong>Washroom/WC</strong> (<code>25.93 m²</code>, <code>29.66 m²</code>, or <code>33.39 m²</code> GIA) — zero bedroom or kitchen cues.</p>
          </div>
          <div>
            <h3>2. Standardised 838 mm Pocket Door &amp; Habitable Fabric</h3>
            <p>Every combination includes the upgraded <code>838 mm</code> M4(1)/M4(2) washroom pocket door, full-height partitions, solid front pier, Part B egress windows, Euroclass A1 boundary steel, <code>50 mm</code> continuous PIR, and BRE 365 soakaway.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="metrics-band" aria-label="Master drawing suite metrics">
      <div class="container metrics-grid">
        <div class="metric-card">
          <span class="metric-value">5 Options</span>
          <span class="metric-label">8×4 (3/3.5/4m) · 8×4.5 · 8×5 (3.5m)</span>
        </div>
        <div class="metric-card">
          <span class="metric-value">100 Sheets</span>
          <span class="metric-label">True-Scale ISO A3 Vector PDFs + SVGs</span>
        </div>
        <div class="metric-card">
          <span class="metric-value">25 CSVs</span>
          <span class="metric-label">LGSF, Glazing, Cladding, SAP &amp; BOQ</span>
        </div>
        <div class="metric-card">
          <span class="metric-value">Rev P02</span>
          <span class="metric-label"><code>838 mm</code> Door · Full-Height Partitions</span>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="eyebrow">Step 1 · Select a Design Option Portal</p>
            <h2>Browse Drawing Suites by Size &amp; Height</h2>
          </div>
          <a class="btn btn-secondary" href="../compare/index.html">Compare All 5 Side-by-Side →</a>
        </div>
        <div class="compare-grid">
{chr(10).join(height_cards)}
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="eyebrow">Step 2 · Direct 10 × 5 Stakeholder Matrix</p>
            <h2>Jump Directly to Any Stakeholder Pack Across All 5 Options</h2>
          </div>
        </div>
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th>Pack</th>
                <th>Stakeholder &amp; Included Sheets</th>
                <th>Purpose</th>
                <th>8×4×3m</th>
                <th>8×4×3.5m</th>
                <th>8×4×4m</th>
                <th>8×4.5×3.5m</th>
                <th>8×5×3.5m</th>
              </tr>
            </thead>
            <tbody>
{chr(10).join(matrix_rows)}
            </tbody>
          </table>
        </div>
      </div>
    </section>
  </main>

{render_footer("../", "UK Garden Outbuilding 5-Option Drawing Packs Hub · 100 ISO A3 Sheets + 25 CSVs · Rev P02")}
</body>
</html>
"""
    SITE_DRAWINGS.mkdir(parents=True, exist_ok=True)
    (SITE_DRAWINGS / "index.html").write_text(page, encoding="utf-8")


# ==============================================================================
# 3. PER-HEIGHT SIGNPOST (site/drawings/<tag>/index.html)
# ==============================================================================
def build_height_signpost(tag: str) -> None:
    v = HEIGHT_VARIANTS[tag]
    packs = get_packs_for_variant(v)

    cards_html = []
    for p in packs:
        lead_file = p["sheets"][0][3]
        lead_svg = f"./{p['slug']}/{lead_file}.svg"
        chips = [f'<span class="sheet-chip">{esc(s[0])}</span>' for s in p["sheets"]]
        if p["csv"]:
            chips.append('<span class="sheet-chip is-csv">CSV Schedule</span>')
        sheet_word = "1 A3 Sheet" if len(p["sheets"]) == 1 else f"{len(p['sheets'])} A3 Sheets"
        if p["csv"]:
            sheet_word += " + CSV"
        cards_html.append(
            f"""        <article class="pack-card" data-pack-category="{esc(p['category'])}">
          <a class="pack-thumb-link" href="./{esc(p['slug'])}/index.html" aria-label="Open Pack {esc(p['num'])}: {esc(p['audience'])}">
            <span class="pack-num-badge">PACK {esc(p['num'])} · {esc(tag)}</span>
            <img src="{esc(lead_svg)}" alt="Preview of {esc(p['sheets'][0][0])} — {esc(p['sheets'][0][1])}" loading="lazy">
          </a>
          <div class="pack-card-body">
            <div class="pack-meta-row">
              <span class="status-pill">{esc(p['status'])}</span>
              <span class="scale-tag">{esc(p['scales'])}</span>
            </div>
            <h2><a href="./{esc(p['slug'])}/index.html">{esc(p['audience'])}</a></h2>
            <p class="pack-summary">{esc(p['summary'])}</p>
            <div class="sheet-chips">{''.join(chips)}</div>
            <div class="pack-card-foot">
              <span class="scale-tag">{esc(sheet_word)}</span>
              <a class="pack-open-btn" href="./{esc(p['slug'])}/index.html">Open Pack Details →</a>
            </div>
          </div>
        </article>"""
        )

    header = render_header(
        root_rel="../../",
        active_nav="drawings",
        active_height=tag,
        height_link_fn=lambda other: f"../{other}/index.html",
        compare_href="../../compare/index.html",
        brand_sub=f"{v.label} · 8000 × {int(v.ext_d)} × {int(v.max_h)} mm · 10 Stakeholder Packs",
    )

    page = f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(v.label)} Drawing Packs (10 Stakeholders) — UK Garden Outbuilding</title>
  <meta name="description" content="Signpost to all 10 stakeholder ISO A3 architectural drawing packs, vector PDFs, SVGs, and CSV schedules for the {esc(v.label)} (8000 × {int(v.ext_d)} × {int(v.max_h)} mm) UK Garden Outbuilding.">
  <link rel="stylesheet" href="../../styles.css">
  <link rel="stylesheet" href="../drawings.css">
</head>
<body>
{header}

  <main>
    <section class="drawings-hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="../../index.html?height={esc(tag)}">3D BIM Showcase ({esc(v.short_dims)})</a>
          <span aria-hidden="true">/</span>
          <a href="../index.html">Drawing Packs Hub</a>
          <span aria-hidden="true">/</span>
          <span>{esc(v.label)}</span>
        </nav>
        <p class="eyebrow">UK CIAT Technical Documentation · {esc(v.label)} · ISO A3 Vector PDFs + SVGs + CSVs</p>
        <h1>{esc(v.label)} — All 10 Stakeholder Drawing Packs</h1>
        <p class="lead">
          External footprint <code>8000 × {int(v.ext_d)} mm</code> (<strong><code>{v.gia_m2:.2f} m²</code> GIA</strong>), front roofline <code>+{v.max_h / 1000:.2f} m</code> tapering at <code>4.0°</code> to <code>+{v.rear_eaves / 1000:.2f} m</code> rear eaves, clear ceiling <code>{int(v.clear_front)} → {int(v.clear_rear)} mm</code>, <code>{v.screw_count}</code> ground screws, <code>{int(v.roof_joist_d)} mm</code> roof joists @ <code>{int(v.roof_joist_cc)} c/c</code>, and standardised <code>838 mm</code> pocket door.
        </p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="../../index.html?height={esc(tag)}#viewer-3d">View {esc(v.short_dims)} in Live 3D</a>
          <a class="btn btn-secondary" href="../../compare/index.html">Compare All 5 Options</a>
          <a class="btn btn-secondary" href="../index.html">All 5 Options Hub</a>
        </div>
      </div>
    </section>

    <section class="metrics-band" aria-label="{esc(v.label)} drawing package metrics">
      <div class="container metrics-grid">
        <div class="metric-card">
          <span class="metric-value">{v.gia_m2:.2f} m² ({'&lt;30m²' if v.gia_m2 < 30 else '&gt;30m² BC'})</span>
          <span class="metric-label">Net GIA · 8000 × {int(v.ext_d)} mm</span>
        </div>
        <div class="metric-card">
          <span class="metric-value">{int(v.clear_front)} → {int(v.clear_rear)} mm</span>
          <span class="metric-label">Clear Ceiling ({int(v.max_h)} / {int(v.rear_eaves)} mm Roof)</span>
        </div>
        <div class="metric-card">
          <span class="metric-value">20 Sheets + 5 CSVs</span>
          <span class="metric-label">True-Scale ISO A3 Vector PDFs</span>
        </div>
        <div class="metric-card">
          <span class="metric-value">{v.screw_count} Screws · {int(v.roof_joist_d)}@{int(v.roof_joist_cc)}</span>
          <span class="metric-label">5×{len(v.screw_ys)} Grid · Roof Joists</span>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="eyebrow">Choose a Stakeholder Pack ({esc(v.label)})</p>
            <h2>Browse All 10 Architectural &amp; Technical Packs</h2>
          </div>
        </div>

        <div class="filter-bar" role="group" aria-label="Filter packs by stakeholder group">
          <button type="button" class="filter-pill is-active" data-pack-filter="all" aria-pressed="true">All 10 Packs</button>
          <button type="button" class="filter-pill" data-pack-filter="council" aria-pressed="false">Local Council (01–02)</button>
          <button type="button" class="filter-pill" data-pack-filter="structure" aria-pressed="false">Structure &amp; Envelope (03–06)</button>
          <button type="button" class="filter-pill" data-pack-filter="trades" aria-pressed="false">Trades &amp; Energy (07–08)</button>
          <button type="button" class="filter-pill" data-pack-filter="cost" aria-pressed="false">Cost &amp; Property (09–10)</button>
        </div>

        <div class="packs-grid">
{chr(10).join(cards_html)}
        </div>
      </div>
    </section>
  </main>

{render_footer("../../", f"UK Garden Outbuilding — {v.label} (8000 × {int(v.ext_d)} × {int(v.max_h)} mm) · Unfurnished Incidental Shell Engineered to Habitable Standard · Rev P02")}
  <script type="module" src="../drawings.js"></script>
</body>
</html>
"""
    out_dir = SITE_DRAWINGS / tag
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "index.html").write_text(page, encoding="utf-8")


# ==============================================================================
# 4. PER-HEIGHT PACK DETAIL PAGE (site/drawings/<tag>/<slug>/index.html)
# ==============================================================================
def build_pack_page(tag: str, idx: int) -> None:
    v = HEIGHT_VARIANTS[tag]
    packs = get_packs_for_variant(v)
    p = packs[idx]
    prev_p = packs[idx - 1] if idx > 0 else None
    next_p = packs[idx + 1] if idx < len(packs) - 1 else None

    highlights_li = "".join(f"<li>{esc(h)}</li>" for h in p["highlights"])
    tbc_li = "".join(f"<li>{esc(t)}</li>" for t in p["tbc_notes"])

    sheet_cards = []
    for s_idx, (code, stitle, sscale, stem, sdesc) in enumerate(p["sheets"]):
        pdf_rel = f"./{stem}.pdf"
        svg_rel = f"./{stem}.svg"
        prio = ' fetchpriority="high"' if s_idx == 0 else ' loading="lazy"'
        sheet_cards.append(
            f"""          <article class="sheet-card" id="sheet-{esc(code.lower())}">
            <div class="sheet-card-head">
              <h3>
                <span class="sheet-code">{esc(code)}</span>
                <span>{esc(stitle)}</span>
                <span class="scale-tag">Scale {esc(sscale)} @ A3</span>
              </h3>
              <div class="sheet-actions">
                <button
                  type="button"
                  class="btn-sm btn-svg"
                  data-sheet-open
                  data-sheet-title="{esc(v.label)} · {esc(code)} — {esc(stitle)} (Scale {esc(sscale)} @ A3)"
                  data-sheet-svg="{esc(svg_rel)}"
                  data-sheet-pdf="{esc(pdf_rel)}"
                >Full-Screen View</button>
                <a class="btn-sm btn-svg" href="{esc(svg_rel)}" target="_blank" rel="noopener">Open SVG</a>
                <a class="btn-sm btn-pdf" href="{esc(pdf_rel)}" download>Download A3 PDF</a>
              </div>
            </div>
            <button
              type="button"
              class="sheet-preview-btn"
              data-sheet-open
              data-sheet-title="{esc(v.label)} · {esc(code)} — {esc(stitle)} (Scale {esc(sscale)} @ A3)"
              data-sheet-svg="{esc(svg_rel)}"
              data-sheet-pdf="{esc(pdf_rel)}"
              aria-label="Inspect {esc(code)} full screen"
            >
              <img src="{esc(svg_rel)}" alt="{esc(code)} — {esc(stitle)}"{prio}>
            </button>
            <div class="sheet-card-desc">
              <p>{esc(sdesc)}</p>
            </div>
          </article>"""
        )

    csv_section = render_csv_section(tag, p["slug"], p["csv"])
    jump_csv = '<a class="btn btn-secondary" href="#schedule-csv">Jump to CSV Schedule</a>' if p["csv"] else ""

    prev_html = (
        f'<a class="pager-link" href="../{esc(prev_p["slug"])}/index.html">← Pack {esc(prev_p["num"])}: {esc(prev_p["short_title"])}</a>'
        if prev_p
        else f'<a class="pager-link" href="../index.html">← All 10 Packs ({esc(tag)})</a>'
    )
    next_html = (
        f'<a class="pager-link" href="../{esc(next_p["slug"])}/index.html">Pack {esc(next_p["num"])}: {esc(next_p["short_title"])} →</a>'
        if next_p
        else f'<a class="pager-link" href="../index.html">Return to {esc(tag)} Packs →</a>'
    )

    # Persistent Height Bar jumps directly to the EXACT SAME PACK at the other 2 heights!
    header = render_header(
        root_rel="../../../",
        active_nav="drawings",
        active_height=tag,
        height_link_fn=lambda other: f"../../{other}/{p['slug']}/index.html",
        compare_href="../../../compare/index.html",
        brand_sub=f"{v.label} · Pack {p['num']}: {p['short_title']}",
    )

    page = f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Pack {esc(p['num'])} ({esc(tag)}): {esc(p['audience'])} — UK Garden Outbuilding</title>
  <meta name="description" content="{esc(p['summary'])}">
  <link rel="stylesheet" href="../../../styles.css">
  <link rel="stylesheet" href="../../drawings.css">
</head>
<body>
{header}

  <main>
    <section class="drawings-hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="../../../index.html?height={esc(tag)}">3D BIM Showcase ({esc(tag)})</a>
          <span aria-hidden="true">/</span>
          <a href="../../index.html">Drawing Packs Hub</a>
          <span aria-hidden="true">/</span>
          <a href="../index.html">{esc(v.label)}</a>
          <span aria-hidden="true">/</span>
          <span>Pack {esc(p['num'])} — {esc(p['short_title'])}</span>
        </nav>
        <div class="pack-meta-row" style="justify-content:flex-start;margin-bottom:0.5rem;">
          <span class="sheet-code">PACK {esc(p['num'])} · {esc(tag)}</span>
          <span class="status-pill">{esc(p['status'])}</span>
          <span class="scale-tag">Scales: {esc(p['scales'])} @ ISO A3</span>
        </div>
        <h1>{esc(p['audience'])} <span style="color:var(--cedar-dark);font-weight:600;">({esc(v.label)})</span></h1>
        <p class="lead">{esc(p['summary'])}</p>
        <div class="hero-actions" style="margin-top:1rem;">
          <a class="btn btn-primary" href="#sheets">Inspect A3 Sheets ({len(p['sheets'])})</a>
          {jump_csv}
          <a class="btn btn-secondary" href="../index.html">All 10 Packs ({esc(tag)})</a>
        </div>

        <div class="pack-overview-grid">
          <div class="info-panel">
            <h2>Key Technical &amp; Regulatory Scope ({esc(v.label)})</h2>
            <ul>{highlights_li}</ul>
          </div>
          <div class="info-panel is-warning">
            <h2>Pre-Issue &amp; Site Verification Notes (TBC)</h2>
            <ul>{tbc_li}</ul>
          </div>
        </div>
      </div>
    </section>

    <section id="sheets" class="section">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="eyebrow">True-Scale ISO A3 Landscape Drawings (Click Any Sheet to Zoom Full-Screen · Switch Height Above to Compare)</p>
            <h2>Sheets Included in Pack {esc(p['num'])} ({esc(v.label)})</h2>
          </div>
        </div>

        <div class="sheets-stack">
{chr(10).join(sheet_cards)}
        </div>
      </div>
    </section>

{csv_section}

    <div class="container">
      <nav class="pack-pager" aria-label="Pack navigation">
        {prev_html}
        <a class="pager-link" href="../index.html">All 10 Packs ({esc(tag)})</a>
        {next_html}
      </nav>
    </div>
  </main>

{render_dialog()}
{render_footer("../../../", f"UK Garden Outbuilding — {v.label} · Pack {p['num']}: {p['short_title']} · Rev P02")}
  <script type="module" src="../../drawings.js"></script>
</body>
</html>
"""
    out_folder = SITE_DRAWINGS / tag / p["slug"]
    out_folder.mkdir(parents=True, exist_ok=True)
    (out_folder / "index.html").write_text(page, encoding="utf-8")


# ==============================================================================
# 5. BACKWARDS-COMPATIBLE REDIRECTS FOR v1.0.0 PACK URLs
# ==============================================================================
def build_legacy_redirects() -> None:
    base_packs = get_packs_for_variant(HEIGHT_VARIANTS["3.0m"])
    for p in base_packs:
        slug = p["slug"]
        target = f"../3.0m/{slug}/index.html"
        redirect_html = f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta http-equiv="refresh" content="0; url={esc(target)}">
  <link rel="canonical" href="{esc(target)}">
  <title>Redirecting to 3.0 m Pack {esc(p['num'])}…</title>
</head>
<body>
  <p>Redirecting to <a href="{esc(target)}">3.0 m Standard — Pack {esc(p['num'])}: {esc(p['audience'])}</a>…</p>
</body>
</html>
"""
        out_folder = SITE_DRAWINGS / slug
        out_folder.mkdir(parents=True, exist_ok=True)
        (out_folder / "index.html").write_text(redirect_html, encoding="utf-8")


def main() -> None:
    build_compare_page()
    build_master_drawings_signpost()
    total_pack_pages = 0
    for tag in HEIGHT_ORDER:
        build_height_signpost(tag)
        for i in range(10):
            build_pack_page(tag, i)
            total_pack_pages += 1
    build_legacy_redirects()
    print(
        f"Built Compare Page + Master Hub + {len(HEIGHT_ORDER)} Height Signposts + "
        f"{total_pack_pages} Pack Detail Pages + 10 v1.0.0 redirects cleanly."
    )


if __name__ == "__main__":
    main()
