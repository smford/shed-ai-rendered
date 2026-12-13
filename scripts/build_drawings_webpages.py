"""
Build the Signpost Webpage (`site/drawings/index.html`) and all 10 Dedicated Pack Webpages
(`site/drawings/<slug>/index.html`) directly from the verified drawing sets and CSV schedules.
"""

from __future__ import annotations

import csv
import html
from pathlib import Path

REPO_ROOT = Path("/Users/asc/git/shed-ai-rendered")
DRAWINGS_SRC = REPO_ROOT / "drawings"
SITE_DRAWINGS = REPO_ROOT / "site" / "drawings"


def esc(s: object) -> str:
    return html.escape(str(s), quote=True)


PACKS = [
    {
        "num": "01",
        "slug": "01-planning",
        "category": "council",
        "category_label": "Local Council",
        "audience": "Local Council — Planning Permission",
        "short_title": "Planning Permission Pack",
        "status": "For Planning",
        "scales": "1:200 · 1:1250 · 1:100 · 1:50",
        "summary": "Clean Householder Planning submission pack focused strictly on external massing, Western Red Cedar & Anthracite finishes, 3.0 m monopitch height, 1000 mm / 890 mm boundary setbacks, and unambiguous incidental Workshop & Home Gym use.",
        "highlights": [
            "Drafted strictly as an Unfurnished Hobby Workshop & Home Gym (23.16 m²) + Washroom/WC (2.52 m²) = 25.93 m² GIA — zero residential or kitchen cues.",
            "Confirms 1000 mm setbacks on Left, Right & Rear boundaries and 890 mm clear setback from the rear box gutter (zero boundary encroachment).",
            "Demonstrates zero side or rear overlooking windows, low-profile 2.72 m rear eaves, Euroclass A1 boundary steel, and on-site BRE 365 soakaway intent.",
            "Includes a dedicated 1:1250 Ordnance Survey Location Plan placeholder box ready for Planning Portal validation.",
        ],
        "tbc_notes": [
            "Insert a licensed 1:1250 Ordnance Survey Location Plan extract before submitting on the UK Planning Portal.",
            "Confirm Site Address, Postcode, True North compass orientation, distance to main dwelling, and existing ground slope.",
        ],
        "sheets": [
            ("PL-01", "Proposed Site / Block Plan & OS Location Placeholder", "1:200 & 1:1250", "PL-01_Site_Block_Plan", "Site block plan showing 8000 × 4000 mm footprint, 1000 mm / 890 mm boundary setbacks, indicative BRE 365 soakaway ≥ 5.0 m clear, and 1:1250 OS Location Plan placeholder."),
            ("PL-02", "Proposed Unfurnished Floor Plan & Roof Plan", "1:50 & 1:100", "PL-02_Proposed_Floor_and_Roof_Plan", "Clean open Workshop & Gym + Washroom/WC layout (25.93 m² GIA) with 838 mm pocket door, paired with 1:100 Kingspan KS1000RW 4.0° monopitch roof plan (32.36 m² drained plan area)."),
            ("PL-03", "Proposed Elevations (Front, Rear, Left & Right)", "1:100", "PL-03_Proposed_Elevations", "All four elevations showing +3.000 m max front height, +2.720 m rear eaves, Western Red Cedar front facade, Anthracite Grey steel boundary walls, and external material swatches."),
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
        "scales": "1:50 · 1:10",
        "summary": "Voluntary habitable-grade Building Control technical package proving Parts A, B, C, F, G, H, K, L, M, P & Q compliance across the unfurnished shell so future habitable Change of Use requires zero structural rework.",
        "highlights": [
            "Detailed 1:50 GA Floor Plan tagging Wall Types W1 (256 mm Cedar), W2 (269 mm Euroclass A1 Steel), and P1 (142 mm Washroom), Part M4(1) clearances, Part B egress windows, LD2 fire alarms, and Part F ventilation.",
            "Full Cross Section A-A & Longitudinal Section B-B detailing every Z-datum from ±0.000 GL through FFL +0.231 m up to +3.000 m Kingspan roof crests.",
            "Three 1:10 construction details covering Ground Screw / Floor / Front Wall base, 269 mm Euroclass A1 Boundary Wall horizontal section, Front Clerestory Header & 220 mm Fascia, and Rear 45 mm Overhang / 110 mm Gutter.",
            "Complete Parts A–Q compliance matrix, Part L elemental U-value table (0.11–0.20 W/m²K), Part G3 hot-water schematic, and Part H3 soakaway specification.",
        ],
        "tbc_notes": [
            "Attach stamped Part A Eurocode 3 calculations from the appointed LGSF manufacturer's Chartered Structural Engineer and ground screw torque certificates.",
            "Retain dated BREL photographic evidence of the continuous 50 mm PIR, 100 mm Rockwool, and warm-side VCL during construction for future Part L/SAP sign-off.",
        ],
        "sheets": [
            ("BC-01", "Detailed General Arrangement Floor Plan", "1:50", "BC-01_Detailed_GA_Floor_Plan", "Annotated technical GA plan with wall/partition type tags, 838 mm pocket door + 10 mm Part F undercut, Part M4(1) washroom zone, Part B egress windows, LD2 alarms, 15 L/s fan, Ø125 mm spare duct sleeve, and solid front pier."),
            ("BC-02", "Cross Section A-A & Longitudinal Section B-B", "1:50", "BC-02_Sections_AA_and_BB", "Front-to-rear and left-to-right sections detailing the complete 0–3000 mm elevation stack, 4.0° slope, unlined exposed roof joists, 890 mm rear gutter clearance, and master Z-datum table."),
            ("BC-03", "Typical Construction Details (Scale 1:10)", "1:10", "BC-03_Typical_Construction_Details", "Enlarged 1:10 details of (01) Ground Screw / Floor / Front Cedar Wall base, (02) 269 mm Euroclass A1 Boundary Steel Wall horizontal section, (03A) Front Clerestory Header & 220 mm Fascia, and (03B) Rear 45 mm Overhang & 110 mm Box Gutter."),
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
        "summary": "Pure structural steel geometry for cold-formed 106 mm Light Gauge Steel Frame (LGSF) pricing, roll-forming detailing, and Eurocode 3 Part A structural engineering sign-off.",
        "highlights": [
            "7710 × 3723 mm structural steel floor chassis (X=145..7855, Y=132..3855) with 19 joists @ 400 mm c/c and mid-span bridging aligned over the 5×3 ground screw grid.",
            "15 sloped roof joists @ 600 mm c/c inline over rear wall studs, carried at the front by a continuous full-width boxed 106 mm ring-header over all three 2000 mm clerestories.",
            "Unfolded elevations of all 4 external wall panels showing all 10 double boxed 106×100 mm king posts, 3 boxed transom headers, solid future-partition pier (X=5000..5350), and rear heavy backing zone (X=2511..5030).",
            "1:25 washroom partition framing detailing the upgraded 838 mm pocket cassette bay (373 + 889 + 838 mm) and 505 mm stud bay for the 80 mm concealed cistern.",
        ],
        "tbc_notes": [
            "NOT FOR MANUFACTURE UNTIL STRUCTURAL SIGN-OFF: Final steel section gauges, lip dimensions, web stiffeners over ground screws, and screw schedules must be engineered and stamped by the LGSF supplier's Chartered Structural Engineer.",
            "Design floor chassis for habitable domestic imposed loads (≥ 1.5 kN/m² + 0.5 kN/m² partition allowance + 2.0 kN point load).",
        ],
        "sheets": [
            ("ST-01", "Structural Grid, Floor Chassis & Ground Screw Reactions", "1:50", "ST-01_Structural_Grid_and_Floor_Chassis", "Floor perimeter ring-beam, 19 interior 106×50 mm joists @ 400 mm c/c, mid-span bridging along Grid 2, and 15 ground screw reaction coordinates."),
            ("ST-02", "Roof Joist & Boxed Header Framing Plan (4.0° Pitch)", "1:50", "ST-02_Roof_Joist_and_Header_Plan", "15 sloped roof joists @ 600 mm c/c, continuous 7710 mm boxed front ring-header spanning three 2000 mm clerestories, king-post bearing points, and rear rim joist."),
            ("ST-03", "Unfolded External LGSF Wall Panel Framing Elevations", "1:50", "ST-03_External_Wall_Panel_Elevations", "Front (WF-01), Rear (WR-01), Left raked (WL-01), and Right raked (WRt-01) panel frames with exact stud centres, king posts, solid pier, and rear backing/nogging zones."),
            ("ST-04", "Internal Washroom Partition Framing & Opening Schedule", "1:25", "ST-04_Internal_Partition_Framing_and_Schedule", "1:25 elevations of Washroom Front (WP-01 with 889 mm steel pocket cassette + 838 mm clear doorway) and Right Return (WP-02 with 505 mm concealed cistern bay) plus Structural Openings table."),
        ],
        "csv": ("LGSF_OPENINGS_AND_MEMBERS.csv", "Complete LGSF Structural Members & Openings Schedule (CSV)"),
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
        "summary": "Exact setting-out grid for all 15 hot-dip galvanised helical ground screws (5×3 grid), diagonal squaring check, 1150 mm boundary clearances, and +50 mm laser-levelled bracket bearing detail.",
        "highlights": [
            "All 15 screw coordinates figured cleanly: X = 150, 2075, 4000, 5925, 7850 × Y = 150, 2000, 3850 mm (1925 × 1850 mm max centres).",
            "Built-in diagonal squaring verification (8543 mm across 7700 × 3700 mm perimeter grid) for accurate site setting out.",
            "1150 mm clearance from Left, Right & Rear boundaries to screw centres — ample room for handheld or mini-excavator torque drivers.",
            "1:10 bearing detail showing Ø140 mm flange at Z = +50 mm, 3 mm pest barrier sheet, and bolted 106 mm LGSF floor rim-beam.",
        ],
        "tbc_notes": [
            "Perform CAT & Genny underground service scan and confirm foul/water routes clear of screws A3/B3 before installation.",
            "Provide site torque / pull-out load test certificate (BS EN ISO 1461) matched to the LGSF Structural Engineer's Part A reaction loads.",
        ],
        "sheets": [
            ("FD-01", "Ground Screw Setting-Out Plan & Bearing Detail", "1:50 & 1:10", "FD-01_Ground_Screw_Setting_Out_Plan", "1:50 15-screw setting-out grid with boundary offsets & 8543 mm diagonal check, 1:10 screw head bearing detail, load-table placeholders, and mandatory pre-installation checks."),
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
        "summary": "Complete fabrication schedule for all 6 front-elevation Anthracite Black (RAL 7016) aluminium units — featuring Uw ≤ 1.2 W/m²K, PAS 24 (Part Q), Part K safety glazing, Part B egress hinges, and 32,000 mm² trickle vents.",
        "highlights": [
            "1:25 external elevations of D1 (2000 × 2100 mm low-threshold French door), W1 & W2 (1000 × 1905 mm tall windows), and C1–C3 (2000 × 300 mm clerestories).",
            "W1 & W2 explicitly specify side-hung 90° Part B fire-escape egress hinges (≥ 0.33 m² clear opening, sill 195 mm above FFL) so future sleeping use requires zero glazing replacement.",
            "Part K toughened/laminated safety glass mandated on D1, W1 & W2 (below 800 mm critical height) plus PAS 24 security certification.",
            "Integrated head trickle vents across all 6 units delivering 32,000 mm² total Equivalent Area (Part F habitable-ready).",
        ],
        "tbc_notes": [
            "Fabricator to verify exact Structural Opening (SO) site measurements and apply standard 10 mm manufacturing fitting tolerance prior to glass ordering.",
            "Supply FENSA / Certass certificate and manufacturer Uw & g-value datasheets for Building Control & future SAP records.",
        ],
        "sheets": [
            ("GL-01", "External Window & Door Schedule (Front Elevation Units)", "1:25", "GL-01_Window_and_Door_Schedule", "1:25 elevated drawings of D1, W1/W2, and C1–C3 with opening swing indicators, trickle vents, performance notes, and complete schedule table."),
        ],
        "csv": ("GLAZING_SCHEDULE.csv", "External Glazing & Ironmongery Schedule (CSV)"),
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
        "summary": "Envelope supply pack covering the 8 modular Kingspan QuadCore KS1000RW panels (4055 mm sloped length), 220 mm folded metal fascia/verge profiles, 110 mm rear box gutter, Western Red Cedar front, and Euroclass A1 boundary steel.",
        "highlights": [
            "Modular 1:50 Kingspan KS1000RW layup (8 × 1000 × 4055 mm true sloped length @ 4.0°, 32.44 m² sloped area, U = 0.15 W/m²K, white internal liner for unlined ceiling).",
            "1:10 folded metal flashing profiles for the 220 mm front fascia (8.02 m), 220 mm raked verges (2 × 4.06 m), and 110 × 75 mm rear box gutter.",
            "Exact net/gross cladding split: 12.43 m² net vertical Western Red Cedar front vs. 41.40 m² Euroclass A1 Anthracite trapezoidal steel across Left, Right & Rear boundary walls.",
        ],
        "tbc_notes": [
            "Confirm Euroclass A1 non-combustible certification for all three boundary steel cladding elevations (1.0 m boundary rule).",
            "Include stainless lost-head nails for Western Red Cedar and colour-matched RAL 7016 fasteners + cavity insect mesh strips.",
        ],
        "sheets": [
            ("RC-01", "Roof Panel Layup, Flashing Profiles & Cladding Zones", "1:50 & 1:10", "RC-01_Roof_Layup_Flashings_and_Cladding", "1:50 Kingspan KS1000RW layup plan, 1:10 folded fascia/verge/gutter profiles, and complete cladding/roofing area supply schedule."),
        ],
        "csv": ("CLADDING_SCHEDULE.csv", "Roofing, Cladding & Flashings Supply Schedule (CSV)"),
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
        "summary": "Two-sheet services & drainage pack for Electrician (Part P / BS 7671), Plumber/G3 Installer (80 L unvented cylinder), and Groundworks (foul sewer + BRE Digest 365 rainwater soakaway).",
        "highlights": [
            "ME-01 details the 63 A-capable armoured SWA sub-main, 10-way RCBO Consumer Unit (3 spare ways), BS 7671 Section 701 bathroom zones, BS 5839-6 LD2 interlinked fire alarms, 15 L/s washroom fan (Outside Zones), and capped Ø125 mm spare rear duct sleeve.",
            "ME-02 details the rear-wall bolted 80 L horizontal G3 unvented cylinder, visible tundish, 22 mm copper D2 discharge (Z = +140 mm), back-to-back washroom foul drain + capped spare rear waste stub, and 1:200 BRE 365 soakaway schematic (≥ 5.0 m clear).",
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
        "summary": "Thermal envelope & airtightness continuity dossier proving that the unfurnished build already satisfies UK Part L new-dwelling elemental U-value targets — ready for future SAP assessment without opening up any fabric.",
        "highlights": [
            "Continuous Red Thermal Loop (50 mm floor PIR + 50 mm continuous external wall PIR + 120 mm Kingspan KS1000RW + 100 mm Rockwool) and Blue VCL Airtightness Loop.",
            "Estimated U-values: Roof 0.11 W/m²K (0.15 panel alone), Walls 0.20 W/m²K, Floor 0.19 W/m²K, Glazing 1.20 W/m²K — every element meets Part L new-dwelling thresholds.",
            "50 mm continuous external PIR wrap eliminates repeating cold-bridging across all 106 mm LGSF steel studs (low Ψ-values).",
            "Exported CSV lists every net opaque & glazed area, thickness, λ-value, and U-value for direct SAP software entry.",
        ],
        "tbc_notes": [
            "Confirm True North glazing orientation (for Part O solar gain check) and manufacturer glazing g-value datasheet.",
            "Maintain dated photographic evidence (BREL record) of insulation & taped VCL laps during construction.",
        ],
        "sheets": [
            ("EN-01", "Thermal Envelope & Airtightness Continuity (SAP Dossier)", "1:50", "EN-01_Thermal_Envelope_and_Airtightness", "1:50 cross section illustrating continuous red thermal boundary and blue VCL airtightness line, complete SAP element table, and heated floor/volume metrics."),
        ],
        "csv": ("THERMAL_ELEMENTS_SAP.csv", "SAP / Part L Thermal Element Inputs (CSV)"),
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
        "summary": "Complete Bill of Quantities derived directly from the 3D BIM model geometry, paired with unfolded 1:50 layouts of every individual vertical 1220 mm × 18 mm OSB3 wall and partition sheet.",
        "highlights": [
            "Unfolded 1:50 internal OSB3 cutting layouts for Front (7 cols), Rear (7 cols), Left & Right raked walls (3 cols each), and both faces of Washroom partitions (10 panels).",
            "Full 19-line Bill of Quantities CSV covering ground screws, pest barrier, 100 mm Rockwool (123.2 m²), 50 mm PIR (88.7 m²), Egger Protect (22 boards), 12 mm & 18 mm OSB3 (19 + 23 full 8×4 sheets), battens (288 lm), cladding, Kingspan panels, and skirting.",
            "Includes explicit 10–15% cutting/wastage allowances for accurate merchant quoting.",
        ],
        "tbc_notes": [
            "Price specialist sub-packages separately using their dedicated tender packs: LGSF kit (Pack 03), Glazing (Pack 05), Kingspan/Cladding (Pack 06), and M&E/Soakaway (Pack 07).",
        ],
        "sheets": [
            ("QS-01", "Internal 18 mm OSB3 Panel Layout & Material Take-Off", "1:50", "QS-01_OSB3_Panel_Layout_and_Takeoff", "Unfolded 1:50 layouts of all zero-gap butt-jointed vertical 18 mm OSB3 internal sheets (external walls + washroom partitions) alongside summary material take-off table."),
        ],
        "csv": ("BILL_OF_QUANTITIES.csv", "Complete Bill of Quantities with Wastage Allowances (CSV)"),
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
        "summary": "Jargon-free consultation and property record sheet designed to reassure adjoining neighbours on height, privacy, and zero encroachment, while providing a completion-certificate checklist for future conveyancing and insurance.",
        "highlights": [
            "Clear 1:200 visual proof of 1.00 m wall setbacks on all 3 boundaries and 0.89 m rear gutter clearance — zero overhang or rainwater run-off onto neighbour land.",
            "1:100 Front Cedar and Side Raked profile showing modest 3.00 m height tapering to 2.72 m at the rear boundary with ZERO side or rear windows.",
            "Explains low-impact screw pile installation (no deep concrete trenches near boundary tree roots) and Euroclass A1 fire-safe boundary steel.",
            "Built-in 7-item Conveyancing & Insurer Completion Certificate Checklist (Planning/LDC, Building Control, Part A SE Calcs, Part P EIC, Part G3, FENSA/PAS 24, BREL thermal photos).",
        ],
        "tbc_notes": [
            "Update Site Address and True North before sharing with adjoining neighbours or filing in your property conveyancing folder.",
        ],
        "sheets": [
            ("NC-01", "Neighbour Consultation & Property Record Summary", "1:200 & 1:100", "NC-01_Neighbour_and_Property_Record", "Clean visual boundary setback plan, low-profile height & finish elevations, 6 key neighbour reassurances, and property conveyancing/insurer completion checklist."),
        ],
        "csv": None,
    },
]


def render_header(root_rel: str, active: str = "drawings") -> str:
    return f"""  <header class="site-header">
    <div class="container header-inner">
      <div class="brand">
        <a href="{root_rel}index.html" style="display:flex;align-items:center;gap:0.75rem;text-decoration:none;color:inherit;">
          <span class="brand-mark" aria-hidden="true"></span>
          <div>
            <p class="brand-title">UK Garden Outbuilding</p>
            <p class="brand-sub">CIAT Parametric BIM/CAD · 8000 × 4000 × 3000 mm</p>
          </div>
        </a>
      </div>
      <nav class="header-nav" aria-label="Primary">
        <a href="{root_rel}index.html#viewer-3d">3D Walkthrough</a>
        <a href="{root_rel}drawings/index.html"{" style='color:var(--cedar-dark);font-weight:700;'" if active == 'drawings' else ''}>Drawing Packs (10)</a>
        <a href="{root_rel}index.html#specs">Compliance</a>
        <a class="nav-repo" href="https://github.com/smford/shed-ai-rendered" target="_blank" rel="noopener">GitHub Repo</a>
      </nav>
    </div>
  </header>"""


def render_footer(root_rel: str) -> str:
    return f"""  <footer class="site-footer">
    <div class="container footer-inner">
      <p style="margin:0;">UK Garden Outbuilding (8000 × 4000 × 3000 mm) · Unfurnished Incidental Shell Engineered to Habitable Fabric Standard · Rev P01</p>
      <p style="margin:0;">
        <a href="{root_rel}index.html">← 3D BIM Showcase</a> ·
        <a href="{root_rel}drawings/index.html">All 10 Drawing Packs</a> ·
        <a href="https://github.com/smford/shed-ai-rendered/blob/main/DRAWINGS_PROMPT.md" target="_blank" rel="noopener">DRAWINGS_PROMPT.md</a>
      </p>
    </div>
  </footer>"""


def build_signpost() -> None:
    cards_html = []
    for p in PACKS:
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
            <span class="pack-num-badge">PACK {esc(p['num'])}</span>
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

    page = f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Architectural Drawing Packs (10 Stakeholders) — UK Garden Outbuilding</title>
  <meta name="description" content="Signpost to all 10 stakeholder ISO A3 architectural drawing packs, vector PDFs, SVGs, and CSV schedules for the 8000 × 4000 × 3000 mm UK Garden Outbuilding.">
  <link rel="stylesheet" href="../styles.css">
  <link rel="stylesheet" href="./drawings.css">
</head>
<body>
{render_header("../", active="drawings")}

  <main>
    <section class="drawings-hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="../index.html">3D BIM Showcase</a>
          <span aria-hidden="true">/</span>
          <span>Architectural Drawing Packs</span>
        </nav>
        <p class="eyebrow">UK CIAT Technical Documentation · ISO A3 Vector PDFs + SVGs + CSV Schedules</p>
        <h1>Architectural &amp; Technical Drawing Packs Signpost</h1>
        <p class="lead">
          Select the dedicated drawing pack tailored for your stakeholder role below. Every sheet is generated to true UK metric architectural scales (<code>1:200</code> to <code>1:10</code>) directly from the verified 3D BIM model coordinates.
        </p>

        <div class="strategy-banner">
          <div>
            <h3>1. Strict Unfurnished Incidental Use</h3>
            <p>All Planning, Building Control &amp; Neighbour sheets depict an open <strong>Hobby Workshop &amp; Home Gym</strong> (<code>23.16 m²</code>) + <strong>Washroom/WC</strong> (<code>2.52 m²</code>, Total <code>25.93 m²</code> GIA) — zero bedroom or kitchen cues, avoiding separate Council Tax banding.</p>
          </div>
          <div>
            <h3>2. Future-Proofed Habitable Fabric (Zero Rework)</h3>
            <p>Structure, <code>838 mm</code> washroom pocket door, solid front pier (<code>X=5000..5350</code>), Part B egress windows, Euroclass A1 boundary steel, <code>50 mm</code> continuous PIR, spare <code>Ø125 mm</code> duct &amp; waste stubs, and BRE 365 soakaway are built in from day one.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="metrics-band" aria-label="Drawing package metrics">
      <div class="container metrics-grid">
        <div class="metric-card">
          <span class="metric-value">10 Packs</span>
          <span class="metric-label">Dedicated Stakeholder Portals</span>
        </div>
        <div class="metric-card">
          <span class="metric-value">20 Sheets</span>
          <span class="metric-label">True-Scale ISO A3 Vector PDFs</span>
        </div>
        <div class="metric-card">
          <span class="metric-value">5 CSVs</span>
          <span class="metric-label">Steel, Glazing, Cladding, SAP &amp; BOQ</span>
        </div>
        <div class="metric-card">
          <span class="metric-value">Rev P01</span>
          <span class="metric-label">Site Metadata Marked <code>TBC</code></span>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="eyebrow">Choose a Stakeholder Pack</p>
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

        <div class="pack-overview-grid" style="margin-top:2.25rem;">
          <div class="info-panel is-warning">
            <h2>Pre-Submission Items Currently Marked <code>TBC</code></h2>
            <ul>
              <li><strong>Site Details:</strong> Site Address, Postcode, Client Name, and Local Planning Authority name (editable once in <code>scripts/drawings_lib.py</code>).</li>
              <li><strong>Site Survey:</strong> Confirm True North compass bearing, exact distance to main house, and existing ground slope levels.</li>
              <li><strong>Licensed OS Location Plan (1:1250):</strong> Purchase an up-to-date OS MasterMap extract for Planning Portal validation alongside <code>PL-01</code>.</li>
              <li><strong>Part A Structural Calcs:</strong> Obtain stamped Eurocode 3 calculations from the appointed LGSF supplier's Chartered Structural Engineer.</li>
            </ul>
          </div>
          <div class="info-panel">
            <h2>How to Regenerate with Final Site Details</h2>
            <ul>
              <li>Update <code>PROJECT_META</code> inside <code>scripts/drawings_lib.py</code> with your site address, postcode, client name, and LPA.</li>
              <li>Run <code>python3 scripts/generate_packs_1_to_3.py</code> and <code>python3 scripts/generate_packs_4_to_10.py</code> to rebuild all 20 vector A3 PDFs &amp; SVGs.</li>
              <li>Push to <code>main</code> — GitHub Actions automatically rebuilds and publishes the entire drawing showcase &amp; downloads.</li>
            </ul>
          </div>
        </div>
      </div>
    </section>
  </main>

{render_footer("../")}
  <script type="module" src="./drawings.js"></script>
</body>
</html>
"""
    SITE_DRAWINGS.mkdir(parents=True, exist_ok=True)
    (SITE_DRAWINGS / "index.html").write_text(page, encoding="utf-8")


def render_csv_section(pack_slug: str, csv_info: tuple[str, str] | None) -> str:
    if not csv_info:
        return ""
    csv_name, csv_title = csv_info
    csv_path = DRAWINGS_SRC / pack_slug / csv_name
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    if not rows:
        return ""
    headers = rows[0]
    body_rows = rows[1:]
    th_html = "".join(f"<th>{esc(h.replace('_', ' '))}</th>" for h in headers)
    tr_html = []
    for r in body_rows:
        tds = "".join(f"<td>{esc(c)}</td>" for c in r)
        tr_html.append(f"<tr>{tds}</tr>")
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
                {''.join(tr_html)}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </section>"""


def build_pack_page(idx: int) -> None:
    p = PACKS[idx]
    prev_p = PACKS[idx - 1] if idx > 0 else None
    next_p = PACKS[idx + 1] if idx < len(PACKS) - 1 else None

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
                  data-sheet-title="{esc(code)} — {esc(stitle)} (Scale {esc(sscale)} @ A3)"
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
              data-sheet-title="{esc(code)} — {esc(stitle)} (Scale {esc(sscale)} @ A3)"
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

    csv_section = render_csv_section(p["slug"], p["csv"])
    jump_csv = '<a class="btn btn-secondary" href="#schedule-csv">Jump to CSV Schedule</a>' if p["csv"] else ""

    prev_html = (
        f'<a class="pager-link" href="../{esc(prev_p["slug"])}/index.html">← Pack {esc(prev_p["num"])}: {esc(prev_p["short_title"])}</a>'
        if prev_p
        else '<a class="pager-link" href="../index.html">← Back to All 10 Packs</a>'
    )
    next_html = (
        f'<a class="pager-link" href="../{esc(next_p["slug"])}/index.html">Pack {esc(next_p["num"])}: {esc(next_p["short_title"])} →</a>'
        if next_p
        else '<a class="pager-link" href="../index.html">Return to Signpost Hub →</a>'
    )

    page = f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Pack {esc(p['num'])}: {esc(p['audience'])} — UK Garden Outbuilding</title>
  <meta name="description" content="{esc(p['summary'])}">
  <link rel="stylesheet" href="../../styles.css">
  <link rel="stylesheet" href="../drawings.css">
</head>
<body>
{render_header("../../", active="drawings")}

  <main>
    <section class="drawings-hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="../../index.html">3D BIM Showcase</a>
          <span aria-hidden="true">/</span>
          <a href="../index.html">Drawing Packs</a>
          <span aria-hidden="true">/</span>
          <span>Pack {esc(p['num'])} — {esc(p['short_title'])}</span>
        </nav>
        <div class="pack-meta-row" style="justify-content:flex-start;margin-bottom:0.5rem;">
          <span class="sheet-code">PACK {esc(p['num'])}</span>
          <span class="status-pill">{esc(p['status'])}</span>
          <span class="scale-tag">Scales: {esc(p['scales'])} @ ISO A3</span>
        </div>
        <h1>{esc(p['audience'])}</h1>
        <p class="lead">{esc(p['summary'])}</p>
        <div class="hero-actions" style="margin-top:1rem;">
          <a class="btn btn-primary" href="#sheets">Inspect A3 Sheets ({len(p['sheets'])})</a>
          {jump_csv}
          <a class="btn btn-secondary" href="../index.html">All 10 Packs</a>
        </div>

        <div class="pack-overview-grid">
          <div class="info-panel">
            <h2>Key Technical &amp; Regulatory Scope</h2>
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
            <p class="eyebrow">True-Scale ISO A3 Landscape Drawings (Click Any Sheet to Zoom Full-Screen)</p>
            <h2>Sheets Included in Pack {esc(p['num'])}</h2>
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
        <a class="pager-link" href="../index.html">Signpost Hub (All 10 Packs)</a>
        {next_html}
      </nav>
    </div>
  </main>

  <dialog id="sheet-lightbox" class="sheet-dialog" closedby="any">
    <div class="sheet-dialog-bar">
      <h3 data-dlg-title>Sheet Preview</h3>
      <div class="sheet-dialog-actions">
        <a class="btn-sm btn-svg" data-dlg-svg href="#" target="_blank" rel="noopener">Open Raw SVG</a>
        <a class="btn-sm btn-pdf" data-dlg-pdf href="#" download>Download A3 PDF</a>
        <button type="button" class="sheet-dialog-close" data-dlg-close>Close ✕</button>
      </div>
    </div>
    <div class="sheet-dialog-body">
      <img data-dlg-img src="" alt="">
    </div>
  </dialog>

{render_footer("../../")}
  <script type="module" src="../drawings.js"></script>
</body>
</html>
"""
    out_folder = SITE_DRAWINGS / p["slug"]
    out_folder.mkdir(parents=True, exist_ok=True)
    (out_folder / "index.html").write_text(page, encoding="utf-8")


def main() -> None:
    build_signpost()
    for i in range(len(PACKS)):
        build_pack_page(i)
    print(f"Built Signpost Hub + {len(PACKS)} stakeholder pack webpages in {SITE_DRAWINGS}.")


if __name__ == "__main__":
    main()
