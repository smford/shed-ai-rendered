"""
Generate Drawing Packs 4 through 10:
  Pack 4  (04-foundations-groundscrews): FD-01
  Pack 5  (05-glazing-doors):            GL-01 + GLAZING_SCHEDULE.csv
  Pack 6  (06-roofing-cladding):         RC-01 + CLADDING_SCHEDULE.csv
  Pack 7  (07-mep-drainage):             ME-01, ME-02
  Pack 8  (08-energy-sap):               EN-01 + THERMAL_ELEMENTS_SAP.csv
  Pack 9  (09-quantities-tendering):     QS-01 + BILL_OF_QUANTITIES.csv
  Pack 10 (10-neighbour-conveyancing):   NC-01
"""

from __future__ import annotations

import math
from pathlib import Path
from drawings_lib import (
    A3Sheet,
    BATH_PART_FRONT_Y0,
    BATH_PART_FRONT_Y1,
    BATH_PART_RIGHT_X0,
    BATH_PART_RIGHT_X1,
    BATH_X0,
    BATH_X1,
    BATH_Y0,
    BATH_Y1,
    BOUND_L,
    BOUND_R,
    BOUND_REAR,
    DRAWINGS_ROOT,
    EXT_D,
    EXT_W,
    ElevTransform,
    FRONT_OPENINGS,
    INT_X0,
    INT_X1,
    INT_Y0,
    INT_Y1,
    POCKET_DOOR_X0,
    POCKET_DOOR_X1,
    PlanTransform,
    SCREW_XS,
    SCREW_YS,
    STR_X0,
    STR_X1,
    STR_Y0,
    STR_Y1,
    Y_GUTTER_OUT,
    Y_ROOF_OVERHANG,
    Z_FFL,
    Z_JOIST_T,
    Z_PEST_T,
    Z_PIR_T,
    Z_SCREW_T,
    draw_unfurnished_shell_plan,
    write_csv,
    z_joist_bot,
    z_joist_top,
    z_roof_top,
)


# ==============================================================================
# PACK 4: GROUND SCREW & FOUNDATION INSTALLER
# ==============================================================================
def build_fd_01(out_dir: Path) -> None:
    sh = A3Sheet(
        dwg_no="FD-01",
        title="GROUND SCREW SETTING-OUT PLAN & BEARING DETAIL",
        pack_label="Pack 04 — Ground Screw & Foundation Installer",
        scale_text="1:50 & 1:10",
        status="FOR FOUNDATION TENDER & SETTING OUT",
    )

    sh.view_title(18, 22, "15-Screw Foundation Setting-Out Plan (5 × 3 Grid)", "1:50")
    tf = PlanTransform(ox=52.0, oy=194.0, denom=50)

    # Boundaries
    sh.poly(
        [(tf.x(BOUND_L), tf.y(0)), (tf.x(BOUND_L), tf.y(BOUND_REAR)), (tf.x(BOUND_R), tf.y(BOUND_REAR)), (tf.x(BOUND_R), tf.y(0))],
        fill="none",
        stroke="#DC2626",
        sw=0.35,
        dash="4.0,1.5,0.8,1.5",
        close=False,
    )
    # Cladding footprint & structural chassis footprint
    x, y, w, h = tf.rect_mm(0, 0, EXT_W, EXT_D)
    sh.rect(x, y, w, h, fill="#F8FAFC", stroke="#94A3B8", sw=0.22, dash="2.0,1.0")
    x, y, w, h = tf.rect_mm(STR_X0, STR_Y0, STR_X1, STR_Y1)
    sh.rect(x, y, w, h, fill="none", stroke="#1E3A8A", sw=0.38)

    # Diagonal squaring check line (GS-A1 to GS-E3 -> 7700 x 3700 -> diag = 8542.8 mm)
    sh.line(tf.x(150), tf.y(150), tf.x(7850), tf.y(3850), stroke="#0284C7", sw=0.22, dash="2.5,1.2")
    sh.line(tf.x(150), tf.y(3850), tf.x(7850), tf.y(150), stroke="#0284C7", sw=0.22, dash="2.5,1.2")
    sh.text(tf.x(4000), tf.y(2450), "DIAGONAL SQUARING CHECK: 8543 mm (7700 × 3700 mm)", size=1.85, weight="bold", fill="#0369A1", anchor="middle", halo=True)

    # Gridlines & 15 Ground Screws
    g_cols = ["A", "B", "C", "D", "E"]
    for ci, sx in enumerate(SCREW_XS):
        sh.line(tf.x(sx), tf.y(-550), tf.x(sx), tf.y(4550), stroke="#64748B", sw=0.14, dash="3.0,1.2,0.6,1.2")
        sh.circle(tf.x(sx), tf.y(4650), 2.2, fill="#FFFFFF", stroke="#0F172A", sw=0.25)
        sh.text(tf.x(sx), tf.y(4650) + 0.75, g_cols[ci], size=1.9, weight="bold", fill="#0F172A", anchor="middle")
    for ri, sy in enumerate(SCREW_YS, start=1):
        sh.line(tf.x(-650), tf.y(sy), tf.x(8650), tf.y(sy), stroke="#64748B", sw=0.14, dash="3.0,1.2,0.6,1.2")
        sh.circle(tf.x(-750), tf.y(sy), 2.2, fill="#FFFFFF", stroke="#0F172A", sw=0.25)
        sh.text(tf.x(-750), tf.y(sy) + 0.75, str(ri), size=1.9, weight="bold", fill="#0F172A", anchor="middle")

    for ci, sx in enumerate(SCREW_XS):
        for ri, sy in enumerate(SCREW_YS, start=1):
            sh.circle(tf.x(sx), tf.y(sy), 2.1, fill="#FEF3C7", stroke="#B45309", sw=0.35)
            sh.circle(tf.x(sx), tf.y(sy), 0.75, fill="#B45309", stroke="none", sw=0)
            sh.text(tf.x(sx) + 2.4, tf.y(sy) - 1.6, f"{g_cols[ci]}{ri}", size=1.65, weight="bold", fill="#0F172A", halo=True)
            sh.text(tf.x(sx) + 2.4, tf.y(sy) + 2.3, f"({int(sx)},{int(sy)})", size=1.35, fill="#475569", halo=True)

    # Exact setting-out dimension chains
    sh.dim_h(tf.x(BOUND_L), tf.x(150), tf.y(-1100), tf.y(0), tf.y(150), "1150", text_dy=2.9, color="#DC2626", font_size=1.8)
    sh.dim_h(tf.x(150), tf.x(2075), tf.y(-1100), tf.y(150), tf.y(150), "1925", text_dy=2.9, font_size=1.8)
    sh.dim_h(tf.x(2075), tf.x(4000), tf.y(-1100), tf.y(150), tf.y(150), "1925", text_dy=2.9, font_size=1.8)
    sh.dim_h(tf.x(4000), tf.x(5925), tf.y(-1100), tf.y(150), tf.y(150), "1925", text_dy=2.9, font_size=1.8)
    sh.dim_h(tf.x(5925), tf.x(7850), tf.y(-1100), tf.y(150), tf.y(150), "1925", text_dy=2.9, font_size=1.8)
    sh.dim_h(tf.x(7850), tf.x(BOUND_R), tf.y(-1100), tf.y(150), tf.y(0), "1150", text_dy=2.9, color="#DC2626", font_size=1.8)

    sh.dim_v(tf.y(BOUND_REAR), tf.y(3850), tf.x(8450), tf.x(7850), tf.x(7850), "1150", text_dx=2.5, color="#DC2626", font_size=1.75)
    sh.dim_v(tf.y(3850), tf.y(2000), tf.x(8450), tf.x(7850), tf.x(7850), "1850", text_dx=2.5, font_size=1.8)
    sh.dim_v(tf.y(2000), tf.y(150), tf.x(8450), tf.x(7850), tf.x(7850), "1850", text_dx=2.5, font_size=1.8)

    # Right Upper: 1:10 Ground Screw Head & Bearing Detail
    sh.view_title(276, 22, "Detail FD-A — Screw Bearing", "1:10")
    ed = ElevTransform(ox=318.0, oy=90.0, denom=10, span_h=400.0)
    sh.rect(ed.x(-150), ed.y(0), 650 * ed.s, 8.0, fill="url(#hatch-earth)", stroke="none", sw=0)
    sh.line(ed.x(-150), ed.y(0), ed.x(500), ed.y(0), stroke="#0F172A", sw=0.4)
    # Screw shaft Ø76 + Flange Ø140 (Z=0..50)
    sh.rect(ed.x(112), ed.y(40), 76 * 0.1, 40 * 0.1, fill="#94A3B8", stroke="#0F172A", sw=0.25)
    sh.rect(ed.x(80), ed.y(50), 140 * 0.1, 10 * 0.1, fill="#64748B", stroke="#0F172A", sw=0.28)
    sh.rect(ed.x(112), ed.y(0), 76 * 0.1, 7.5, fill="#CBD5E1", stroke="#475569", sw=0.2, dash="1.0,0.6")
    # 3mm Pest barrier + 106mm LGSF rim beam + 50mm PIR + 22mm Egger
    sh.rect(ed.x(0), ed.y(53), 420 * 0.1, 3 * 0.1, fill="#111827", stroke="#111827", sw=0.18)
    sh.rect(ed.x(125), ed.y(159), 50 * 0.1, 106 * 0.1, fill="url(#hatch-steel)", stroke="#0F172A", sw=0.3)
    sh.rect(ed.x(175), ed.y(159), 245 * 0.1, 106 * 0.1, fill="url(#hatch-rockwool)", stroke="#0F172A", sw=0.2)
    sh.rect(ed.x(125), ed.y(209), 295 * 0.1, 50 * 0.1, fill="url(#hatch-pir)", stroke="#0F172A", sw=0.2)
    sh.rect(ed.x(125), ed.y(231), 295 * 0.1, 22 * 0.1, fill="url(#hatch-osb)", stroke="#0F172A", sw=0.22)
    sh.level_marker(ed.x(0) - 2, ed.y(50), "+0.050 BRACKET", side="left")
    sh.level_marker(ed.x(0) - 2, ed.y(0), "±0.000 GL", side="left")
    sh.callout(ed.x(150), ed.y(105), ed.x(300), ed.y(270), ["106 mm LGSF Rim Beam", "Bolted Through 3 mm Pest Sheet"], anchor="start", size=1.7)

    # Right Mid: Load & Installation Table
    sh.table(
        276,
        112,
        [28, 36, 64],
        ["Screw Row", "Qty & Grid", "Design Load / Verification (TBC SE)"],
        [
            ["Row 1 (Front)", "5 (A1–E1)", "Per LGSF SE Calcs (Est. 6–10 kN/screw)"],
            ["Row 2 (Mid)", "5 (A2–E2)", "Mid-span floor spine (Est. 8–12 kN/screw)"],
            ["Row 3 (Rear)", "5 (A3–E3)", "Rear wall + roof (Est. 7–11 kN/screw)"],
            ["Uplift / Wind", "All 15 Screws", "Verify tensile pull-out ≥ 5.0 kN/screw"],
            ["Level Tol.", "Z = +50 mm", "Laser-levelled to ±2 mm across all 15 heads"],
        ],
        row_h=6.2,
        header_h=5.6,
        font_size=1.75,
        title="Ground Screw Schedule & SE Sign-Off Placeholders",
    )

    sh.note_box(
        276,
        154,
        128,
        "Pre-Installation Checks (Mandatory)",
        [
            "1. CAT & Genny underground service scan before driving.",
            "2. Confirm foul drain & water main routes clear of A3/B3.",
            "3. Carry out site torque / pull-out load test certificate",
            "   for Building Control Part A sign-off (min 1200–1600 mm",
            "   hot-dip galvanised BS EN ISO 1461 helical screws).",
            "4. Maintain 50 mm minimum ventilated air gap above finished",
            "   ground level on all 15 brackets (adjust length for slope).",
            "5. Boundary clearance: 1150 mm to screw centre (ample",
            "   clearance for handheld/mini-excavator torque driver).",
        ],
        size=1.78,
        leading=2.95,
    )

    sh.scale_bar(20, 258, 50)
    sh.scale_bar(92, 258, 10)
    sh.save(out_dir, "FD-01_Ground_Screw_Setting_Out_Plan")


# ==============================================================================
# PACK 5: WINDOW & DOOR FABRICATOR
# ==============================================================================
def build_gl_01(out_dir: Path) -> None:
    sh = A3Sheet(
        dwg_no="GL-01",
        title="EXTERNAL WINDOW & DOOR SCHEDULE (FRONT ELEVATION UNITS)",
        pack_label="Pack 05 — Window & Door Fabricator",
        scale_text="1:25",
        status="FOR GLAZING TENDER & FABRICATION VERIFICATION",
    )

    sh.view_title(18, 20, "Elevated Window & Door Types (Viewed Externally — Anthracite Black RAL 7016)", "1:25")
    # Draw D1 (2000x2100 = 80x84mm), W1/W2 (1000x1905 = 40x76.2mm), C1-C3 (2000x300 = 80x12mm) at 1:25
    s = 1.0 / 25.0  # 1000mm = 40mm

    def draw_unit_d1(ox: float, oy: float) -> None:
        w, h = 2000 * s, 2100 * s
        sh.rect(ox, oy - h, w, h, fill="#2B2E33", stroke="#0F172A", sw=0.4)
        # Low threshold
        sh.rect(ox, oy - 22 * s, w, 22 * s, fill="#94A3B8", stroke="#0F172A", sw=0.2)
        # Two French leaves
        m = 55 * s
        mid = ox + w / 2.0
        for lx0, lx1 in [(ox + m, mid - 1.2), (mid + 1.2, ox + w - m)]:
            lw = lx1 - lx0
            lh = h - 22 * s - m - 0.5
            sh.rect(lx0, oy - h + m, lw, lh, fill="#374151", stroke="#0F172A", sw=0.25)
            sh.rect(lx0 + 70 * s, oy - h + m + 70 * s, lw - 140 * s, lh - 180 * s, fill="#CFE4F2", stroke="#1E293B", sw=0.2)
            # Outward swing dashed triangle (hinge on outer edge)
            if lx0 < mid:
                sh.poly([(lx0 + lw, oy - h + m), (lx0, oy - h / 2), (lx0 + lw, oy - 22 * s)], fill="none", stroke="#1E40AF", sw=0.16, dash="1.5,1.0", close=False)
            else:
                sh.poly([(lx0, oy - h + m), (lx0 + lw, oy - h / 2), (lx0, oy - 22 * s)], fill="none", stroke="#1E40AF", sw=0.16, dash="1.5,1.0", close=False)
        # Trickle vents (2x 600mm in head)
        sh.rect(ox + 200 * s, oy - h + 0.6, 600 * s, 1.3, fill="#0F172A", stroke="#FFFFFF", sw=0.15)
        sh.rect(ox + 1200 * s, oy - h + 0.6, 600 * s, 1.3, fill="#0F172A", stroke="#FFFFFF", sw=0.15)
        # Handle on right master leaf
        sh.rect(mid + 2.2, oy - 1020 * s, 1.2, 6.0, fill="#E2E8F0", stroke="#0F172A", sw=0.18)
        sh.text(ox + w / 2, oy - h / 2, "SAFETY GLASS (PART K)", size=1.8, weight="bold", fill="#1E3A8A", anchor="middle", halo=True)
        sh.text(ox + w / 2, oy - h / 2 + 3.5, "PAS 24 / U=1.2 W/m²K", size=1.7, fill="#1E3A8A", anchor="middle", halo=True)
        sh.dim_h(ox, ox + w, oy + 5.5, oy, oy, "SO 2000", text_dy=2.8)
        sh.dim_v(oy - h, oy, ox - 5.5, ox, ox, "SO 2100", text_dx=-1.4)
        sh.text(ox + w / 2, oy - h - 4.0, "TYPE D1 — CENTRAL FRENCH DOOR (QTY: 1)", size=2.2, weight="bold", fill="#0F172A", anchor="middle")
        sh.text(ox + w / 2, oy - h - 1.2, "X = 3000..5000  |  Z = 231..2331 (FFL Low Threshold)", size=1.7, fill="#475569", anchor="middle")

    def draw_unit_w(ox: float, oy: float) -> None:
        w, h = 1000 * s, 1905 * s
        sh.rect(ox, oy - h, w, h, fill="#2B2E33", stroke="#0F172A", sw=0.4)
        # Drip cill
        sh.rect(ox - 0.8, oy, w + 1.6, 1.0, fill="#1F242B", stroke="#0F172A", sw=0.2)
        m = 97 * s
        sh.rect(ox + m, oy - h + m, w - 2 * m, h - 2 * m, fill="#CFE4F2", stroke="#1E293B", sw=0.22)
        # Side-hung egress casement indicator
        sh.poly([(ox + w - m, oy - h + m), (ox + m, oy - h / 2), (ox + w - m, oy - m)], fill="none", stroke="#DC2626", sw=0.22, dash="1.5,1.0", close=False)
        # Trickle vent in head
        sh.rect(ox + 250 * s, oy - h + 0.6, 500 * s, 1.2, fill="#0F172A", stroke="#FFFFFF", sw=0.15)
        sh.text(ox + w / 2, oy - h / 2 - 2.0, "PART B EGRESS", size=1.75, weight="bold", fill="#DC2626", anchor="middle", halo=True)
        sh.text(ox + w / 2, oy - h / 2 + 1.5, "PART K SAFETY", size=1.65, weight="bold", fill="#1E3A8A", anchor="middle", halo=True)
        sh.text(ox + w / 2, oy - h / 2 + 4.8, "PAS 24 / U=1.2", size=1.6, fill="#334155", anchor="middle", halo=True)
        sh.dim_h(ox, ox + w, oy + 5.5, oy, oy, "SO 1000", text_dy=2.8)
        sh.dim_v(oy - h, oy, ox - 5.5, ox, ox, "SO 1905", text_dx=-1.4)
        sh.text(ox + w / 2, oy - h - 4.0, "TYPE W1 & W2 — TALL WINDOWS (QTY: 2)", size=2.15, weight="bold", fill="#0F172A", anchor="middle")
        sh.text(ox + w / 2, oy - h - 1.2, "Sill +426 (195 > FFL)  |  Head +2331", size=1.7, fill="#475569", anchor="middle")

    def draw_unit_c(ox: float, oy: float) -> None:
        w, h = 2000 * s, 300 * s
        sh.rect(ox, oy - h, w, h, fill="#2B2E33", stroke="#0F172A", sw=0.38)
        sh.rect(ox - 0.6, oy, w + 1.2, 0.9, fill="#1F242B", stroke="#0F172A", sw=0.2)
        m = 45 * s
        sh.rect(ox + m, oy - h + m, w - 2 * m, h - 2 * m, fill="#CFE4F2", stroke="#1E293B", sw=0.2)
        sh.rect(ox + 700 * s, oy - h + 0.4, 600 * s, 1.0, fill="#0F172A", stroke="#FFFFFF", sw=0.14)
        sh.text(ox + w / 2, oy - h / 2 + 0.6, "FIXED GLAZING  |  TRICKLE VENT IN HEAD  |  U = 1.2 W/m²K", size=1.65, weight="bold", fill="#1E3A8A", anchor="middle", halo=True)
        sh.dim_h(ox, ox + w, oy + 5.5, oy, oy, "SO 2000", text_dy=2.8)
        sh.dim_v(oy - h, oy, ox - 5.5, ox, ox, "SO 300", text_dx=-1.4)
        sh.text(ox + w / 2, oy - h - 4.0, "TYPE C1, C2 & C3 — CLERESTORY WINDOWS (QTY: 3)", size=2.15, weight="bold", fill="#0F172A", anchor="middle")
        sh.text(ox + w / 2, oy - h - 1.2, "Z = 2439..2739 (108 mm Transom Above Main Heads)", size=1.7, fill="#475569", anchor="middle")

    draw_unit_d1(30.0, 120.0)
    draw_unit_w(138.0, 120.0)
    draw_unit_c(212.0, 62.0)

    # Glazing Notes box next to C1-C3
    sh.note_box(
        204,
        74,
        198,
        "Fabricator Performance & Compliance Specification",
        [
            "• System: Thermally broken architectural aluminium, polyester powder coated Anthracite Black (RAL 7016 Matt).",
            "• Thermal Performance: Whole-unit Uw ≤ 1.2 W/m²K (warm-edge spacer, low-E argon double/triple glazing).",
            "• Security (Part Q): PAS 24:2022 certified on D1, W1 & W2 (multi-point locks, laminated inner pane P1A).",
            "• Safety Glazing (Part K): BS EN 12150 / 12600 toughened/laminated safety glass on D1, W1 & W2 (sills < 800 mm).",
            "• Fire Escape Egress (Part B): W1 & W2 MUST be fitted with side-hung 90° egress friction hinges delivering ≥ 0.33 m²",
            "  clear unobstructed opening (min 450 × 450 mm) so future habitable sleeping use needs zero window replacement.",
            "• Part F Trickle Vents: Total background Equivalent Area ≥ 30,000 mm² across 7 head vents (habitable-ready).",
            "• Manufacturing Tolerance: Deduct 10 mm overall width & height from figured Structural Openings (SO) — verify on site.",
        ],
        size=1.78,
        leading=2.95,
    )

    # Full Glazing Schedule Table (Bottom-Left)
    sh.table(
        18,
        142,
        [16, 40, 26, 26, 26, 28, 30, 62],
        ["ID", "Location (Front)", "SO W×H", "Sill / Head", "Glass Area", "Trickle EA", "Part B / K / Q", "Opening & Ironmongery Spec"],
        [
            ["D1", "Centre (3000..5000)", "2000×2100", "231 / 2331", "3.04 m²", "2× 5000 mm²", "Part K + PAS 24", "Outward twin French door, low threshold"],
            ["W1", "Left (1000..2000)", "1000×1905", "426 / 2331", "1.38 m²", "1× 5000 mm²", "Egress+K+PAS24", "Side-hung 90° egress casement, drip cill"],
            ["W2", "Right (6000..7000)", "1000×1905", "426 / 2331", "1.38 m²", "1× 5000 mm²", "Egress+K+PAS24", "Side-hung 90° egress casement, drip cill"],
            ["C1", "Cler. L (650..2650)", "2000×300", "2439 / 2739", "0.40 m²", "1× 4000 mm²", "U=1.2 + Trickle", "Fixed glazed frame, alum. drip cill"],
            ["C2", "Cler. C (3000..5000)", "2000×300", "2439 / 2739", "0.40 m²", "1× 4000 mm²", "U=1.2 + Trickle", "Fixed glazed frame, alum. drip cill"],
            ["C3", "Cler. R (5350..7350)", "2000×300", "2439 / 2739", "0.40 m²", "1× 4000 mm²", "U=1.2 + Trickle", "Fixed glazed frame, alum. drip cill"],
            ["TOTAL", "6 Front Glazed Units", "9.81 m² SO", "All Flush", "7.00 m²", "32,000 mm²", "FENSA / Certass", "CSV: 05-glazing-doors/GLAZING_SCHEDULE.csv"],
        ],
        row_h=6.2,
        header_h=5.8,
        font_size=1.72,
        title="Schedule of External Doors & Windows (All Units on Front Elevation Y = 0..140 mm)",
        aligns=["center", "start", "center", "center", "end", "end", "center", "start"],
    )

    sh.scale_bar(20, 258, 25)
    sh.save(out_dir, "GL-01_Window_and_Door_Schedule")

    write_csv(
        out_dir / "GLAZING_SCHEDULE.csv",
        ["Unit_ID", "Description", "Qty", "SO_Width_mm", "SO_Height_mm", "X_Range_mm", "Z_Range_mm", "Gross_SO_Area_m2", "Uw_Target_Wm2K", "Trickle_EA_mm2", "Safety_PartK", "Security_PartQ", "PartB_Egress", "Finish_RAL"],
        [
            ["D1", "Central Outward Twin French Door (Low Threshold)", 1, 2000, 2100, "3000..5000", "231..2331", 4.20, 1.2, 10000, "Yes (BS EN 12150/12600)", "PAS 24", "Main Exit", "RAL 7016 Anthracite Black"],
            ["W1", "Front Left Tall Egress Casement Window", 1, 1000, 1905, "1000..2000", "426..2331", 1.91, 1.2, 5000, "Yes (Sill 195mm < 800mm)", "PAS 24", "Yes (90 deg Egress Hinges)", "RAL 7016 Anthracite Black"],
            ["W2", "Front Right Tall Egress Casement Window", 1, 1000, 1905, "6000..7000", "426..2331", 1.91, 1.2, 5000, "Yes (Sill 195mm < 800mm)", "PAS 24", "Yes (90 deg Egress Hinges)", "RAL 7016 Anthracite Black"],
            ["C1", "Front Left Fixed Clerestory Window", 1, 2000, 300, "650..2650", "2439..2739", 0.60, 1.2, 4000, "Double Glazed Low-E", "Toughened Opt.", "N/A", "RAL 7016 Anthracite Black"],
            ["C2", "Front Centre Fixed Clerestory Window", 1, 2000, 300, "3000..5000", "2439..2739", 0.60, 1.2, 4000, "Double Glazed Low-E", "Toughened Opt.", "N/A", "RAL 7016 Anthracite Black"],
            ["C3", "Front Right Fixed Clerestory Window", 1, 2000, 300, "5350..7350", "2439..2739", 0.60, 1.2, 4000, "Double Glazed Low-E", "Toughened Opt.", "N/A", "RAL 7016 Anthracite Black"],
        ],
    )


# ==============================================================================
# PACK 6: ROOFING & CLADDING SUPPLIERS
# ==============================================================================
def build_rc_01(out_dir: Path) -> None:
    sh = A3Sheet(
        dwg_no="RC-01",
        title="ROOF PANEL LAYUP, FLASHING PROFILES & CLADDING ZONES",
        pack_label="Pack 06 — Roofing & Cladding Suppliers",
        scale_text="1:50 & 1:10",
        status="FOR ENVELOPE & CLADDING TENDER",
    )

    # 1:50 Kingspan KS1000RW Panel Layup Plan (Left)
    sh.view_title(18, 20, "Kingspan QuadCore KS1000RW Modular Layup (8 × 1000 mm Panels)", "1:50")
    tf = PlanTransform(ox=40.0, oy=120.0, denom=50)
    # 8 panels (X=0..8000, Y=0..4045)
    for pi in range(8):
        x, y, w, h = tf.rect_mm(pi * 1000, 0, (pi + 1) * 1000, Y_ROOF_OVERHANG)
        sh.rect(x, y, w, h, fill="url(#hatch-roof-rib)", stroke="#0F172A", sw=0.3)
        sh.text(tf.x(pi * 1000 + 500), tf.y(2200), f"KS-{pi+1:02d}", size=2.1, weight="bold", fill="#0F172A", anchor="middle", halo=True)
        sh.text(tf.x(pi * 1000 + 500), tf.y(1800), "1000 × 4055", size=1.55, fill="#1E293B", anchor="middle", halo=True)
    # Perimeter 220mm trims highlighted in amber
    sh.line(tf.x(0), tf.y(0), tf.x(EXT_W), tf.y(0), stroke="#D97706", sw=0.75)
    sh.line(tf.x(0), tf.y(0), tf.x(0), tf.y(Y_ROOF_OVERHANG), stroke="#D97706", sw=0.75)
    sh.line(tf.x(EXT_W), tf.y(0), tf.x(EXT_W), tf.y(Y_ROOF_OVERHANG), stroke="#D97706", sw=0.75)
    # Rear 110mm box gutter
    gx, gy, gw, gh = tf.rect_mm(0, EXT_D, EXT_W, Y_GUTTER_OUT)
    sh.rect(gx, gy, gw, gh, fill="#0F172A", stroke="#0F172A", sw=0.25)
    sh.circle(tf.x(154), tf.y(4054), 1.2, fill="#FFFFFF", stroke="#0F172A", sw=0.25)

    sh.dim_h(tf.x(0), tf.x(EXT_W), tf.y(-550), tf.y(0), tf.y(0), "8000 (8 × 1000 mm COVER WIDTH)", text_dy=2.8)
    sh.dim_v(tf.y(Y_ROOF_OVERHANG), tf.y(0), tf.x(-450), tf.x(0), tf.x(0), "4045 PLAN (4055 SLOPED)", text_dx=-1.4, font_size=1.75)
    sh.text(tf.x(4000), tf.y(4500), "110 mm BLACK BOX GUTTER (8000 mm RUN, 11 BRACKETS, Ø68 RWP REAR-LEFT)", size=1.75, weight="bold", fill="#0F172A", anchor="middle")

    # 1:10 Flashing Profiles (Top Right)
    sh.view_title(232, 20, "Folded Metal Flashing Profiles (RAL 7016, 0.7 mm Steel)", "1:10")
    # Profile F1: 220mm Front Fascia + 65mm Top Cap
    fx, fy = 248.0, 38.0
    sh.poly([(fx + 6.5, fy), (fx, fy), (fx, fy + 22.0), (fx + 1.5, fy + 22.0)], fill="none", stroke="#0F172A", sw=0.65, close=False)
    sh.dim_v(fy, fy + 22.0, fx - 4.0, fx, fx, "220", text_dx=-1.2, font_size=1.7)
    sh.dim_h(fx, fx + 6.5, fy - 3.5, fy, fy, "65", text_dy=-1.0, font_size=1.7)
    sh.text(fx + 10.0, fy + 8.0, "PROFILE F1 — FRONT FASCIA", size=1.9, weight="bold", fill="#0F172A")
    sh.text(fx + 10.0, fy + 11.2, "Length: 8024 mm (or 3× 2700 mm)", size=1.7, fill="#334155")
    sh.text(fx + 10.0, fy + 14.2, "15 mm bottom drip return", size=1.7, fill="#334155")

    # Profile F2: 220mm Raked Verge Trim (Left & Right)
    vx, vy = 248.0, 74.0
    sh.poly([(vx + 6.5, vy), (vx, vy), (vx, vy + 22.0), (vx + 1.5, vy + 22.0)], fill="none", stroke="#0F172A", sw=0.65, close=False)
    sh.dim_v(vy, vy + 22.0, vx - 4.0, vx, vx, "220", text_dx=-1.2, font_size=1.7)
    sh.dim_h(vx, vx + 6.5, vy - 3.5, vy, vy, "65", text_dy=-1.0, font_size=1.7)
    sh.text(vx + 10.0, vy + 8.0, "PROFILE F2 — RAKED VERGES (L & R)", size=1.9, weight="bold", fill="#0F172A")
    sh.text(vx + 10.0, vy + 11.2, "2× 4055 mm sloped length @ 4.0°", size=1.7, fill="#334155")
    sh.text(vx + 10.0, vy + 14.2, "Includes 2× 33×33 mm rear corners", size=1.7, fill="#334155")

    # Profile F3: 110x75mm Rear Box Gutter
    gx2, gy2 = 344.0, 74.0
    sh.poly([(gx2, gy2 + 10), (gx2, gy2 + 17.5), (gx2 + 11.0, gy2 + 17.5), (gx2 + 11.0, gy2 + 10)], fill="none", stroke="#0F172A", sw=0.65, close=False)
    sh.dim_h(gx2, gx2 + 11.0, gy2 + 21.5, gy2 + 17.5, gy2 + 17.5, "110", text_dy=2.6, font_size=1.7)
    sh.dim_v(gy2 + 10.0, gy2 + 17.5, gx2 - 3.5, gx2, gx2, "75", text_dx=-1.2, font_size=1.7)
    sh.text(gx2 + 5.5, gy2 + 6.0, "REAR BOX GUTTER", size=1.85, weight="bold", fill="#0F172A", anchor="middle")

    # Cladding Split & Surface Area Schedule Table (Bottom-Left)
    sh.table(
        18,
        142,
        [38, 60, 26, 26, 30, 76],
        ["Zone / Elevation", "Cladding / Roofing Product", "Gross m²", "Net m²", "Fire Rating", "Key Cut Lengths & Fixing Notes"],
        [
            ["Roof (4.0° Pitch)", "Kingspan QuadCore KS1000RW (120+35)", "32.44", "32.44", "LPCB / B-s1,d0", "8× 1000 × 4055 mm sloped panels (45 mm rear drip)"],
            ["Front Wall (Y=0)", "20×125 mm Vertical Western Red Cedar", "22.24", "12.43", "Timber (Garden)", "64 vertical boards (150 cut lengths), SS lost-head nails"],
            ["Rear Wall (Y=4000)", "33 mm Anthracite Trapezoidal Steel", "20.10", "20.10", "Euroclass A1", "Full-height 2512 mm sheets, RAL 7016 Plastisol"],
            ["Left Wall (X=0)", "33 mm Anthracite Trapezoidal Steel", "10.65", "10.65", "Euroclass A1", "Raked sheets 2792 → 2512 mm, fixed to horiz. battens"],
            ["Right Wall (X=8000)", "33 mm Anthracite Trapezoidal Steel", "10.65", "10.65", "Euroclass A1", "Raked sheets 2792 → 2512 mm, fixed to horiz. battens"],
            ["Trims & Corners", "0.7 mm Folded Plastisol Flashings", "—", "21.5 lm", "Euroclass A1", "8.02 m Front + 2×4.06 m Verges + 2×2.51 m Rear Corners"],
            ["Rainwater Goods", "110×75 mm Black Box Gutter + Ø68 RWP", "—", "8.00 lm", "Metal / Alum.", "2 stop ends, 11 fascia brackets, 2.43 m downpipe"],
        ],
        row_h=6.2,
        header_h=5.8,
        font_size=1.72,
        title="Roofing, Cladding & Flashing Supply Schedule (CSV: CLADDING_SCHEDULE.csv)",
        aligns=["start", "start", "end", "end", "center", "start"],
    )

    sh.note_box(
        284,
        122,
        120,
        "Supplier Tender Notes",
        [
            "• All boundary walls (Left, Right, Rear)",
            "  MUST be certified Euroclass A1 non-",
            "  combustible steel (1.0 m boundary rule).",
            "• Include breather/insect mesh strips",
            "  along base & head of 50 mm cavities.",
            "• Kingspan KS1000RW panels require",
            "  anti-condensation white internal liner",
            "  (ceiling remains completely unlined).",
            "• Supply colour-matched RAL 7016",
            "  self-drilling stitchers & fasteners.",
            "• Allow +10% wastage on cedar boards.",
        ],
        size=1.78,
        leading=2.95,
    )

    sh.scale_bar(20, 258, 50)
    sh.save(out_dir, "RC-01_Roof_Layup_Flashings_and_Cladding")

    write_csv(
        out_dir / "CLADDING_SCHEDULE.csv",
        ["Zone", "Material_Product", "Thickness_mm", "Gross_Area_m2", "Net_Area_m2", "Linear_m", "Fire_Class", "Colour_Finish", "Notes"],
        [
            ["Roof", "Kingspan QuadCore KS1000RW Trapezoidal", "120+35", 32.44, 32.44, 32.44, "B-s1,d0 / LPCB", "Anthracite Black / White Liner", "8 x 1000 x 4055mm sloped @ 4.0 deg; U=0.15"],
            ["Front Wall", "Vertical Western Red Cedar Cladding", "20", 22.24, 12.43, 99.5, "D-s2,d0 (Garden)", "Natural Cedar (#A66E38)", "64 x 125mm boards; allow +10% wastage; SS fixings"],
            ["Rear Wall", "Trapezoidal Profiled Steel Cladding", "33", 20.10, 20.10, "—", "Euroclass A1", "Anthracite Grey RAL 7016", "2512mm sheet height; boundary elevation"],
            ["Left Wall", "Trapezoidal Profiled Steel Cladding", "33", 10.65, 10.65, "—", "Euroclass A1", "Anthracite Grey RAL 7016", "Raked 2792..2512mm; boundary elevation"],
            ["Right Wall", "Trapezoidal Profiled Steel Cladding", "33", 10.65, 10.65, "—", "Euroclass A1", "Anthracite Grey RAL 7016", "Raked 2792..2512mm; boundary elevation"],
            ["Front Fascia", "Folded Metal Fascia + 65mm Top Cap", "220 deep", "—", "—", 8.02, "Euroclass A1", "Anthracite Black RAL 7016", "0.7mm Plastisol coated steel"],
            ["Left/Right Verges", "Folded Metal Raked Verge + Top Cap", "220 deep", "—", "—", 8.11, "Euroclass A1", "Anthracite Black RAL 7016", "2 x 4.055m @ 4.0 deg"],
            ["Rear Gutter & RWP", "110x75mm Box Gutter + 68mm Downpipe", "110 wide", "—", "—", 10.43, "Metal", "Matt Black", "8.0m gutter + 2.43m RWP + 11 brackets + 2 stop ends"],
        ],
    )


# ==============================================================================
# PACK 7: M&E CONTRACTORS (ELECTRICIAN, PLUMBER/G3 & GROUNDWORKS)
# ==============================================================================
def build_me_01(out_dir: Path) -> None:
    sh = A3Sheet(
        dwg_no="ME-01",
        title="ELECTRICAL, FIRE ALARM (LD2) & VENTILATION SCHEMATIC",
        pack_label="Pack 07 — M&E Contractors (Part P & Part F)",
        scale_text="1:50",
        status="FOR M&E TENDER (FUTURE-PROOFED SERVICES)",
    )

    sh.view_title(18, 22, "Electrical, BS 7671 Zones, LD2 Fire Alarms & Ventilation Plan", "1:50")
    tf = PlanTransform(ox=52.0, oy=194.0, denom=50)
    draw_unfurnished_shell_plan(sh, tf, show_boundaries=True, show_openings=True, show_wall_layers=False, show_pocket_door=True)

    # BS 7671 Section 701 Bathroom Zones inside Washroom (Shower tray zone X=269..1069 -> Zone 0/1; X=1069..1669 -> Zone 2)
    z1x, z1y, z1w, z1h = tf.rect_mm(269, 2531, 1069, 3731)
    sh.rect(z1x, z1y, z1w, z1h, fill="url(#hatch-zone1)", stroke="#1D4ED8", sw=0.28)
    sh.text(tf.x(669), tf.y(3131), "ZONE 0/1", size=1.85, weight="bold", fill="#1E3A8A", anchor="middle", halo=True)
    sh.text(tf.x(669), tf.y(2860), "(IPX4+ / SELV)", size=1.45, fill="#1E3A8A", anchor="middle", halo=True)

    z2x, z2y, z2w, z2h = tf.rect_mm(1069, 2531, 1669, 3731)
    sh.rect(z2x, z2y, z2w, z2h, fill="url(#hatch-zone2)", stroke="#0284C7", sw=0.22, dash="1.5,0.8")
    sh.text(tf.x(1369), tf.y(3131), "ZONE 2", size=1.75, weight="bold", fill="#0369A1", anchor="middle", halo=True)
    sh.text(tf.x(1369), tf.y(2860), "(600 mm)", size=1.45, fill="#0369A1", anchor="middle", halo=True)

    sh.text(tf.x(2020), tf.y(3131), "OUTSIDE", size=1.65, weight="bold", fill="#15803D", anchor="middle", halo=True)
    sh.text(tf.x(2020), tf.y(2880), "ZONES", size=1.65, weight="bold", fill="#15803D", anchor="middle", halo=True)

    # Consumer Unit (CU) on solid front-left wall (X=300..650, Y=1100) + Armoured SWA sub-main entry
    cux, cuy, cuw, cuh = tf.rect_mm(275, 1150, 440, 1550)
    sh.rect(cux, cuy, cuw, cuh, fill="#1E293B", stroke="#0F172A", sw=0.3)
    sh.text(tf.x(550), tf.y(1350), "RCBO CU (10-WAY)", size=1.8, weight="bold", fill="#0F172A", halo=True)
    sh.text(tf.x(550), tf.y(1120), "3× Spare Ways", size=1.55, fill="#475569", halo=True)
    sh.line(tf.x(350), tf.y(-600), tf.x(350), tf.y(1150), stroke="#DC2626", sw=0.5, dash="3.0,1.2")
    sh.text(tf.x(350), tf.y(-780), "SWA SUB-MAIN (10/16mm² 3-CORE, 63A CAPACITY)", size=1.7, weight="bold", fill="#DC2626", anchor="start")

    # 16A DP Isolator for 80L G3 Cylinder (X=3700, Y=3700)
    sh.rect(tf.x(3650), tf.y(3720), 120 * tf.s, 100 * tf.s, fill="#FEE2E2", stroke="#DC2626", sw=0.25)
    sh.callout(tf.x(3710), tf.y(3660), tf.x(4150), tf.y(3250), ["16 A DP Isolator + Radial", "For 80 L G3 Water Heater (3 kW)"], anchor="start", color="#DC2626", size=1.7)

    # BS 5839-6 LD2 Interlinked Fire Alarms (3x, hardwired interlink dashed red)
    alarms = [(2800, 1450, "OPTICAL SMOKE (LD2-S1)"), (3400, 2950, "HEAT ALARM (LD2-H1)"), (6400, 1450, "OPTICAL SMOKE (LD2-S2)")]
    sh.poly([(tf.x(a[0]), tf.y(a[1])) for a in alarms], fill="none", stroke="#DC2626", sw=0.26, dash="1.5,1.0", close=False)
    for ax, ay, lbl in alarms:
        sh.circle(tf.x(ax), tf.y(ay), 2.1, fill="#FEE2E2", stroke="#DC2626", sw=0.32)
        sh.text(tf.x(ax), tf.y(ay) + 0.7, "LD2", size=1.55, weight="bold", fill="#DC2626", anchor="middle")
        sh.text(tf.x(ax), tf.y(ay) + 4.0, lbl, size=1.55, weight="bold", fill="#B91C1C", anchor="middle", halo=True)

    # Part F 15 L/s Washroom Extract Fan (X=1700, Y=3731 -> 631 mm outside Zone 1!)
    sh.rect(tf.x(1625), tf.y(3980), 150 * tf.s, 250 * tf.s, fill="#DBEAFE", stroke="#1D4ED8", sw=0.28)
    sh.callout(tf.x(1700), tf.y(3860), tf.x(1100), tf.y(4580), ["15 L/s Washroom Extract Fan (X=1700, Z=2331)", "631 mm Outside Shower = BS 7671 Outside Zones"], anchor="start", color="#1D4ED8", size=1.7)

    # Capped 125mm Spare Rear-Wall Extract Sleeve (X=3900)
    sh.rect(tf.x(3837), tf.y(3980), 126 * tf.s, 250 * tf.s, fill="#E0F2FE", stroke="#0284C7", sw=0.28, dash="0.8,0.6")
    sh.callout(tf.x(3900), tf.y(3860), tf.x(4600), tf.y(4580), ["Capped Insulated Ø125 mm Rear Duct Sleeve", "(Workshop Extract / Future-Proofed — Zero Re-Coring)"], anchor="start", color="#0284C7", size=1.7)

    # Indicative Workshop Power & LED Lighting layout
    for lx in [1800, 4000, 6200]:
        for ly in [1050, 2250]:
            if lx == 1800 and ly == 2250:
                continue
            sh.circle(tf.x(lx), tf.y(ly), 1.4, fill="#FEF9C3", stroke="#CA8A04", sw=0.24)
            sh.line(tf.x(lx) - 1.0, tf.y(ly) - 1.0, tf.x(lx) + 1.0, tf.y(ly) + 1.0, stroke="#CA8A04", sw=0.18)
            sh.line(tf.x(lx) - 1.0, tf.y(ly) + 1.0, tf.x(lx) + 1.0, tf.y(ly) - 1.0, stroke="#CA8A04", sw=0.18)

    # Right Sidebar Circuit Schedule
    sh.table(
        276,
        20,
        [20, 42, 22, 44],
        ["Way", "Circuit Description", "RCBO", "Cable / Notes"],
        [
            ["1", "Main Room LED Lighting", "6 A", "1.5 mm² T&E (exposed joists)"],
            ["2", "Washroom IP65 + Fan", "6 A", "1.5 mm² + 3-pole isolator"],
            ["3", "Workshop Ring Final", "32 A", "2.5 mm² T&E (surface/dado)"],
            ["4", "80 L G3 Water Heater", "16 A", "2.5 mm² radial + DP switch"],
            ["5", "Electric Heating Radial", "20 A", "2.5 mm² (panel heaters TBC)"],
            ["6", "LD2 Interlinked Alarms", "6 A", "1.5 mm² 3-core + E (Grade D1)"],
            ["7", "External IP65 Lighting", "6 A", "1.5 mm² (front garden PIR)"],
            ["8–10", "3× SPARE WAYS", "Spare", "Future-proofed capacity"],
        ],
        row_h=5.8,
        header_h=5.6,
        font_size=1.72,
        title="Proposed RCBO Consumer Unit Schedule (BS 7671)",
        aligns=["center", "start", "center", "start"],
    )

    sh.note_box(
        276,
        84,
        128,
        "Part P & Part F Contractor Notes",
        [
            "• Sub-Main Feed: Size armoured SWA (10 mm² or 16 mm²",
            "  3-core, confirm volt-drop & earthing TT vs PME on site)",
            "  for 63 A capacity so future upgrades need no re-trenching.",
            "• Wiring Integrity: Do NOT puncture warm-side VCL or",
            "  50 mm external PIR. Run cables in surface/dado trunking",
            "  or clipped neatly to exposed ceiling joists.",
            "• BS 7671 Section 701: All bathroom circuits 30 mA RCBO",
            "  protected; IPX4 min in Zones 1 & 2; no 230 V sockets.",
            "• Part F Extract: 15 L/s overrun timer fan (15 min) +",
            "  10 mm undercut on 838 mm washroom pocket door.",
            "• Certification: Issue EIC & Part P Building Control",
            "  notification via NICEIC / NAPIT on completion.",
        ],
        size=1.78,
        leading=2.9,
    )

    sh.scale_bar(20, 258, 50)
    sh.save(out_dir, "ME-01_Electrical_Fire_and_Ventilation")


def build_me_02(out_dir: Path) -> None:
    sh = A3Sheet(
        dwg_no="ME-02",
        title="PLUMBING, PART G3 HOT WATER & FOUL / SURFACE DRAINAGE",
        pack_label="Pack 07 — M&E Contractors (Plumber / G3 & Groundworks)",
        scale_text="1:50 & 1:200",
        status="FOR M&E & DRAINAGE TENDER",
    )

    sh.view_title(18, 22, "Plumbing, G3 Hot Water & Foul Drainage Plan", "1:50")
    tf = PlanTransform(ox=52.0, oy=194.0, denom=50)
    draw_unfurnished_shell_plan(sh, tf, show_boundaries=True, show_openings=True, show_wall_layers=False, show_pocket_door=True)

    # 80L Horizontal Unvented G3 Cylinder bolted to rear wall (X=2580..3646, Y=3456..3731, Z=1880..2386)
    cx, cy, cw, ch = tf.rect_mm(2580, 3456, 3646, 3731)
    sh.rect(cx, cy, cw, ch, fill="#FEF3C7", stroke="#B45309", sw=0.35)
    sh.text(tf.x(3113), tf.y(3593), "80L G3 CYL", size=1.6, weight="bold", fill="#92400E", anchor="middle")
    sh.callout(tf.x(3113), tf.y(3456), tf.x(3750), tf.y(2720), ["80 L Horizontal Unvented G3 Cylinder", "Rear Wall Bolted (Z=1880..2386, 3 kW)", "+ Visible Tundish & 8 L Vessel Below"], anchor="start", color="#92400E", size=1.7)

    # 22mm Copper D2 safe discharge exiting rear wall at X=3580 -> Y=4050, Z=+140mm
    sh.line(tf.x(3580), tf.y(3590), tf.x(3580), tf.y(4120), stroke="#C2410C", sw=0.45)
    sh.callout(tf.x(3580), tf.y(4120), tf.x(4150), tf.y(4560), ["22 mm Copper D2 G3 Discharge", "Exits Rear Wall → Turned Down @ Z=+140 mm"], anchor="start", color="#C2410C", size=1.7)

    # Cold Main Entry (MDPE 25mm blue) & Short <2m Hot/Cold feeds punching X=2511 into washroom
    sh.poly([(tf.x(2750), tf.y(-1150)), (tf.x(2750), tf.y(3550)), (tf.x(1300), tf.y(3550))], fill="none", stroke="#2563EB", sw=0.38, close=False)
    sh.text(tf.x(2750), tf.y(-1320), "25 mm MDPE COLD MAIN (≥750 mm COVER, STOP COCK)", size=1.65, weight="bold", fill="#1D4ED8", anchor="start")
    # Hot water short branch (red)
    sh.poly([(tf.x(2650), tf.y(3500)), (tf.x(2250), tf.y(3500)), (tf.x(550), tf.y(3300))], fill="none", stroke="#DC2626", sw=0.35, dash="1.8,0.8", close=False)

    # Foul Drainage (110 mm Brown) from back-left washroom + capped spare rear waste stub (X=2511..3500)
    sh.poly([(tf.x(3150), tf.y(3520)), (tf.x(2100), tf.y(3520)), (tf.x(1300), tf.y(3520)), (tf.x(600), tf.y(3520)), (tf.x(-450), tf.y(3520)), (tf.x(-450), tf.y(-400))], fill="none", stroke="#78350F", sw=0.55, close=False)
    sh.circle(tf.x(-450), tf.y(3520), 2.1, fill="#FEF3C7", stroke="#78350F", sw=0.32)
    sh.text(tf.x(-450), tf.y(3520) + 0.65, "IC", size=1.55, weight="bold", fill="#78350F", anchor="middle")
    sh.callout(tf.x(3150), tf.y(3520), tf.x(3750), tf.y(2050), ["Capped 40/110 mm Spare Rear Waste Stub", "(Workshop Utility Sink / Future-Proofed —", "Accessible Without Lifting Egger Subfloor)"], anchor="start", color="#78350F", size=1.7)
    sh.text(tf.x(-450), tf.y(-600), "Ø110 mm FOUL DRAIN TO EXISTING SEWER (FALL ≥1:40, TBC)", size=1.65, weight="bold", fill="#78350F", anchor="start")

    # Right Upper: 1:200 Surface Water BRE 365 Soakaway Schematic
    sh.view_title(276, 22, "Part H3 Rainwater Soakaway Schematic", "1:200")
    ts = PlanTransform(ox=306.0, oy=78.0, denom=200)
    # Boundaries & outbuilding
    sh.poly([(ts.x(-1000), ts.y(-9000)), (ts.x(-1000), ts.y(5000)), (ts.x(9000), ts.y(5000)), (ts.x(9000), ts.y(-9000))], fill="none", stroke="#DC2626", sw=0.25, dash="3.0,1.2", close=False)
    x, y, w, h = ts.rect_mm(0, 0, EXT_W, EXT_D)
    sh.rect(x, y, w, h, fill="#E2E8F0", stroke="#0F172A", sw=0.3)
    sh.text(ts.x(4000), ts.y(2000), "OUTBUILDING (32.36 m² ROOF)", size=1.7, weight="bold", fill="#0F172A", anchor="middle")
    # Downpipe -> Silt Trap -> Soakaway >= 5.0m
    sh.poly([(ts.x(150), ts.y(4055)), (ts.x(-500), ts.y(4055)), (ts.x(-500), ts.y(-6000)), (ts.x(1500), ts.y(-6000))], fill="none", stroke="#0284C7", sw=0.35, close=False)
    sh.circle(ts.x(-500), ts.y(0), 1.3, fill="#FFFFFF", stroke="#0284C7", sw=0.25)
    sh.text(ts.x(-1800), ts.y(0), "SILT TRAP", size=1.45, weight="bold", fill="#0369A1", anchor="end")
    skx, sky, skw, skh = ts.rect_mm(1500, -7000, 3500, -5200)
    sh.rect(skx, sky, skw, skh, fill="#DBEAFE", stroke="#1D4ED8", sw=0.3)
    sh.text(ts.x(2500), ts.y(-5950), "BRE 365", size=1.45, weight="bold", fill="#1E3A8A", anchor="middle")
    sh.text(ts.x(2500), ts.y(-6550), "SOAKAWAY", size=1.4, weight="bold", fill="#1E3A8A", anchor="middle")
    sh.dim_v(ts.y(0), ts.y(-5200), ts.x(5600), ts.x(3500), ts.x(3500), "≥ 5000 mm", text_dx=2.4, color="#1D4ED8", font_size=1.7)

    sh.note_box(
        276,
        132,
        128,
        "Plumbing, G3 & Drainage Tender Notes",
        [
            "• G3 Unvented Cylinder: Install by G3-qualified engineer;",
            "  supply pressure-reducing valve (3 bar), 8 L expansion",
            "  vessel, visible tundish & 22 mm copper D2 discharge.",
            "• Frost Protection: All under-floor pipework (in 50 mm",
            "  air gap) to be 25 mm Armaflex lagged + trace heated",
            "  or routed within heated insulated floor zone.",
            "• Foul Drainage: 110 mm underground uPVC (BS EN 1401)",
            "  min fall 1:40, pea-shingle bed, rodding IC at corner;",
            "  connect to existing domestic foul manhole (TBC).",
            "• Rainwater Soakaway (Part H3): Drained roof 32.36 m²",
            "  (> 25 m² trigger) — perform BRE 365 percolation test",
            "  and site crate soakaway ≥ 5.0 m clear of all buildings.",
        ],
        size=1.76,
        leading=2.9,
    )

    sh.scale_bar(20, 258, 50)
    sh.scale_bar(92, 258, 200)
    sh.save(out_dir, "ME-02_Plumbing_G3_and_Drainage")


# ==============================================================================
# PACK 8: SAP / ENERGY ASSESSOR
# ==============================================================================
def build_en_01(out_dir: Path) -> None:
    sh = A3Sheet(
        dwg_no="EN-01",
        title="THERMAL ENVELOPE & AIRTIGHTNESS CONTINUITY (SAP DOSSIER)",
        pack_label="Pack 08 — SAP / Energy Assessor (Part L Readiness)",
        scale_text="1:50",
        status="THERMAL FABRIC DOSSIER (FUTURE SAP / PART L)",
    )

    # Top-Left: 1:50 Thermal & Airtightness Cross Section
    sh.view_title(18, 20, "Thermal Boundary (Red) & VCL Airtightness Line (Blue)", "1:50")
    ea = ElevTransform(ox=40.0, oy=108.0, denom=50, span_h=EXT_D)
    sh.line(ea.x(-400), ea.y(0), ea.x(4600), ea.y(0), stroke="#475569", sw=0.3)

    # Schematic shell outline
    sh.rect(ea.x(STR_Y0), ea.y(Z_FFL), (STR_Y1 - STR_Y0) * ea.s, (Z_FFL - Z_PEST_T) * ea.s, fill="#F8FAFC", stroke="#94A3B8", sw=0.22)
    sh.poly(
        [(ea.x(0), ea.y(Z_PEST_T)), (ea.x(EXT_D), ea.y(Z_PEST_T)), (ea.x(EXT_D), ea.y(z_roof_top(EXT_D))), (ea.x(0), ea.y(z_roof_top(0)))],
        fill="none",
        stroke="#64748B",
        sw=0.25,
    )

    # Continuous RED THERMAL ENVELOPE loop (50mm floor PIR + 100 Rockwool + 50mm continuous external wall PIR + 120mm KS1000RW)
    thermal_loop = [
        (ea.x(95), ea.y(180)),
        (ea.x(95), ea.y(z_joist_top(95) + 60)),
        (ea.x(3892), ea.y(z_joist_top(3892) + 60)),
        (ea.x(3892), ea.y(180)),
    ]
    sh.poly(thermal_loop, fill="none", stroke="#DC2626", sw=1.15, close=True)

    # Continuous BLUE VCL AIRTIGHTNESS loop (inner warm side of studs + Egger Protect taped joints + Kingspan steel liner)
    vcl_loop = [
        (ea.x(238), ea.y(Z_FFL)),
        (ea.x(238), ea.y(z_joist_top(238))),
        (ea.x(3749), ea.y(z_joist_top(3749))),
        (ea.x(3749), ea.y(Z_FFL)),
    ]
    sh.poly(vcl_loop, fill="none", stroke="#0284C7", sw=0.85, dash="3.0,1.2", close=True)

    # Callouts on section
    sh.callout(ea.x(2000), ea.y(z_joist_top(2000) + 60), ea.x(4200), ea.y(3120), ["ROOF: 120 mm Kingspan KS1000RW (U=0.15)", "+ 100 mm Rockwool → Est. U = 0.11 W/m²K"], anchor="start", color="#DC2626", size=1.7)
    sh.callout(ea.x(3892), ea.y(1400), ea.x(4200), ea.y(1900), ["WALLS: 50 mm Continuous External PIR (R=2.25)", "+ 100 mm Rockwool → Est. U = 0.20 W/m²K", "(Zero Steel Stud Cold-Bridging — Low Ψ-Value)"], anchor="start", color="#DC2626", size=1.7)
    sh.callout(ea.x(2000), ea.y(180), ea.x(4200), ea.y(700), ["FLOOR: 50 mm PIR + 100 mm Rockwool + 3 mm", "Wind-Tight Pest Sheet → Est. U = 0.19 W/m²K"], anchor="start", color="#DC2626", size=1.7)
    sh.callout(ea.x(238), ea.y(1550), ea.x(1200), ea.y(1550), ["Continuous Warm-Side VCL", "(Taped Laps & Perimeter Seals)"], anchor="start", color="#0284C7", size=1.7)

    # Bottom-Left: Full SAP Input Table
    sh.table(
        18,
        128,
        [34, 24, 24, 90, 26, 28, 30],
        ["SAP Element", "Orientation", "Net Area", "Material Layer Stack & λ-Values", "U-Value", "Target L1", "Status"],
        [
            ["Roof (4.0°)", "Upward", "32.44 m²", "120 mm QuadCore (0.018) + 100 mm Rockwool (0.038)", "0.11*", "≤ 0.16", "PASS"],
            ["Front Wall", "TBC (Front)", "12.43 m²", "50 PIR (0.022) + 12 OSB + 100 RW + VCL + 18 OSB", "0.20", "≤ 0.26", "PASS"],
            ["Rear Wall", "TBC (Rear)", "20.10 m²", "50 PIR (0.022) + 12 OSB + 100 RW + VCL + 18 OSB", "0.20", "≤ 0.26", "PASS"],
            ["Left Wall", "TBC (Left)", "10.65 m²", "50 PIR (0.022) + 12 OSB + 100 RW + VCL + 18 OSB", "0.20", "≤ 0.26", "PASS"],
            ["Right Wall", "TBC (Right)", "10.65 m²", "50 PIR (0.022) + 12 OSB + 100 RW + VCL + 18 OSB", "0.20", "≤ 0.26", "PASS"],
            ["Susp. Floor", "Exposed", "25.93 m²", "22 Egger + 50 PIR (0.022) + 100 RW (0.038) + 3mm", "0.19", "≤ 0.18-22", "PASS"],
            ["French Door", "TBC (Front)", "4.20 m²", "Thermally broken alum., Low-E Argon, g ≈ 0.50 TBC", "1.20", "≤ 1.40", "PASS"],
            ["Windows (5×)", "TBC (Front)", "5.61 m²", "2× Tall (3.81 m²) + 3× Clerestory (1.80 m²), PAS 24", "1.20", "≤ 1.40", "PASS"],
        ],
        row_h=6.0,
        header_h=5.8,
        font_size=1.7,
        title="SAP / Part L Thermal Element Input Schedule (CSV: THERMAL_ELEMENTS_SAP.csv)",
        aligns=["start", "center", "end", "start", "center", "center", "center"],
    )

    sh.note_box(
        282,
        20,
        122,
        "SAP Assessor Dossier Notes",
        [
            "• Heated Floor Area (TFA): 25.93 m²",
            "• Heated Volume (Internal): ~61.4 m³",
            "  (Avg internal ceiling height 2.368 m).",
            "• Total Glazed SO Area: 9.81 m² (37.8%",
            "  of floor area — verify Part O solar",
            "  gains once True North is confirmed).",
            "• Thermal Bridging (Ψ-Values): Continuous",
            "  50 mm external PIR wrap + 50 mm floor",
            "  PIR eliminates repeating steel-stud",
            "  thermal bridges (key LGSF advantage).",
            "• Hot Water: 80 L insulated electric G3",
            "  cylinder (standing loss ≤ 1.1 kWh/day).",
            "• Ventilation: Natural + intermittent",
            "  extract (15 L/s washroom + trickle vents).",
            "• Photographic Evidence: Retain dated",
            "  BREL photos of PIR/Rockwool/VCL during",
            "  build so future SAP needs zero opening-up.",
        ],
        size=1.78,
        leading=2.92,
    )

    sh.scale_bar(20, 258, 50)
    sh.save(out_dir, "EN-01_Thermal_Envelope_and_Airtightness")

    write_csv(
        out_dir / "THERMAL_ELEMENTS_SAP.csv",
        ["Element", "Orientation", "Net_Area_m2", "Thickness_mm", "Primary_Insulation", "Thermal_Conductivity_WmK", "Est_U_Value_Wm2K", "PartL_Target_Wm2K", "g_Value_or_Notes"],
        [
            ["Roof (4.0 deg)", "Upward", 32.44, 261, "120mm Kingspan QuadCore + 100mm Rockwool", "0.018 / 0.038", 0.11, 0.16, "Kingspan KS1000RW panel alone U=0.15"],
            ["Front Wall (Cedar)", "TBC (Front)", 12.43, 256, "50mm Continuous Ext PIR + 100mm Rockwool", "0.022 / 0.038", 0.20, 0.26, "Zero steel stud cold-bridge"],
            ["Rear Wall (Steel)", "TBC (Rear)", 20.10, 269, "50mm Continuous Ext PIR + 100mm Rockwool", "0.022 / 0.038", 0.20, 0.26, "Euroclass A1 exterior cladding"],
            ["Left Wall (Steel)", "TBC (Left)", 10.65, 269, "50mm Continuous Ext PIR + 100mm Rockwool", "0.022 / 0.038", 0.20, 0.26, "Raked 4.0 deg"],
            ["Right Wall (Steel)", "TBC (Right)", 10.65, 269, "50mm Continuous Ext PIR + 100mm Rockwool", "0.022 / 0.038", 0.20, 0.26, "Raked 4.0 deg"],
            ["Suspended Floor", "Exposed (50mm gap)", 25.93, 181, "50mm Rigid PIR + 100mm Rockwool", "0.022 / 0.038", 0.19, 0.20, "3mm wind-tight recycled-plastic pest sheet"],
            ["Central French Door (D1)", "TBC (Front)", 4.20, 70, "Low-E Argon Double Glazed", "—", 1.20, 1.40, "g-value ~0.50 TBC manufacturer cert"],
            ["Front Tall Windows (W1, W2)", "TBC (Front)", 3.81, 70, "Low-E Argon Double Glazed", "—", 1.20, 1.40, "g-value ~0.50 TBC manufacturer cert"],
            ["Clerestory Windows (C1-C3)", "TBC (Front)", 1.80, 62, "Low-E Argon Double Glazed", "—", 1.20, 1.40, "g-value ~0.50 TBC manufacturer cert"],
        ],
    )


# ==============================================================================
# PACK 9: QUANTITY SURVEYOR / BUILDERS' MERCHANT
# ==============================================================================
def build_qs_01(out_dir: Path) -> None:
    sh = A3Sheet(
        dwg_no="QS-01",
        title="INTERNAL 18 mm OSB3 PANEL LAYOUT & MATERIAL TAKE-OFF",
        pack_label="Pack 09 — Quantity Surveyor / Builders' Merchant",
        scale_text="1:50",
        status="FOR COST ESTIMATION & MATERIAL TAKE-OFF",
    )

    def sheet_spans(a0: float, a1: float, w: float = 1220.0) -> list[tuple[float, float]]:
        res = []
        cur = a0
        while cur < a1 - 0.1:
            nxt = min(cur + w, a1)
            res.append((cur, nxt))
            cur = nxt
        return res

    # Front Internal Wall OSB3 (X=251..7749 -> 7498 mm, 7 vertical columns)
    sh.view_title(18, 18, "Internal 18 mm OSB3 Vertical Sheet Layout (1220 mm Module, Zero-Gap Butt Joints)", "1:50")
    ef = ElevTransform(ox=22.0, oy=88.0, denom=50, span_h=EXT_W)
    zf_osb = z_joist_bot(247.0)
    sh.text(22, 30.5, "FRONT INTERNAL WALL (7 VERTICAL SHEET COLUMNS — CUT AROUND 6 OPENINGS)", size=1.85, weight="bold", fill="#334155")
    for idx, (sx0, sx1) in enumerate(sheet_spans(251, 7749), start=1):
        rx, ry, rw, rh = ef.rect_mm(sx0, Z_FFL, sx1, zf_osb)
        sh.rect(rx, ry, rw, rh, fill="url(#hatch-osb)", stroke="#0F172A", sw=0.35)
        sh.text(ef.x((sx0 + sx1) / 2), ef.y(2650), f"F{idx}", size=1.6, weight="bold", fill="#0F172A", anchor="middle", halo=True)
    # Punch front openings white
    for _, _, ox0, ox1, oz0, oz1 in FRONT_OPENINGS:
        rx, ry, rw, rh = ef.rect_mm(ox0, oz0, ox1, oz1)
        sh.rect(rx, ry, rw, rh, fill="#FFFFFF", stroke="#0F172A", sw=0.28)
    # Skirting band
    rx, ry, rw, rh = ef.rect_mm(251, Z_FFL, 3000, 376)
    sh.rect(rx, ry, rw, rh, fill="#FDE68A", stroke="#92400E", sw=0.18, opacity=0.7)
    rx, ry, rw, rh = ef.rect_mm(5000, Z_FFL, 7749, 376)
    sh.rect(rx, ry, rw, rh, fill="#FDE68A", stroke="#92400E", sw=0.18, opacity=0.7)

    # Rear Internal Wall OSB3 (7 vertical columns, full height)
    er = ElevTransform(ox=22.0, oy=152.0, denom=50, span_h=EXT_W)
    zr_osb = z_joist_bot(3740.0)
    sh.text(22, 97, "REAR INTERNAL WALL (7 VERTICAL SHEET COLUMNS — FULL HEIGHT, 1220 × 2246 mm)", size=1.85, weight="bold", fill="#334155")
    for idx, (sx0, sx1) in enumerate(sheet_spans(251, 7749), start=1):
        rx, ry, rw, rh = er.rect_mm(sx0, Z_FFL, sx1, zr_osb)
        sh.rect(rx, ry, rw, rh, fill="url(#hatch-osb)", stroke="#0F172A", sw=0.35)
        lbl = f"R{idx} ({int(sx1-sx0)})" if (sx1 - sx0) > 400 else f"R{idx}"
        sh.text(er.x((sx0 + sx1) / 2), er.y(1400), lbl, size=1.55, weight="bold", fill="#0F172A", anchor="middle", halo=True)

    # Left & Right Raked Internal Walls (3 columns each)
    for title, ox_s, flip_s in [("LEFT INTERNAL WALL (3 RAKED SHEETS)", 196.0, True), ("RIGHT INTERNAL WALL (3 RAKED SHEETS)", 286.0, False)]:
        sh.text(ox_s - 2, 31, title, size=1.8, weight="bold", fill="#334155")
        es = ElevTransform(ox_s, 86.0, denom=50, flip_h=flip_s, span_h=EXT_D)
        for idx, (sy0, sy1) in enumerate(sheet_spans(INT_Y0, INT_Y1), start=1):
            sh.poly(
                [(es.x(sy0), es.y(Z_FFL)), (es.x(sy1), es.y(Z_FFL)), (es.x(sy1), es.y(z_joist_bot(sy1))), (es.x(sy0), es.y(z_joist_bot(sy0)))],
                fill="url(#hatch-osb)",
                stroke="#0F172A",
                sw=0.35,
            )
            sh.text(es.x((sy0 + sy1) / 2), es.y(1350), f"S{idx}", size=1.7, weight="bold", fill="#0F172A", anchor="middle", halo=True)

    # Washroom Partition OSB3 (2 sides × Front + 2 sides × Right = 10 panels)
    sh.text(196, 97, "WASHROOM PARTITIONS (BOTH FACES — 10 PANELS, 838 DOOR)", size=1.8, weight="bold", fill="#334155")
    ew = ElevTransform(ox=196.0, oy=152.0, denom=50, span_h=2242.0)
    z_p1 = z_joist_bot(2460.0)
    for idx, (h0, h1) in enumerate(sheet_spans(0, 2242), start=1):
        rx, ry, rw, rh = ew.rect_mm(h0, Z_FFL, h1, z_p1)
        sh.rect(rx, ry, rw, rh, fill="url(#hatch-osb)", stroke="#0F172A", sw=0.35)
    # Punch 838mm doorway
    rx, ry, rw, rh = ew.rect_mm(1262, Z_FFL, 2100, Z_FFL + 1981)
    sh.rect(rx, ry, rw, rh, fill="#FFFFFF", stroke="#0F172A", sw=0.28)
    sh.text(ew.x(1681), ew.y(1150), "838", size=1.7, weight="bold", fill="#0F172A", anchor="middle")
    # Right return
    ew2 = ElevTransform(ox=260.0, oy=152.0, denom=50, span_h=1324.0)
    for idx, (h0, h1) in enumerate(sheet_spans(0, 1324), start=1):
        sh.poly(
            [(ew2.x(h0), ew2.y(Z_FFL)), (ew2.x(h1), ew2.y(Z_FFL)), (ew2.x(h1), ew2.y(z_joist_bot(2407 + h1))), (ew2.x(h0), ew2.y(z_joist_bot(2407 + h0)))],
            fill="url(#hatch-osb)",
            stroke="#0F172A",
            sw=0.35,
        )

    # Bill of Quantities Summary Table (Bottom-Left)
    sh.table(
        18,
        164,
        [52, 74, 28, 32, 68],
        ["Element / Material", "Specification", "Net Qty", "Order (+10%)", "Procurement Unit / Note"],
        [
            ["Ground Screws", "Ø76×1400mm Galv. Helical + Ø140 Flange", "15 No.", "15 No.", "5 × 3 grid (length TBC soil test)"],
            ["Pest-Barrier Sheet", "3 mm Solid Black Recycled Plastic", "32.0 m²", "35.2 m²", "12× 2440×1220 sheets under chassis"],
            ["100 mm Rockwool", "Flexi-Slab 0.038 W/mK (Floor/Wall/Roof)", "112.0 m²", "123.2 m²", "Floor 26.5 + Walls 57.0 + Roof 28.5 m²"],
            ["50 mm Rigid PIR", "Celotex / Kingspan Foil-Faced (R=2.25)", "80.6 m²", "88.7 m²", "31× 2400×1200 boards (Floor+Ext. Walls)"],
            ["22 mm Egger Protect", "P5 T&G Structural Subfloor (2400×600)", "28.7 m²", "31.6 m²", "22× boards (28 cut pieces staggered)"],
            ["12 mm Ext. OSB3", "Structural Sheathing (2440×1220)", "51.2 m²", "56.3 m²", "19× full 8×4 sheets"],
            ["18 mm Int. OSB3", "Internal Wall & Partition Lining (2440×1220)", "59.8 m²", "65.8 m²", "23× full 8×4 sheets (ceiling unlined)"],
            ["25×50 Timber Battens", "Treated C16 Counter + Cladding Battens", "262 lm", "288 lm", "54 vertical + 35 horizontal runs"],
            ["18×145 mm Skirting", "Plywood Skirting (Z=231..376 mm)", "26.4 lm", "29.0 lm", "Main room + washroom both sides"],
            ["VCL Membrane", "500-gauge Polythene + Foil Tape", "54.0 m²", "62.0 m²", "Continuous warm side of external studs"],
        ],
        row_h=5.2,
        header_h=5.4,
        font_size=1.7,
        title="Summary Bill of Quantities — Full CSV: drawings/09-quantities-tendering/BILL_OF_QUANTITIES.csv",
        aligns=["start", "start", "end", "end", "start"],
    )

    sh.note_box(
        304,
        98,
        100,
        "QS Take-Off Notes",
        [
            "• All quantities derived directly",
            "  from the 3D BIM model geometry.",
            "• +10% cutting/wastage allowance",
            "  included in Order column.",
            "• Excludes LGSF steel tonnage",
            "  (quote from Pack 03 CSV),",
            "  glazing (Pack 05), cladding &",
            "  Kingspan roof (Pack 06), and",
            "  M&E / soakaway (Pack 07).",
            "• Ceiling completely unlined.",
        ],
        size=1.78,
        leading=2.95,
    )

    sh.scale_bar(20, 258, 50)
    sh.save(out_dir, "QS-01_OSB3_Panel_Layout_and_Takeoff")

    write_csv(
        out_dir / "BILL_OF_QUANTITIES.csv",
        ["Category", "Item_Description", "Unit", "Net_Quantity", "Wastage_Pct", "Order_Quantity", "Pack_Ref", "Notes"],
        [
            ["Foundations", "Galvanised Steel Ground Screws (5x3 grid, length TBC)", "No.", 15, 0, 15, "Pack 04 (FD-01)", "Include Ø140 flange brackets & bolts"],
            ["Substructure", "3mm Recycled-Plastic Pest-Barrier Sheet (8000x4000)", "m2", 32.0, 10, 35.2, "Pack 02 (BC-03)", "12 x 2440x1220 sheets"],
            ["Frame", "106mm LGSF Complete Steel Frame Kit (Floor/Walls/Roof/Washroom)", "Kit", 1, 0, 1, "Pack 03 (ST-01..04)", "See LGSF_OPENINGS_AND_MEMBERS.csv"],
            ["Insulation", "100mm Rockwool Flexi-Slab (0.038 W/mK) — Floor/Walls/Roof", "m2", 112.0, 10, 123.2, "Pack 08 (EN-01)", "Floor 26.5 + Walls 57.0 + Roof 28.5 m2"],
            ["Insulation", "50mm Rigid Foil-Faced PIR (R=2.25) — Floor & Continuous Wall Wrap", "m2", 80.6, 10, 88.7, "Pack 08 (EN-01)", "31 x 2400x1200 boards"],
            ["Subfloor", "22mm Egger Protect P5 T&G Structural Flooring (2400x600)", "m2", 28.7, 10, 31.6, "Pack 02 (BC-03)", "22 full boards + D4 adhesive"],
            ["Sheathing", "12mm External Structural OSB3 (2440x1220)", "m2", 51.2, 10, 56.3, "Pack 02 (BC-03)", "19 full 8x4 sheets"],
            ["Battens", "25x50mm Treated Timber Counter & Cladding Battens (C16)", "lm", 262.0, 10, 288.2, "Pack 02 (BC-03)", "54 vertical + 35 horizontal runs"],
            ["Cladding", "20x125mm Vertical Western Red Cedar Cladding (Front)", "m2", 12.43, 15, 14.3, "Pack 06 (RC-01)", "64 boards + stainless lost-head nails"],
            ["Cladding", "33mm Euroclass A1 Anthracite Trapezoidal Steel (3 Boundary Walls)", "m2", 41.40, 10, 45.5, "Pack 06 (RC-01)", "Rear 20.10 + Left 10.65 + Right 10.65 m2"],
            ["Roofing", "120mm Kingspan QuadCore KS1000RW Panels (8 x 1000 x 4055mm)", "m2", 32.44, 0, 32.44, "Pack 06 (RC-01)", "Exact factory cut lengths @ 4.0 deg"],
            ["Roof Trims", "220mm Folded Anthracite Fascia, Verges & Rear Corners", "lm", 21.5, 5, 22.6, "Pack 06 (RC-01)", "Front 8.02m + 2x4.06m Verges + Corners"],
            ["Drainage", "110x75mm Black Box Gutter + Ø68mm RWP + Brackets + BRE 365 Soakaway", "Lot", 1, 0, 1, "Pack 06 & 07", "8.0m gutter + soakaway crates (~1.2 m3)"],
            ["Glazing", "PAS 24 Anthracite French Door (1), Egress Windows (2), Clerestory (3)", "No.", 6, 0, 6, "Pack 05 (GL-01)", "See GLAZING_SCHEDULE.csv"],
            ["Membrane", "Warm-Side Vapour Control Layer (VCL) + Butyl/Foil Tapes", "m2", 54.0, 15, 62.1, "Pack 08 (EN-01)", "Continuous across external wall warm face"],
            ["Internal Lining", "18mm Structural OSB3 Wall & Partition Sheets (2440x1220)", "m2", 59.8, 10, 65.8, "Pack 09 (QS-01)", "23 full sheets; zero-gap butt joints; ceiling unlined"],
            ["Joinery", "838x1981mm Steel Pocket Door Cassette Kit + Flush Door Leaf", "No.", 1, 0, 1, "Pack 03 (ST-04)", "Part M4(1) width + 10mm Part F undercut"],
            ["Joinery", "18x145mm Plywood Skirting (Main Room + Washroom)", "lm", 26.4, 10, 29.0, "Pack 09 (QS-01)", "50mm clear below front window sills"],
            ["M&E / Hot Water", "80L Horizontal G3 Unvented Cylinder + Safety Group + Part P/F First Fix", "Lot", 1, 0, 1, "Pack 07 (ME-01/02)", "Includes LD2 alarms, 15 L/s fan & SWA feed"],
        ],
    )


# ==============================================================================
# PACK 10: NEIGHBOURS, CONVEYANCER, LENDER & INSURER
# ==============================================================================
def build_nc_01(out_dir: Path) -> None:
    sh = A3Sheet(
        dwg_no="NC-01",
        title="NEIGHBOUR CONSULTATION & PROPERTY RECORD SUMMARY",
        pack_label="Pack 10 — Neighbours, Conveyancer, Lender & Insurer",
        scale_text="1:200 & 1:100",
        status="FOR INFORMATION & PROPERTY RECORD",
    )

    # Left Upper: 1:200 Boundary Clearance Plan
    sh.view_title(18, 20, "Clear Boundary Setback Summary (Zero Encroachment)", "1:200")
    tf = PlanTransform(ox=48.0, oy=96.0, denom=200)
    px, py, pw, ph = tf.rect_mm(-1000, -3000, 9000, 5000)
    sh.rect(px, py, pw, ph, fill="#F7FAF5", stroke="#DC2626", sw=0.4)
    # Outbuilding
    bx, by, bw, bh = tf.rect_mm(0, 0, EXT_W, EXT_D)
    sh.rect(bx, by, bw, bh, fill="#C48850", stroke="#0F172A", sw=0.35, opacity=0.35)
    gx, gy, gw, gh = tf.rect_mm(0, EXT_D, EXT_W, Y_GUTTER_OUT)
    sh.rect(gx, gy, gw, gh, fill="#1E293B", stroke="#0F172A", sw=0.2)
    sh.text(tf.x(4000), tf.y(2200), "DETACHED GARDEN WORKSHOP & GYM", size=2.1, weight="bold", fill="#0F172A", anchor="middle")
    sh.text(tf.x(4000), tf.y(1400), "8.0 m × 4.0 m  |  100% Within Applicant's Plot", size=1.75, fill="#334155", anchor="middle")
    sh.dim_h(tf.x(-1000), tf.x(0), tf.y(-1100), tf.y(0), tf.y(0), "1.00 m", text_dy=2.8, color="#15803D", font_size=1.8)
    sh.dim_h(tf.x(0), tf.x(8000), tf.y(-1100), tf.y(0), tf.y(0), "8.00 m", text_dy=2.8, font_size=1.8)
    sh.dim_h(tf.x(8000), tf.x(9000), tf.y(-1100), tf.y(0), tf.y(0), "1.00 m", text_dy=2.8, color="#15803D", font_size=1.8)
    sh.dim_v(tf.y(5000), tf.y(4110), tf.x(-2100), tf.x(0), tf.x(0), "0.89 m GUTTER", text_dx=-1.4, color="#15803D", font_size=1.7)
    sh.dim_v(tf.y(5000), tf.y(4000), tf.x(9800), tf.x(8000), tf.x(8000), "1.00 m WALL", text_dx=2.5, color="#15803D", font_size=1.7)
    sh.text(tf.x(4000), tf.y(5450), "REAR BOUNDARY — ZERO OVERHANG OR RAINWATER RUN-OFF", size=1.75, weight="bold", fill="#15803D", anchor="middle")

    # Left Lower: 1:100 Garden Front & Side Height Profile
    sh.view_title(18, 126, "Low-Profile Height & Finish Summary", "1:100")
    # Front elevation (1:100)
    from generate_packs_1_to_3 import _draw_front_elevation_100, _draw_side_elevation_100
    _draw_front_elevation_100(sh, ox=34.0, oy=190.0, denom=100, show_dims=True)
    sh.text(74, 206, "FRONT (GARDEN) ELEVATION — WESTERN RED CEDAR (ALL WINDOWS FACE OWN GARDEN)", size=1.7, weight="bold", fill="#334155", anchor="middle")

    _draw_side_elevation_100(sh, ox=168.0, oy=190.0, side="right", denom=100)
    sh.text(192, 206, "SIDE PROFILE — TAPERS TO 2.72 m AT REAR", size=1.7, weight="bold", fill="#334155", anchor="middle")

    # Right Column: Neighbour Reassurances & Conveyancing Certificate Pack
    sh.note_box(
        244,
        20,
        160,
        "Key Reassurances for Adjoining Neighbours",
        [
            "1. Zero Boundary Encroachment: Walls sit a full 1.00 m (1000 mm) inside Left, Right,",
            "   and Rear boundaries. Even the rear rainwater gutter stays 0.89 m (890 mm) clear.",
            "2. Modest Height & Daylight Friendly: Roof slopes away from the garden from 3.00 m",
            "   at the front down to just 2.72 m at the rear boundary — minimising overshadowing.",
            "3. Complete Privacy: ZERO windows or doors on the Left, Right, or Rear elevations.",
            "   All glazing faces strictly into the applicant's own garden.",
            "4. Non-Combustible Fire-Safe Boundaries: All three boundary-facing walls are clad",
            "   in Euroclass A1 non-combustible Anthracite Grey steel.",
            "5. Clean, Quiet & Root-Friendly Construction: Installed on 15 screw piles (no noisy",
            "   deep concrete trench excavation or damage to shared boundary tree roots).",
            "6. Controlled Surface Water: All roof rainwater drains into an on-site soakaway",
            "   ≥ 5.0 m away — zero run-off towards neighbouring gardens.",
        ],
        size=1.82,
        leading=3.05,
        fill="#F0FDF4",
        accent="#15803D",
    )

    sh.table(
        244,
        118,
        [48, 36, 76],
        ["Document / Certificate", "Issuing Body", "Status / Purpose for Conveyancing & Insurance"],
        [
            ["Planning / LDC Decision", "Local Council", "[ ] Attach approval notice & stamped PL-01..PL-04"],
            ["Building Control Cert.", "Council / RBCA", "[ ] Attach Full Plans Approval & Completion Cert."],
            ["Part A Structural Calcs", "LGSF SE", "[ ] Attach Eurocode 3 steel & ground screw calcs"],
            ["Part P Electrical (EIC)", "NICEIC / NAPIT", "[ ] Mandatory electrical safety certificate"],
            ["Part G3 Hot Water", "G3 Installer", "[ ] Unvented 80 L cylinder benchmark & notification"],
            ["Glazing / PAS 24 Cert.", "FENSA / Certass", "[ ] Part K safety glass, Part L U=1.2 & PAS 24"],
            ["Thermal Photo Record", "Contractor", "[ ] BREL dated photos of PIR/Rockwool/VCL wrap"],
        ],
        row_h=6.0,
        header_h=5.6,
        font_size=1.72,
        title="Property Conveyancing, Lender & Home Insurer Record Checklist",
    )

    sh.scale_bar(20, 258, 100)
    sh.scale_bar(92, 258, 200)
    sh.north_arrow(174, 260, r=7.0, label="N (TBC)")
    sh.save(out_dir, "NC-01_Neighbour_and_Property_Record")


def main() -> None:
    build_fd_01(DRAWINGS_ROOT / "04-foundations-groundscrews")
    build_gl_01(DRAWINGS_ROOT / "05-glazing-doors")
    build_rc_01(DRAWINGS_ROOT / "06-roofing-cladding")
    build_me_01(DRAWINGS_ROOT / "07-mep-drainage")
    build_me_02(DRAWINGS_ROOT / "07-mep-drainage")
    build_en_01(DRAWINGS_ROOT / "08-energy-sap")
    build_qs_01(DRAWINGS_ROOT / "09-quantities-tendering")
    build_nc_01(DRAWINGS_ROOT / "10-neighbour-conveyancing")
    print("Generated Packs 4-10 (8 A3 PDF sheets + 8 SVGs + 4 CSVs).")


if __name__ == "__main__":
    main()
