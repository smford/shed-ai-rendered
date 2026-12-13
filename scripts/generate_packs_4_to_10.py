"""
Generate Drawing Packs 4 through 10 for the currently active HeightVariant (3.0m / 3.5m / 4.0m):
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
    BOUND_L,
    BOUND_R,
    BOUND_REAR,
    EXT_D,
    EXT_W,
    ElevTransform,
    INT_X0,
    INT_X1,
    INT_Y0,
    INT_Y1,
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
    Z_PEST_T,
    draw_unfurnished_shell_plan,
    get_variant,
    write_csv,
)


def build_fd_01(out_dir: Path) -> None:
    v = get_variant()
    sh = A3Sheet(dwg_no="FD-01", title=f"GROUND SCREW SETTING-OUT PLAN & BEARING ({v.tag})", pack_label="Pack 04 — Foundations", scale_text="1:50 & 1:10", status="FOR FOUNDATION TENDER & SETTING OUT")
    sh.view_title(18, 22, f"{v.screw_count}-Screw Foundation Setting-Out Plan (5 × {len(v.screw_ys)} Grid)", "1:50")
    tf = PlanTransform(ox=52.0, oy=202.0 if v.ext_d > 4000 else 194.0, denom=50)

    sh.poly([(tf.x(BOUND_L), tf.y(0)), (tf.x(BOUND_L), tf.y(v.bound_rear)), (tf.x(BOUND_R), tf.y(v.bound_rear)), (tf.x(BOUND_R), tf.y(0))], fill="none", stroke="#DC2626", sw=0.35, dash="4.0,1.5,0.8,1.5", close=False)
    sh.rect(*tf.rect_mm(0, 0, EXT_W, v.ext_d), fill="#F8FAFC", stroke="#94A3B8", sw=0.22, dash="2.0,1.0")
    sh.rect(*tf.rect_mm(STR_X0, STR_Y0, STR_X1, v.str_y1), fill="none", stroke="#1E3A8A", sw=0.38)
    y_sc_max = v.screw_ys[-1]
    sh.line(tf.x(150), tf.y(150), tf.x(7850), tf.y(y_sc_max), stroke="#0284C7", sw=0.22, dash="2.5,1.2")
    sh.line(tf.x(150), tf.y(y_sc_max), tf.x(7850), tf.y(150), stroke="#0284C7", sw=0.22, dash="2.5,1.2")
    sh.text(tf.x(4000), tf.y(v.ext_d * 0.58), f"DIAGONAL SQUARING CHECK: {v.diag_check_mm} mm (7700 × {int(y_sc_max - 150)} mm)", size=1.85, weight="bold", fill="#0369A1", anchor="middle", halo=True)

    g_cols = ["A", "B", "C", "D", "E"]
    for ci, sx in enumerate(SCREW_XS):
        sh.line(tf.x(sx), tf.y(-550), tf.x(sx), tf.y(v.ext_d + 550), stroke="#64748B", sw=0.14, dash="3.0,1.2,0.6,1.2")
        sh.circle(tf.x(sx), tf.y(v.ext_d + 650), 2.2, fill="#FFFFFF", stroke="#0F172A", sw=0.25)
        sh.text(tf.x(sx), tf.y(v.ext_d + 650) + 0.75, g_cols[ci], size=1.9, weight="bold", fill="#0F172A", anchor="middle")
    for ri, sy in enumerate(v.screw_ys, start=1):
        sh.line(tf.x(-650), tf.y(sy), tf.x(8650), tf.y(sy), stroke="#64748B", sw=0.14, dash="3.0,1.2,0.6,1.2")
        sh.circle(tf.x(-750), tf.y(sy), 2.2, fill="#FFFFFF", stroke="#0F172A", sw=0.25)
        sh.text(tf.x(-750), tf.y(sy) + 0.75, str(ri), size=1.9, weight="bold", fill="#0F172A", anchor="middle")

    for ci, sx in enumerate(SCREW_XS):
        for ri, sy in enumerate(v.screw_ys, start=1):
            sh.circle(tf.x(sx), tf.y(sy), 2.1, fill="#FEF3C7", stroke="#B45309", sw=0.35)
            sh.circle(tf.x(sx), tf.y(sy), 0.75, fill="#B45309", stroke="none", sw=0)
            sh.text(tf.x(sx) + 2.4, tf.y(sy) - 1.6, f"{g_cols[ci]}{ri}", size=1.65, weight="bold", fill="#0F172A", halo=True)
            sh.text(tf.x(sx) + 2.4, tf.y(sy) + 2.3, f"({int(sx)},{int(sy)})", size=1.35, fill="#475569", halo=True)

    sh.dim_h(tf.x(BOUND_L), tf.x(150), tf.y(-1100), tf.y(0), tf.y(150), "1150", text_dy=2.9, color="#DC2626", font_size=1.8)
    for a, b in [(150, 2075), (2075, 4000), (4000, 5925), (5925, 7850)]:
        sh.dim_h(tf.x(a), tf.x(b), tf.y(-1100), tf.y(150), tf.y(150), "1925", text_dy=2.9, font_size=1.8)
    sh.dim_h(tf.x(7850), tf.x(BOUND_R), tf.y(-1100), tf.y(150), tf.y(0), "1150", text_dy=2.9, color="#DC2626", font_size=1.8)
    sh.dim_v(tf.y(v.bound_rear), tf.y(y_sc_max), tf.x(8450), tf.x(7850), tf.x(7850), "1150", text_dx=2.5, color="#DC2626", font_size=1.75)
    for a, b in zip(v.screw_ys[:-1], v.screw_ys[1:]):
        sh.dim_v(tf.y(b), tf.y(a), tf.x(8450), tf.x(7850), tf.x(7850), f"{int(round(b - a))}", text_dx=2.5, font_size=1.8)

    sh.view_title(276, 22, "Detail FD-A — Screw Bearing", "1:10")
    ed = ElevTransform(ox=318.0, oy=90.0, denom=10, span_h=400.0)
    sh.rect(ed.x(-150), ed.y(0), 650 * ed.s, 8.0, fill="url(#hatch-earth)", stroke="none", sw=0)
    sh.line(ed.x(-150), ed.y(0), ed.x(500), ed.y(0), stroke="#0F172A", sw=0.4)
    sh.rect(ed.x(112), ed.y(40), 76 * 0.1, 40 * 0.1, fill="#94A3B8", stroke="#0F172A", sw=0.25)
    sh.rect(ed.x(80), ed.y(50), 140 * 0.1, 10 * 0.1, fill="#64748B", stroke="#0F172A", sw=0.28)
    sh.rect(ed.x(112), ed.y(0), 76 * 0.1, 7.5, fill="#CBD5E1", stroke="#475569", sw=0.2, dash="1.0,0.6")
    sh.rect(ed.x(0), ed.y(53), 420 * 0.1, 3 * 0.1, fill="#111827", stroke="#111827", sw=0.18)
    sh.rect(ed.x(125), ed.y(159), 50 * 0.1, 106 * 0.1, fill="url(#hatch-steel)", stroke="#0F172A", sw=0.3)
    sh.rect(ed.x(175), ed.y(159), 245 * 0.1, 106 * 0.1, fill="url(#hatch-rockwool)", stroke="#0F172A", sw=0.2)
    sh.rect(ed.x(125), ed.y(209), 295 * 0.1, 50 * 0.1, fill="url(#hatch-pir)", stroke="#0F172A", sw=0.2)
    sh.rect(ed.x(125), ed.y(231), 295 * 0.1, 22 * 0.1, fill="url(#hatch-osb)", stroke="#0F172A", sw=0.22)
    sh.level_marker(ed.x(0) - 2, ed.y(50), "+0.050 BRACKET", side="left")
    sh.level_marker(ed.x(0) - 2, ed.y(0), "±0.000 GL", side="left")
    sh.callout(ed.x(150), ed.y(105), ed.x(300), ed.y(270), ["106 mm LGSF Rim Beam", "Bolted Through 3 mm Pest Sheet"], anchor="start", size=1.7)

    uplift_kn = "≥ 5.0 kN" if v.max_h <= 3000 else ("≥ 6.5 kN" if v.max_h <= 3500 else "≥ 8.0 kN")
    sh.table(
        276, 112, [28, 36, 64],
        ["Screw Row", "Qty & Grid", f"Design Load ({v.short_dims} — TBC SE)"],
        [
            ["Row 1 (Front)", "5 (A1–E1)", "Per LGSF SE Calcs (Est. 6–11 kN/screw)"],
            ["Mid Row(s)", f"{5 * len(v.screw_ys[1:-1])} ({'A2–E2' if len(v.screw_ys)==3 else 'A2–E2 & A3–E3'})", "Floor spine(s) (Est. 7–11 kN/screw)"],
            [f"Row {len(v.screw_ys)} (Rear)", f"5 (A{len(v.screw_ys)}–E{len(v.screw_ys)})", "Rear wall + roof (Est. 7–12 kN/screw)"],
            ["Uplift / Wind", f"All {v.screw_count} Screws", f"Verify tensile pull-out {uplift_kn}/screw"],
            ["Level Tol.", "Z = +50 mm", f"Laser-levelled to ±2 mm across all {v.screw_count} heads"],
        ],
        row_h=6.2, header_h=5.6, font_size=1.75, title="Ground Screw Schedule & SE Sign-Off Placeholders",
    )

    sh.note_box(
        276, 154, 128, "Pre-Installation Checks (Mandatory)",
        [
            "1. CAT & Genny underground service scan before driving.",
            "2. Confirm foul drain & water main routes clear of A3/B3.",
            "3. Carry out site torque / pull-out load test certificate",
            "   for Building Control Part A sign-off (BS EN ISO 1461).",
            "4. Maintain 50 mm minimum ventilated air gap above GL.",
            "5. Boundary clearance: 1150 mm to screw centre.",
        ],
        size=1.78, leading=2.95,
    )
    sh.scale_bar(20, 258, 50)
    sh.scale_bar(92, 258, 10)
    sh.save(out_dir, "FD-01_Ground_Screw_Setting_Out_Plan")


def build_gl_01(out_dir: Path) -> None:
    v = get_variant()
    sh = A3Sheet(dwg_no="GL-01", title=f"EXTERNAL WINDOW & DOOR SCHEDULE ({v.tag})", pack_label="Pack 05 — Glazing & Doors", scale_text="1:25", status="FOR GLAZING TENDER & VERIFICATION")
    sh.view_title(18, 20, f"Elevated Window & Door Types — {v.label} (Anthracite Black RAL 7016)", "1:25")
    s = 1.0 / 25.0

    # D1
    ox, oy, w, h = 30.0, 120.0, 2000 * s, 2100 * s
    sh.rect(ox, oy - h, w, h, fill="#2B2E33", stroke="#0F172A", sw=0.4)
    sh.rect(ox, oy - 22 * s, w, 22 * s, fill="#94A3B8", stroke="#0F172A", sw=0.2)
    m, mid = 55 * s, ox + w / 2.0
    for lx0, lx1 in [(ox + m, mid - 1.2), (mid + 1.2, ox + w - m)]:
        lw, lh = lx1 - lx0, h - 22 * s - m - 0.5
        sh.rect(lx0, oy - h + m, lw, lh, fill="#374151", stroke="#0F172A", sw=0.25)
        sh.rect(lx0 + 70 * s, oy - h + m + 70 * s, lw - 140 * s, lh - 180 * s, fill="#CFE4F2", stroke="#1E293B", sw=0.2)
        if lx0 < mid:
            sh.poly([(lx0 + lw, oy - h + m), (lx0, oy - h / 2), (lx0 + lw, oy - 22 * s)], fill="none", stroke="#1E40AF", sw=0.16, dash="1.5,1.0", close=False)
        else:
            sh.poly([(lx0, oy - h + m), (lx0 + lw, oy - h / 2), (lx0, oy - 22 * s)], fill="none", stroke="#1E40AF", sw=0.16, dash="1.5,1.0", close=False)
    sh.rect(ox + 200 * s, oy - h + 0.6, 600 * s, 1.3, fill="#0F172A", stroke="#FFFFFF", sw=0.15)
    sh.rect(ox + 1200 * s, oy - h + 0.6, 600 * s, 1.3, fill="#0F172A", stroke="#FFFFFF", sw=0.15)
    sh.rect(mid + 2.2, oy - 1020 * s, 1.2, 6.0, fill="#E2E8F0", stroke="#0F172A", sw=0.18)
    sh.text(ox + w / 2, oy - h / 2, "SAFETY GLASS (PART K)", size=1.8, weight="bold", fill="#1E3A8A", anchor="middle", halo=True)
    sh.text(ox + w / 2, oy - h / 2 + 3.5, "PAS 24 / U=1.2 W/m²K", size=1.7, fill="#1E3A8A", anchor="middle", halo=True)
    sh.dim_h(ox, ox + w, oy + 5.5, oy, oy, "SO 2000", text_dy=2.8)
    sh.dim_v(oy - h, oy, ox - 5.5, ox, ox, "SO 2100", text_dx=-1.4)
    sh.text(ox + w / 2, oy - h - 4.0, "TYPE D1 — CENTRAL FRENCH DOOR (QTY: 1)", size=2.15, weight="bold", fill="#0F172A", anchor="middle")
    sh.text(ox + w / 2, oy - h - 1.2, "X = 3000..5000  |  Z = 231..2331 (FFL Low Threshold)", size=1.7, fill="#475569", anchor="middle")

    # W1 & W2
    ox, oy, w, h = 138.0, 120.0, 1000 * s, 1905 * s
    sh.rect(ox, oy - h, w, h, fill="#2B2E33", stroke="#0F172A", sw=0.4)
    sh.rect(ox - 0.8, oy, w + 1.6, 1.0, fill="#1F242B", stroke="#0F172A", sw=0.2)
    m = 97 * s
    sh.rect(ox + m, oy - h + m, w - 2 * m, h - 2 * m, fill="#CFE4F2", stroke="#1E293B", sw=0.22)
    sh.poly([(ox + w - m, oy - h + m), (ox + m, oy - h / 2), (ox + w - m, oy - m)], fill="none", stroke="#DC2626", sw=0.22, dash="1.5,1.0", close=False)
    sh.rect(ox + 250 * s, oy - h + 0.6, 500 * s, 1.2, fill="#0F172A", stroke="#FFFFFF", sw=0.15)
    sh.text(ox + w / 2, oy - h / 2 - 2.0, "PART B EGRESS", size=1.75, weight="bold", fill="#DC2626", anchor="middle", halo=True)
    sh.text(ox + w / 2, oy - h / 2 + 1.5, "PART K SAFETY", size=1.65, weight="bold", fill="#1E3A8A", anchor="middle", halo=True)
    sh.text(ox + w / 2, oy - h / 2 + 4.8, "PAS 24 / U=1.2", size=1.6, fill="#334155", anchor="middle", halo=True)
    sh.dim_h(ox, ox + w, oy + 5.5, oy, oy, "SO 1000", text_dy=2.8)
    sh.dim_v(oy - h, oy, ox - 5.5, ox, ox, "SO 1905", text_dx=-1.4)
    sh.text(ox + w / 2, oy - h - 4.0, "TYPE W1 & W2 — TALL WINDOWS (QTY: 2)", size=2.1, weight="bold", fill="#0F172A", anchor="middle")
    sh.text(ox + w / 2, oy - h - 1.2, "Sill +426 (195 > FFL)  |  Head +2331", size=1.7, fill="#475569", anchor="middle")

    # C1-C3 (dynamic height: 300 / 600 / 950 mm -> 12 / 24 / 38 mm @ 1:25!)
    ox, w, h = 212.0, 2000 * s, v.cler_h * s
    oy = 40.0 + h  # top always starts cleanly at Y=40.0!
    sh.rect(ox, oy - h, w, h, fill="#2B2E33", stroke="#0F172A", sw=0.38)
    sh.rect(ox - 0.6, oy, w + 1.2, 0.9, fill="#1F242B", stroke="#0F172A", sw=0.2)
    m = 45 * s
    sh.rect(ox + m, oy - h + m, w - 2 * m, h - 2 * m, fill="#CFE4F2", stroke="#1E293B", sw=0.2)
    sh.rect(ox + 700 * s, oy - h + 0.4, 600 * s, 1.0, fill="#0F172A", stroke="#FFFFFF", sw=0.14)
    sh.text(ox + w / 2, oy - h / 2 + 0.6, f"FIXED GLAZING  |  TRICKLE VENT  |  U = 1.2 W/m²K", size=1.65, weight="bold", fill="#1E3A8A", anchor="middle", halo=True)
    sh.dim_h(ox, ox + w, oy + 5.2, oy, oy, "SO 2000", text_dy=2.7)
    sh.dim_v(oy - h, oy, ox - 5.5, ox, ox, f"SO {int(v.cler_h)}", text_dx=-1.4)
    sh.text(ox + w / 2, oy - h - 4.0, f"TYPE C1, C2 & C3 — CLERESTORIES (QTY: 3, {v.tag})", size=2.1, weight="bold", fill="#0F172A", anchor="middle")
    sh.text(ox + w / 2, oy - h - 1.2, f"Z = {int(v.cler_b)}..{int(v.cler_t)} ({int(v.transom_h)} mm Transom Above Main Heads)", size=1.7, fill="#475569", anchor="middle")

    notes_y = max(oy + 12.0, 74.0)
    sh.note_box(
        204, notes_y, 198, "Fabricator Performance & Compliance Specification",
        [
            "• System: Thermally broken architectural aluminium, Anthracite Black (RAL 7016 Matt).",
            "• Thermal: Whole-unit Uw ≤ 1.2 W/m²K (low-E argon glazing; verify g-value for Part O).",
            "• Security (Part Q): PAS 24:2022 on D1, W1 & W2 (multi-point locks, P1A laminated).",
            "• Safety Glazing (Part K): BS EN 12150/12600 toughened/laminated on D1, W1 & W2.",
            "• Fire Escape (Part B): W1 & W2 fitted with 90° side-hung egress hinges (≥ 0.33 m² clear).",
            "• Part F Trickle Vents: 32,000 mm² total Equivalent Area across 7 head vents.",
            "• Tolerance: Deduct 10 mm width & height from figured SO — verify on site.",
        ],
        size=1.75, leading=2.85,
    )

    cler_so = round(2.0 * v.cler_h / 1000.0, 2)
    cler_gl = round((1.91 * (v.cler_h - 90.0)) / 1000.0, 2)
    tot_gl = round(3.04 + 2 * 1.38 + 3 * cler_gl, 2)
    sh.table(
        18, 148, [16, 40, 26, 26, 26, 28, 30, 62],
        ["ID", "Location (Front)", "SO W×H", "Sill / Head", "Glass Area", "Trickle EA", "Part B / K / Q", "Opening & Ironmongery Spec"],
        [
            ["D1", "Centre (3000..5000)", "2000×2100", "231 / 2331", "3.04 m²", "2× 5000 mm²", "Part K + PAS 24", "Outward twin French door, low threshold"],
            ["W1", "Left (1000..2000)", "1000×1905", "426 / 2331", "1.38 m²", "1× 5000 mm²", "Egress+K+PAS24", "Side-hung 90° egress casement, drip cill"],
            ["W2", "Right (6000..7000)", "1000×1905", "426 / 2331", "1.38 m²", "1× 5000 mm²", "Egress+K+PAS24", "Side-hung 90° egress casement, drip cill"],
            ["C1", "Cler. L (650..2650)", f"2000×{int(v.cler_h)}", f"{int(v.cler_b)} / {int(v.cler_t)}", f"{cler_gl:.2f} m²", "1× 4000 mm²", "U=1.2 + Trickle", "Fixed glazed frame, alum. drip cill"],
            ["C2", "Cler. C (3000..5000)", f"2000×{int(v.cler_h)}", f"{int(v.cler_b)} / {int(v.cler_t)}", f"{cler_gl:.2f} m²", "1× 4000 mm²", "U=1.2 + Trickle", "Fixed glazed frame, alum. drip cill"],
            ["C3", "Cler. R (5350..7350)", f"2000×{int(v.cler_h)}", f"{int(v.cler_b)} / {int(v.cler_t)}", f"{cler_gl:.2f} m²", "1× 4000 mm²", "U=1.2 + Trickle", "Fixed glazed frame, alum. drip cill"],
            ["TOTAL", "6 Front Glazed Units", f"{v.total_so_glazing_m2:.2f} m² SO", "All Flush", f"{tot_gl:.2f} m²", "32,000 mm²", "FENSA / Certass", "CSV: GLAZING_SCHEDULE.csv"],
        ],
        row_h=6.0, header_h=5.6, font_size=1.72, title=f"Schedule of External Doors & Windows ({v.tag})", aligns=["center", "start", "center", "center", "end", "end", "center", "start"],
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
            ["C1", f"Front Left Fixed Clerestory Window ({v.tag})", 1, 2000, int(v.cler_h), "650..2650", f"{int(v.cler_b)}..{int(v.cler_t)}", cler_so, 1.2, 4000, "Double Glazed Low-E", "Toughened Opt.", "N/A", "RAL 7016 Anthracite Black"],
            ["C2", f"Front Centre Fixed Clerestory Window ({v.tag})", 1, 2000, int(v.cler_h), "3000..5000", f"{int(v.cler_b)}..{int(v.cler_t)}", cler_so, 1.2, 4000, "Double Glazed Low-E", "Toughened Opt.", "N/A", "RAL 7016 Anthracite Black"],
            ["C3", f"Front Right Fixed Clerestory Window ({v.tag})", 1, 2000, int(v.cler_h), "5350..7350", f"{int(v.cler_b)}..{int(v.cler_t)}", cler_so, 1.2, 4000, "Double Glazed Low-E", "Toughened Opt.", "N/A", "RAL 7016 Anthracite Black"],
        ],
    )


def build_rc_01(out_dir: Path) -> None:
    v = get_variant()
    sh = A3Sheet(dwg_no="RC-01", title=f"ROOF LAYUP, FLASHINGS & CLADDING ZONES ({v.tag})", pack_label="Pack 06 — Roofing & Cladding", scale_text="1:50 & 1:10", status="FOR ENVELOPE & CLADDING TENDER")
    sh.view_title(18, 20, "Kingspan QuadCore KS1000RW Modular Layup (8 × 1000 mm Panels)", "1:50")
    tf = PlanTransform(ox=40.0, oy=124.0 if v.ext_d > 4000 else 120.0, denom=50)
    for pi in range(8):
        sh.rect(*tf.rect_mm(pi * 1000, 0, (pi + 1) * 1000, v.y_roof_overhang), fill="url(#hatch-roof-rib)", stroke="#0F172A", sw=0.3)
        sh.text(tf.x(pi * 1000 + 500), tf.y(v.ext_d * 0.56), f"KS-{pi+1:02d}", size=2.1, weight="bold", fill="#0F172A", anchor="middle", halo=True)
        sh.text(tf.x(pi * 1000 + 500), tf.y(v.ext_d * 0.44), f"1000 × {int(v.roof_sloped_len_mm)}", size=1.55, fill="#1E293B", anchor="middle", halo=True)
    sh.line(tf.x(0), tf.y(0), tf.x(EXT_W), tf.y(0), stroke="#D97706", sw=0.75)
    sh.line(tf.x(0), tf.y(0), tf.x(0), tf.y(v.y_roof_overhang), stroke="#D97706", sw=0.75)
    sh.line(tf.x(EXT_W), tf.y(0), tf.x(EXT_W), tf.y(v.y_roof_overhang), stroke="#D97706", sw=0.75)
    sh.rect(*tf.rect_mm(0, v.ext_d, EXT_W, v.y_gutter_out), fill="#0F172A", stroke="#0F172A", sw=0.25)
    sh.circle(tf.x(154), tf.y(v.ext_d + 54), 1.2, fill="#FFFFFF", stroke="#0F172A", sw=0.25)
    sh.dim_h(tf.x(0), tf.x(EXT_W), tf.y(-550), tf.y(0), tf.y(0), "8000 (8 × 1000 mm COVER WIDTH)", text_dy=2.8)
    sh.dim_v(tf.y(v.y_roof_overhang), tf.y(0), tf.x(-450), tf.x(0), tf.x(0), f"{int(v.y_roof_overhang)} PLAN ({int(v.roof_sloped_len_mm)} SLOPED)", text_dx=-1.4, font_size=1.75)
    sh.text(tf.x(4000), tf.y(v.ext_d + 460), "110 mm BLACK BOX GUTTER (8000 mm RUN, 11 BRACKETS, Ø68 RWP REAR-LEFT)", size=1.75, weight="bold", fill="#0F172A", anchor="middle")

    sh.view_title(232, 20, "Folded Metal Flashing Profiles (RAL 7016, 0.7 mm Steel)", "1:10")
    fx, fy = 248.0, 38.0
    sh.poly([(fx + 6.5, fy), (fx, fy), (fx, fy + 22.0), (fx + 1.5, fy + 22.0)], fill="none", stroke="#0F172A", sw=0.65, close=False)
    sh.dim_v(fy, fy + 22.0, fx - 4.0, fx, fx, "220", text_dx=-1.2, font_size=1.7)
    sh.dim_h(fx, fx + 6.5, fy - 3.5, fy, fy, "65", text_dy=-1.0, font_size=1.7)
    sh.text(fx + 10.0, fy + 8.0, "PROFILE F1 — FRONT FASCIA", size=1.9, weight="bold", fill="#0F172A")
    sh.text(fx + 10.0, fy + 11.2, "Length: 8024 mm (or 3× 2700 mm)", size=1.7, fill="#334155")
    sh.text(fx + 10.0, fy + 14.2, "15 mm bottom drip return", size=1.7, fill="#334155")

    rear_h = int(round(v.z_joist_top(v.ext_d - 17.0) - Z_PEST_T))
    front_h = int(round(v.z_joist_top(20.0) - Z_PEST_T))
    rwp_len = round((v.gutter_z0 - 50.0) / 1000.0, 2)
    corner_lm = round(2 * rear_h / 1000.0, 2)
    verge_tot_lm = round(2 * v.roof_sloped_len_mm / 1000.0, 2)
    trim_tot_lm = round(8.02 + verge_tot_lm + corner_lm, 2)
    vx, vy = 248.0, 74.0
    sh.poly([(vx + 6.5, vy), (vx, vy), (vx, vy + 22.0), (vx + 1.5, vy + 22.0)], fill="none", stroke="#0F172A", sw=0.65, close=False)
    sh.dim_v(vy, vy + 22.0, vx - 4.0, vx, vx, "220", text_dx=-1.2, font_size=1.7)
    sh.dim_h(vx, vx + 6.5, vy - 3.5, vy, vy, "65", text_dy=-1.0, font_size=1.7)
    sh.text(vx + 10.0, vy + 8.0, "PROFILE F2 — RAKED VERGES (L & R)", size=1.9, weight="bold", fill="#0F172A")
    sh.text(vx + 10.0, vy + 11.2, f"2× {int(v.roof_sloped_len_mm)} mm sloped length @ 4.0°", size=1.7, fill="#334155")
    sh.text(vx + 10.0, vy + 14.2, f"Includes 2× {rear_h} mm rear corners", size=1.7, fill="#334155")

    gx2, gy2 = 344.0, 74.0
    sh.poly([(gx2, gy2 + 10), (gx2, gy2 + 17.5), (gx2 + 11.0, gy2 + 17.5), (gx2 + 11.0, gy2 + 10)], fill="none", stroke="#0F172A", sw=0.65, close=False)
    sh.dim_h(gx2, gx2 + 11.0, gy2 + 21.5, gy2 + 17.5, gy2 + 17.5, "110", text_dy=2.6, font_size=1.7)
    sh.dim_v(gy2 + 10.0, gy2 + 17.5, gx2 - 3.5, gx2, gx2, "75", text_dx=-1.2, font_size=1.7)
    sh.text(gx2 + 5.5, gy2 + 6.0, "REAR BOX GUTTER", size=1.85, weight="bold", fill="#0F172A", anchor="middle")

    sh.table(
        18, 146, [38, 60, 26, 26, 30, 76],
        ["Zone / Elevation", "Cladding / Roofing Product", "Gross m²", "Net m²", "Fire Rating", f"Key Cut Lengths ({v.short_dims})"],
        [
            ["Roof (4.0° Pitch)", "Kingspan QuadCore KS1000RW (120+35)", f"{v.roof_sloped_m2:.2f}", f"{v.roof_sloped_m2:.2f}", "LPCB / B-s1,d0", f"8× 1000 × {int(v.roof_sloped_len_mm)} mm sloped panels (45 mm rear drip)"],
            ["Front Wall (Y=0)", "20×125 mm Vertical Western Red Cedar", f"{v.front_wall_gross_m2:.2f}", f"{v.front_wall_net_m2:.2f}", "Timber (Garden)", "64 vertical boards (cut around 6 front openings)"],
            [f"Rear Wall (Y={int(v.ext_d)})", "33 mm Anthracite Trapezoidal Steel", f"{v.rear_wall_m2:.2f}", f"{v.rear_wall_m2:.2f}", "Euroclass A1", f"Full-height {rear_h} mm sheets, RAL 7016 Plastisol"],
            ["Left Wall (X=0)", "33 mm Anthracite Trapezoidal Steel", f"{v.side_wall_m2:.2f}", f"{v.side_wall_m2:.2f}", "Euroclass A1", f"Raked sheets {front_h} → {rear_h} mm ({int(v.ext_d)} long)"],
            ["Right Wall (X=8000)", "33 mm Anthracite Trapezoidal Steel", f"{v.side_wall_m2:.2f}", f"{v.side_wall_m2:.2f}", "Euroclass A1", f"Raked sheets {front_h} → {rear_h} mm ({int(v.ext_d)} long)"],
            ["Trims & Corners", "0.7 mm Folded Plastisol Flashings", "—", f"{trim_tot_lm:.1f} lm", "Euroclass A1", f"8.02 m Front + 2×{v.roof_sloped_len_mm/1000:.2f} m Verges + 2×{rear_h/1000:.2f} m Corners"],
            ["Rainwater Goods", "110×75 mm Black Box Gutter + Ø68 RWP", "—", "8.00 lm", "Metal / Alum.", f"2 stop ends, 11 fascia brackets, {rwp_len:.2f} m downpipe"],
        ],
        row_h=6.2, header_h=5.8, font_size=1.72, title=f"Roofing, Cladding & Flashing Supply Schedule ({v.short_dims}) — CSV: CLADDING_SCHEDULE.csv", aligns=["start", "start", "end", "end", "center", "start"],
    )

    sh.note_box(
        284, 122, 120, "Supplier Tender Notes",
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
            "• Allow +15% wastage on cedar boards.",
        ],
        size=1.78, leading=2.95,
    )
    sh.scale_bar(20, 258, 50)
    sh.save(out_dir, "RC-01_Roof_Layup_Flashings_and_Cladding")

    write_csv(
        out_dir / "CLADDING_SCHEDULE.csv",
        ["Zone", "Material_Product", "Thickness_mm", "Gross_Area_m2", "Net_Area_m2", "Linear_m", "Fire_Class", "Colour_Finish", "Notes"],
        [
            ["Roof", "Kingspan QuadCore KS1000RW Trapezoidal", "120+35", v.roof_sloped_m2, v.roof_sloped_m2, v.roof_sloped_m2, "B-s1,d0 / LPCB", "Anthracite Black / White Liner", f"8 x 1000 x {int(v.roof_sloped_len_mm)}mm sloped @ 4.0 deg; U=0.15"],
            ["Front Wall", "Vertical Western Red Cedar Cladding", "20", v.front_wall_gross_m2, v.front_wall_net_m2, round(v.front_wall_net_m2 / 0.125, 1), "D-s2,d0 (Garden)", "Natural Cedar (#A66E38)", f"{v.short_dims} front; 64 x 125mm boards; allow +15% wastage"],
            ["Rear Wall", "Trapezoidal Profiled Steel Cladding", "33", v.rear_wall_m2, v.rear_wall_m2, "—", "Euroclass A1", "Anthracite Grey RAL 7016", f"{rear_h}mm sheet height; boundary elevation"],
            ["Left Wall", "Trapezoidal Profiled Steel Cladding", "33", v.side_wall_m2, v.side_wall_m2, "—", "Euroclass A1", "Anthracite Grey RAL 7016", f"Raked {front_h}..{rear_h}mm ({int(v.ext_d)}mm long); boundary elevation"],
            ["Right Wall", "Trapezoidal Profiled Steel Cladding", "33", v.side_wall_m2, v.side_wall_m2, "—", "Euroclass A1", "Anthracite Grey RAL 7016", f"Raked {front_h}..{rear_h}mm ({int(v.ext_d)}mm long); boundary elevation"],
            ["Front Fascia", "Folded Metal Fascia + 65mm Top Cap", "220 deep", "—", "—", 8.02, "Euroclass A1", "Anthracite Black RAL 7016", "0.7mm Plastisol coated steel"],
            ["Left/Right Verges", "Folded Metal Raked Verge + Top Cap", "220 deep", "—", "—", verge_tot_lm, "Euroclass A1", "Anthracite Black RAL 7016", f"2 x {v.roof_sloped_len_mm/1000:.3f}m @ 4.0 deg"],
            ["Rear Gutter & RWP", "110x75mm Box Gutter + 68mm Downpipe", "110 wide", "—", "—", round(8.0 + rwp_len, 2), "Metal", "Matt Black", f"8.0m gutter + {rwp_len}m RWP + 11 brackets + 2 stop ends"],
        ],
    )


def build_me_01(out_dir: Path) -> None:
    v = get_variant()
    sh = A3Sheet(dwg_no="ME-01", title=f"ELECTRICAL, FIRE ALARM (LD2) & VENTILATION ({v.tag})", pack_label="Pack 07 — M&E (Part P & F)", scale_text="1:50", status="FOR M&E TENDER (FUTURE-PROOFED)")
    sh.view_title(18, 22, f"Electrical, BS 7671 Zones, LD2 Alarms & Ventilation ({v.tag})", "1:50")
    tf = PlanTransform(ox=52.0, oy=202.0 if v.ext_d > 4000 else 194.0, denom=50)
    draw_unfurnished_shell_plan(sh, tf, show_boundaries=True, show_openings=True, show_wall_layers=False, show_pocket_door=True)

    sh.rect(*tf.rect_mm(269, v.bath_y0, 1069, v.bath_y1), fill="url(#hatch-zone1)", stroke="#1D4ED8", sw=0.28)
    sh.text(tf.x(669), tf.y(v.bath_y0 + 600), "ZONE 0/1", size=1.85, weight="bold", fill="#1E3A8A", anchor="middle", halo=True)
    sh.text(tf.x(669), tf.y(v.bath_y0 + 330), "(IPX4+ / SELV)", size=1.45, fill="#1E3A8A", anchor="middle", halo=True)
    sh.rect(*tf.rect_mm(1069, v.bath_y0, 1669, v.bath_y1), fill="url(#hatch-zone2)", stroke="#0284C7", sw=0.22, dash="1.5,0.8")
    sh.text(tf.x(1369), tf.y(v.bath_y0 + 600), "ZONE 2", size=1.75, weight="bold", fill="#0369A1", anchor="middle", halo=True)
    sh.text(tf.x(1369), tf.y(v.bath_y0 + 330), "(600 mm)", size=1.45, fill="#0369A1", anchor="middle", halo=True)
    sh.text(tf.x(2020), tf.y(v.bath_y0 + 600), "OUTSIDE", size=1.65, weight="bold", fill="#15803D", anchor="middle", halo=True)
    sh.text(tf.x(2020), tf.y(v.bath_y0 + 350), "ZONES", size=1.65, weight="bold", fill="#15803D", anchor="middle", halo=True)

    sh.rect(*tf.rect_mm(275, 1150, 440, 1550), fill="#1E293B", stroke="#0F172A", sw=0.3)
    sh.text(tf.x(550), tf.y(1350), "RCBO CU (10-WAY)", size=1.8, weight="bold", fill="#0F172A", halo=True)
    sh.text(tf.x(550), tf.y(1120), "3× Spare Ways", size=1.55, fill="#475569", halo=True)
    sh.line(tf.x(350), tf.y(-600), tf.x(350), tf.y(1150), stroke="#DC2626", sw=0.5, dash="3.0,1.2")
    sh.text(tf.x(350), tf.y(-780), "SWA SUB-MAIN (10/16mm² 3-CORE, 63A CAPACITY)", size=1.7, weight="bold", fill="#DC2626", anchor="start")

    sh.rect(tf.x(3650), tf.y(v.int_y1 - 11), 120 * tf.s, 100 * tf.s, fill="#FEE2E2", stroke="#DC2626", sw=0.25)
    sh.callout(tf.x(3710), tf.y(v.int_y1 - 70), tf.x(4150), tf.y(v.int_y1 - 480), ["16 A DP Isolator + Radial", "For 80 L G3 Water Heater (3 kW)"], anchor="start", color="#DC2626", size=1.7)

    alarms = [(2800, 1450, "OPTICAL SMOKE (LD2-S1)"), (3400, v.int_y1 - 780, "HEAT ALARM (LD2-H1)"), (6400, 1450, "OPTICAL SMOKE (LD2-S2)")]
    sh.poly([(tf.x(a[0]), tf.y(a[1])) for a in alarms], fill="none", stroke="#DC2626", sw=0.26, dash="1.5,1.0", close=False)
    for ax, ay, lbl in alarms:
        sh.circle(tf.x(ax), tf.y(ay), 2.1, fill="#FEE2E2", stroke="#DC2626", sw=0.32)
        sh.text(tf.x(ax), tf.y(ay) + 0.7, "LD2", size=1.55, weight="bold", fill="#DC2626", anchor="middle")
        sh.text(tf.x(ax), tf.y(ay) + 4.0, lbl, size=1.55, weight="bold", fill="#B91C1C", anchor="middle", halo=True)

    sh.rect(tf.x(1625), tf.y(v.ext_d - 20), 150 * tf.s, 250 * tf.s, fill="#DBEAFE", stroke="#1D4ED8", sw=0.28)
    sh.callout(tf.x(1700), tf.y(v.ext_d - 140), tf.x(1100), tf.y(v.ext_d + 580), ["15 L/s Washroom Extract Fan (X=1700, Z=2331)", "631 mm Outside Shower = BS 7671 Outside Zones"], anchor="start", color="#1D4ED8", size=1.7)
    sh.rect(tf.x(3837), tf.y(v.ext_d - 20), 126 * tf.s, 250 * tf.s, fill="#E0F2FE", stroke="#0284C7", sw=0.28, dash="0.8,0.6")
    sh.callout(tf.x(3900), tf.y(v.ext_d - 140), tf.x(4600), tf.y(v.ext_d + 580), ["Capped Insulated Ø125 mm Rear Duct Sleeve", "(Workshop Extract / Future-Proofed)"], anchor="start", color="#0284C7", size=1.7)

    for lx in [1800, 4000, 6200]:
        for ly in [1050, 2250]:
            if lx == 1800 and ly == 2250:
                continue
            sh.circle(tf.x(lx), tf.y(ly), 1.4, fill="#FEF9C3", stroke="#CA8A04", sw=0.24)
            sh.line(tf.x(lx) - 1.0, tf.y(ly) - 1.0, tf.x(lx) + 1.0, tf.y(ly) + 1.0, stroke="#CA8A04", sw=0.18)
            sh.line(tf.x(lx) - 1.0, tf.y(ly) + 1.0, tf.x(lx) + 1.0, tf.y(ly) - 1.0, stroke="#CA8A04", sw=0.18)

    sh.table(
        276, 20, [20, 42, 22, 44], ["Way", "Circuit Description", "RCBO", "Cable / Notes"],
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
        row_h=5.8, header_h=5.6, font_size=1.72, title="Proposed RCBO Consumer Unit Schedule (BS 7671)", aligns=["center", "start", "center", "start"],
    )
    sh.note_box(
        276, 84, 128, "Part P & Part F Contractor Notes",
        [
            "• Sub-Main Feed: Size armoured SWA (10/16 mm² 3-core)",
            "  for 63 A capacity so future upgrades need no re-trenching.",
            "• Wiring Integrity: Do NOT puncture warm-side VCL or",
            "  50 mm external PIR. Use surface/dado trunking or joists.",
            "• BS 7671 Section 701: 30 mA RCBO on all bathroom circuits.",
            "• Part F Extract: 15 L/s overrun timer fan + 10 mm undercut",
            "  on 838 mm washroom pocket door (8380 mm² ≥ 7600 mm²).",
            "• Certification: Issue EIC & Part P notification on completion.",
        ],
        size=1.78, leading=2.9,
    )
    sh.scale_bar(20, 258, 50)
    sh.save(out_dir, "ME-01_Electrical_Fire_and_Ventilation")


def build_me_02(out_dir: Path) -> None:
    v = get_variant()
    sh = A3Sheet(dwg_no="ME-02", title=f"PLUMBING, PART G3 HOT WATER & DRAINAGE ({v.tag})", pack_label="Pack 07 — M&E (G3 & Drainage)", scale_text="1:50 & 1:200", status="FOR M&E & DRAINAGE TENDER")
    sh.view_title(18, 22, "Plumbing, G3 Hot Water & Foul Drainage Plan", "1:50")
    tf = PlanTransform(ox=52.0, oy=202.0 if v.ext_d > 4000 else 194.0, denom=50)
    draw_unfurnished_shell_plan(sh, tf, show_boundaries=True, show_openings=True, show_wall_layers=False, show_pocket_door=True)

    sh.rect(*tf.rect_mm(2580, v.int_y1 - 275, 3646, v.int_y1), fill="#FEF3C7", stroke="#B45309", sw=0.35)
    sh.text(tf.x(3113), tf.y(v.int_y1 - 138), "80L G3 CYL", size=1.6, weight="bold", fill="#92400E", anchor="middle")
    sh.callout(tf.x(3113), tf.y(v.int_y1 - 275), tf.x(3750), tf.y(v.int_y1 - 1010), ["80 L Horizontal Unvented G3 Cylinder", "Rear Wall Bolted (Z=1880..2386, 3 kW)", "+ Visible Tundish & 8 L Vessel Below"], anchor="start", color="#92400E", size=1.7)
    sh.line(tf.x(3580), tf.y(v.int_y1 - 140), tf.x(3580), tf.y(v.ext_d + 120), stroke="#C2410C", sw=0.45)
    sh.callout(tf.x(3580), tf.y(v.ext_d + 120), tf.x(4150), tf.y(v.ext_d + 560), ["22 mm Copper D2 G3 Discharge", "Exits Rear Wall → Turned Down @ Z=+140 mm"], anchor="start", color="#C2410C", size=1.7)

    sh.poly([(tf.x(2750), tf.y(-1150)), (tf.x(2750), tf.y(v.int_y1 - 180)), (tf.x(1300), tf.y(v.int_y1 - 180))], fill="none", stroke="#2563EB", sw=0.38, close=False)
    sh.text(tf.x(2750), tf.y(-1320), "25 mm MDPE COLD MAIN (≥750 mm COVER, STOP COCK)", size=1.65, weight="bold", fill="#1D4ED8", anchor="start")
    sh.poly([(tf.x(2650), tf.y(v.int_y1 - 230)), (tf.x(2250), tf.y(v.int_y1 - 230)), (tf.x(550), tf.y(v.int_y1 - 430))], fill="none", stroke="#DC2626", sw=0.35, dash="1.8,0.8", close=False)

    sh.poly([(tf.x(3150), tf.y(v.int_y1 - 210)), (tf.x(2100), tf.y(v.int_y1 - 210)), (tf.x(1300), tf.y(v.int_y1 - 210)), (tf.x(600), tf.y(v.int_y1 - 210)), (tf.x(-450), tf.y(v.int_y1 - 210)), (tf.x(-450), tf.y(-400))], fill="none", stroke="#78350F", sw=0.55, close=False)
    sh.circle(tf.x(-450), tf.y(v.int_y1 - 210), 2.1, fill="#FEF3C7", stroke="#78350F", sw=0.32)
    sh.text(tf.x(-450), tf.y(v.int_y1 - 210) + 0.65, "IC", size=1.55, weight="bold", fill="#78350F", anchor="middle")
    sh.callout(tf.x(3150), tf.y(v.int_y1 - 210), tf.x(3750), tf.y(v.int_y1 - 1680), ["Capped 40/110 mm Spare Rear Waste Stub", "(Workshop Utility Sink / Future-Proofed —", "Accessible Without Lifting Egger Subfloor)"], anchor="start", color="#78350F", size=1.7)
    sh.text(tf.x(-450), tf.y(-600), "Ø110 mm FOUL DRAIN TO EXISTING SEWER (FALL ≥1:40, TBC)", size=1.65, weight="bold", fill="#78350F", anchor="start")

    sh.view_title(276, 22, "Part H3 Rainwater Soakaway Schematic", "1:200")
    ts = PlanTransform(ox=306.0, oy=82.0, denom=200)
    sh.poly([(ts.x(-1000), ts.y(-9000)), (ts.x(-1000), ts.y(v.bound_rear)), (ts.x(9000), ts.y(v.bound_rear)), (ts.x(9000), ts.y(-9000))], fill="none", stroke="#DC2626", sw=0.25, dash="3.0,1.2", close=False)
    sh.rect(*ts.rect_mm(0, 0, EXT_W, v.ext_d), fill="#E2E8F0", stroke="#0F172A", sw=0.3)
    sh.text(ts.x(4000), ts.y(v.ext_d / 2), f"OUTBUILDING ({v.roof_plan_m2:.2f} m² ROOF)", size=1.7, weight="bold", fill="#0F172A", anchor="middle")
    sh.poly([(ts.x(150), ts.y(v.ext_d + 55)), (ts.x(-500), ts.y(v.ext_d + 55)), (ts.x(-500), ts.y(-6000)), (ts.x(1500), ts.y(-6000))], fill="none", stroke="#0284C7", sw=0.35, close=False)
    sh.circle(ts.x(-500), ts.y(0), 1.3, fill="#FFFFFF", stroke="#0284C7", sw=0.25)
    sh.text(ts.x(-1800), ts.y(0), "SILT TRAP", size=1.45, weight="bold", fill="#0369A1", anchor="end")
    sh.rect(*ts.rect_mm(1500, -7000, 3500, -5200), fill="#DBEAFE", stroke="#1D4ED8", sw=0.3)
    sh.text(ts.x(2500), ts.y(-5950), "BRE 365", size=1.45, weight="bold", fill="#1E3A8A", anchor="middle")
    sh.text(ts.x(2500), ts.y(-6550), "SOAKAWAY", size=1.4, weight="bold", fill="#1E3A8A", anchor="middle")
    sh.dim_v(ts.y(0), ts.y(-5200), ts.x(5600), ts.x(3500), ts.x(3500), "≥ 5000 mm", text_dx=2.4, color="#1D4ED8", font_size=1.7)

    sh.note_box(
        276, 132, 128, "Plumbing, G3 & Drainage Tender Notes",
        [
            "• G3 Unvented Cylinder: Install by G3-qualified engineer;",
            "  PRV (3 bar), 8 L expansion vessel, tundish & 22 mm D2.",
            "• Frost Protection: Lag/trace-heat pipework in 50 mm gap.",
            "• Foul Drainage: 110 mm uPVC (BS EN 1401), min fall 1:40,",
            "  rodding IC at corner; connect to domestic sewer (TBC).",
            f"• Rainwater Soakaway (Part H3): {v.roof_plan_m2:.2f} m² roof (> 25 m²)",
            "  — BRE 365 percolation test, crate ≥ 5.0 m from buildings.",
        ],
        size=1.76, leading=2.9,
    )
    sh.scale_bar(20, 258, 50)
    sh.scale_bar(92, 258, 200)
    sh.save(out_dir, "ME-02_Plumbing_G3_and_Drainage")


def build_en_01(out_dir: Path) -> None:
    v = get_variant()
    sh = A3Sheet(dwg_no="EN-01", title=f"THERMAL ENVELOPE & AIRTIGHTNESS — SAP DOSSIER ({v.tag})", pack_label="Pack 08 — SAP / Energy", scale_text="1:50", status="THERMAL FABRIC DOSSIER")
    sh.view_title(18, 19, f"Thermal Boundary (Red) & VCL Airtightness Line (Blue) — {v.label}", "1:50")
    oy_e = 108.0 if v.max_h <= 3000 else (114.0 if v.max_h <= 3500 else 118.0)
    ea = ElevTransform(ox=40.0, oy=oy_e, denom=50, span_h=v.ext_d)
    sh.line(ea.x(-400), ea.y(0), ea.x(v.ext_d + 600), ea.y(0), stroke="#475569", sw=0.3)
    sh.rect(ea.x(STR_Y0), ea.y(Z_FFL), (v.str_y1 - STR_Y0) * ea.s, (Z_FFL - Z_PEST_T) * ea.s, fill="#F8FAFC", stroke="#94A3B8", sw=0.22)
    sh.poly([(ea.x(0), ea.y(Z_PEST_T)), (ea.x(v.ext_d), ea.y(Z_PEST_T)), (ea.x(v.ext_d), ea.y(v.z_roof_top(v.ext_d))), (ea.x(0), ea.y(v.z_roof_top(0)))], fill="none", stroke="#64748B", sw=0.25)

    y_pir_r = v.rw_y1 + 37.0
    thermal_loop = [(ea.x(95), ea.y(180)), (ea.x(95), ea.y(v.z_joist_top(95) + 60)), (ea.x(y_pir_r), ea.y(v.z_joist_top(y_pir_r) + 60)), (ea.x(y_pir_r), ea.y(180))]
    sh.poly(thermal_loop, fill="none", stroke="#DC2626", sw=1.15, close=True)
    vcl_loop = [(ea.x(238), ea.y(Z_FFL)), (ea.x(238), ea.y(v.z_joist_top(238))), (ea.x(v.rw_y0), ea.y(v.z_joist_top(v.rw_y0))), (ea.x(v.rw_y0), ea.y(Z_FFL))]
    sh.poly(vcl_loop, fill="none", stroke="#0284C7", sw=0.85, dash="3.0,1.2", close=True)

    sh.callout(ea.x(v.ext_d / 2), ea.y(v.z_joist_top(v.ext_d / 2) + 60), ea.x(v.ext_d + 200), ea.y(v.max_h + 60), ["ROOF: 120 mm Kingspan KS1000RW (U=0.15)", "+ 100 mm Rockwool → Est. U = 0.11 W/m²K"], anchor="start", color="#DC2626", size=1.7)
    sh.callout(ea.x(y_pir_r), ea.y(v.max_h * 0.45), ea.x(v.ext_d + 200), ea.y(v.max_h * 0.62), ["WALLS: 50 mm Continuous External PIR (R=2.25)", "+ 100 mm Rockwool → Est. U = 0.20 W/m²K", "(Zero Steel Stud Cold-Bridging — Low Ψ-Value)"], anchor="start", color="#DC2626", size=1.7)
    sh.callout(ea.x(v.ext_d / 2), ea.y(180), ea.x(v.ext_d + 200), ea.y(650), ["FLOOR: 50 mm PIR + 100 mm Rockwool + 3 mm", "Wind-Tight Pest Sheet → Est. U = 0.19 W/m²K"], anchor="start", color="#DC2626", size=1.7)
    sh.callout(ea.x(238), ea.y(v.max_h * 0.50), ea.x(1200), ea.y(v.max_h * 0.50), ["Continuous Warm-Side VCL", "(Taped Laps & Perimeter Seals)"], anchor="start", color="#0284C7", size=1.7)

    win_area = round(v.total_so_glazing_m2 - 4.20, 2)
    cler_tot = round(3 * 2.0 * v.cler_h / 1000.0, 2)
    glaz_pct = round(100.0 * v.total_so_glazing_m2 / v.gia_m2, 1)
    sh.table(
        18, 134, [34, 24, 24, 90, 26, 28, 30],
        ["SAP Element", "Orientation", "Net Area", "Material Layer Stack & λ-Values", "U-Value", "Target L1", "Status"],
        [
            ["Roof (4.0°)", "Upward", f"{v.roof_sloped_m2:.2f} m²", "120 mm QuadCore (0.018) + 100 mm Rockwool (0.038)", "0.11*", "≤ 0.16", "PASS"],
            ["Front Wall", "TBC (Front)", f"{v.front_wall_net_m2:.2f} m²", "50 PIR (0.022) + 12 OSB + 100 RW + VCL + 18 OSB", "0.20", "≤ 0.26", "PASS"],
            ["Rear Wall", "TBC (Rear)", f"{v.rear_wall_m2:.2f} m²", "50 PIR (0.022) + 12 OSB + 100 RW + VCL + 18 OSB", "0.20", "≤ 0.26", "PASS"],
            ["Left Wall", "TBC (Left)", f"{v.side_wall_m2:.2f} m²", "50 PIR (0.022) + 12 OSB + 100 RW + VCL + 18 OSB", "0.20", "≤ 0.26", "PASS"],
            ["Right Wall", "TBC (Right)", f"{v.side_wall_m2:.2f} m²", "50 PIR (0.022) + 12 OSB + 100 RW + VCL + 18 OSB", "0.20", "≤ 0.26", "PASS"],
            ["Susp. Floor", "Exposed", f"{v.gia_m2:.2f} m²", "22 Egger + 50 PIR (0.022) + 100 RW (0.038) + 3mm", "0.19", "≤ 0.18-22", "PASS"],
            ["French Door", "TBC (Front)", "4.20 m²", "Thermally broken alum., Low-E Argon, g ≈ 0.50 TBC", "1.20", "≤ 1.40", "PASS"],
            ["Windows (5×)", "TBC (Front)", f"{win_area:.2f} m²", f"2× Tall (3.81 m²) + 3× Clerestory ({cler_tot:.2f} m²), PAS 24", "1.20", "≤ 1.40", "PASS"],
        ],
        row_h=6.0, header_h=5.8, font_size=1.7, title=f"SAP / Part L Thermal Element Schedule ({v.short_dims}) — CSV: THERMAL_ELEMENTS_SAP.csv", aligns=["start", "center", "end", "start", "center", "center", "center"],
    )

    sh.note_box(
        282, 20, 122, f"SAP Assessor Dossier ({v.short_dims})",
        [
            f"• Heated Floor Area (TFA): {v.gia_m2:.2f} m²",
            f"• Heated Internal Volume: ~{v.int_volume_m3:.1f} m³",
            f"  (Clear height {v.clear_front/1000:.2f} → {v.clear_rear/1000:.2f} m).",
            f"• Total Glazed SO Area: {v.total_so_glazing_m2:.2f} m²",
            f"  ({glaz_pct:.1f}% of TFA — verify Part O solar",
            "  control glazing / external shading if",
            "  Front faces South or West).",
            "• Thermal Bridging (Ψ-Values): Continuous",
            "  50 mm external PIR + 50 mm floor PIR",
            "  eliminates steel-stud cold bridging.",
            "• Hot Water: 80 L electric G3 cylinder.",
            "• Photographic Evidence: Retain dated",
            "  BREL photos of PIR/Rockwool/VCL during",
            "  build for future SAP assessment.",
        ],
        size=1.78, leading=2.92,
    )
    sh.scale_bar(20, 258, 50)
    sh.save(out_dir, "EN-01_Thermal_Envelope_and_Airtightness")

    write_csv(
        out_dir / "THERMAL_ELEMENTS_SAP.csv",
        ["Element", "Orientation", "Net_Area_m2", "Thickness_mm", "Primary_Insulation", "Thermal_Conductivity_WmK", "Est_U_Value_Wm2K", "PartL_Target_Wm2K", "g_Value_or_Notes"],
        [
            ["Roof (4.0 deg)", "Upward", v.roof_sloped_m2, int(155 + v.roof_joist_d), "120mm Kingspan QuadCore + 100mm Rockwool", "0.018 / 0.038", 0.11, 0.16, "Kingspan KS1000RW panel alone U=0.15"],
            ["Front Wall (Cedar)", "TBC (Front)", v.front_wall_net_m2, 256, "50mm Continuous Ext PIR + 100mm Rockwool", "0.022 / 0.038", 0.20, 0.26, f"{v.short_dims} front; zero steel cold-bridge"],
            ["Rear Wall (Steel)", "TBC (Rear)", v.rear_wall_m2, 269, "50mm Continuous Ext PIR + 100mm Rockwool", "0.022 / 0.038", 0.20, 0.26, "Euroclass A1 exterior cladding"],
            ["Left Wall (Steel)", "TBC (Left)", v.side_wall_m2, 269, "50mm Continuous Ext PIR + 100mm Rockwool", "0.022 / 0.038", 0.20, 0.26, "Raked 4.0 deg"],
            ["Right Wall (Steel)", "TBC (Right)", v.side_wall_m2, 269, "50mm Continuous Ext PIR + 100mm Rockwool", "0.022 / 0.038", 0.20, 0.26, "Raked 4.0 deg"],
            ["Suspended Floor", "Exposed (50mm gap)", v.gia_m2, 181, "50mm Rigid PIR + 100mm Rockwool", "0.022 / 0.038", 0.19, 0.20, "3mm wind-tight recycled-plastic pest sheet"],
            ["Central French Door (D1)", "TBC (Front)", 4.20, 70, "Low-E Argon Double Glazed", "—", 1.20, 1.40, "g-value ~0.50 TBC manufacturer cert"],
            ["Front Tall Windows (W1, W2)", "TBC (Front)", 3.81, 70, "Low-E Argon Double Glazed", "—", 1.20, 1.40, "g-value ~0.50 TBC manufacturer cert"],
            [f"Clerestory Windows C1-C3 ({v.tag})", "TBC (Front)", cler_tot, 62, "Low-E Argon Double Glazed", "—", 1.20, 1.40, f"3 x 2000x{int(v.cler_h)}mm; Part O solar check TBC"],
        ],
    )


def build_qs_01(out_dir: Path) -> None:
    v = get_variant()
    sh = A3Sheet(dwg_no="QS-01", title=f"INTERNAL 18 mm OSB3 LAYOUT & MATERIAL TAKE-OFF ({v.tag})", pack_label="Pack 09 — QS / Quantities", scale_text="1:50", status="FOR COST ESTIMATION & TAKE-OFF")

    def sheet_spans(a0: float, a1: float, w: float = 1220.0) -> list[tuple[float, float]]:
        res, cur = [], a0
        while cur < a1 - 0.1:
            nxt = min(cur + w, a1)
            res.append((cur, nxt))
            cur = nxt
        return res

    oy_f = 88.0 if v.max_h <= 3000 else (96.0 if v.max_h <= 3500 else 104.0)
    y_lbl_r = 97.0 if v.max_h <= 3000 else (104.0 if v.max_h <= 3500 else 110.0)
    oy_r = 152.0 if v.max_h <= 3000 else (166.0 if v.max_h <= 3500 else 180.0)
    y_tbl = 164.0 if v.max_h <= 3000 else (176.0 if v.max_h <= 3500 else 186.0)
    rh_tbl = 5.2 if v.max_h <= 3000 else (4.8 if v.max_h <= 3500 else 4.5)

    tier_txt = "TWO-TIER 2440+UPPER" if v.needs_two_tier_osb else "1220 MM MODULE"
    sh.view_title(18, 17, f"Internal 18 mm OSB3 Vertical Sheet Layout — {v.label} ({tier_txt})", "1:50")
    ef = ElevTransform(ox=22.0, oy=oy_f, denom=50, span_h=EXT_W)
    zf_osb = v.z_joist_bot(247.0)
    sh.text(22, 29.0, "FRONT INTERNAL WALL (7 VERTICAL SHEET COLUMNS — CUT AROUND 6 OPENINGS)", size=1.8, weight="bold", fill="#334155")
    for idx, (sx0, sx1) in enumerate(sheet_spans(251, 7749), start=1):
        sh.rect(*ef.rect_mm(sx0, Z_FFL, sx1, zf_osb), fill="url(#hatch-osb)", stroke="#0F172A", sw=0.35)
    if v.needs_two_tier_osb:
        sh.line(ef.x(251), ef.y(Z_FFL + 2440), ef.x(7749), ef.y(Z_FFL + 2440), stroke="#0F172A", sw=0.35)
    for _, _, ox0, ox1, oz0, oz1 in v.front_openings:
        sh.rect(*ef.rect_mm(ox0, oz0, ox1, oz1), fill="#FFFFFF", stroke="#0F172A", sw=0.28)
    sh.rect(*ef.rect_mm(251, Z_FFL, 3000, 376), fill="#FDE68A", stroke="#92400E", sw=0.18, opacity=0.7)
    sh.rect(*ef.rect_mm(5000, Z_FFL, 7749, 376), fill="#FDE68A", stroke="#92400E", sw=0.18, opacity=0.7)

    er = ElevTransform(ox=22.0, oy=oy_r, denom=50, span_h=EXT_W)
    zr_osb = v.z_joist_bot(v.int_y1 + 9.0)
    sh.text(22, y_lbl_r, f"REAR INTERNAL WALL (7 COLUMNS — H={int(zr_osb-Z_FFL)} mm{' — 2-TIER @ 2440' if v.needs_two_tier_osb else ''})", size=1.8, weight="bold", fill="#334155")
    for idx, (sx0, sx1) in enumerate(sheet_spans(251, 7749), start=1):
        sh.rect(*er.rect_mm(sx0, Z_FFL, sx1, zr_osb), fill="url(#hatch-osb)", stroke="#0F172A", sw=0.35)
        lbl = f"R{idx} ({int(sx1-sx0)})" if (sx1 - sx0) > 400 else f"R{idx}"
        sh.text(er.x((sx0 + sx1) / 2), er.y(1400), lbl, size=1.55, weight="bold", fill="#0F172A", anchor="middle", halo=True)
    if v.needs_two_tier_osb:
        sh.line(er.x(251), er.y(Z_FFL + 2440), er.x(7749), er.y(Z_FFL + 2440), stroke="#0F172A", sw=0.35)

    n_side_osb = len(sheet_spans(INT_Y0, v.int_y1))
    side_osb_ox_r = 298.0 if v.ext_d > 4000 else 286.0
    for title, ox_s, flip_s in [(f"LEFT INTERNAL ({n_side_osb} RAKED)", 192.0, True), (f"RIGHT INTERNAL ({n_side_osb} RAKED)", side_osb_ox_r, False)]:
        sh.text(ox_s - 2, 29.0, title, size=1.75, weight="bold", fill="#334155")
        es = ElevTransform(ox_s, oy_f, denom=50, flip_h=flip_s, span_h=v.ext_d)
        for idx, (sy0, sy1) in enumerate(sheet_spans(INT_Y0, v.int_y1), start=1):
            sh.poly([(es.x(sy0), es.y(Z_FFL)), (es.x(sy1), es.y(Z_FFL)), (es.x(sy1), es.y(v.z_joist_bot(sy1))), (es.x(sy0), es.y(v.z_joist_bot(sy0)))], fill="url(#hatch-osb)", stroke="#0F172A", sw=0.35)
            sh.text(es.x((sy0 + sy1) / 2), es.y(1350), f"S{idx}", size=1.65, weight="bold", fill="#0F172A", anchor="middle", halo=True)
        if v.needs_two_tier_osb:
            sh.line(es.x(INT_Y0), es.y(Z_FFL + 2440), es.x(v.int_y1), es.y(Z_FFL + 2440), stroke="#0F172A", sw=0.35)

    sh.text(196, y_lbl_r, "WASHROOM PARTITIONS (FULL-HEIGHT, 838 DOOR)", size=1.75, weight="bold", fill="#334155")
    ew = ElevTransform(ox=196.0, oy=oy_r, denom=50, span_h=2242.0)
    z_p1 = v.z_joist_bot(v.bath_part_front_y0 + 71.0)
    for h0, h1 in sheet_spans(0, 2242):
        sh.rect(*ew.rect_mm(h0, Z_FFL, h1, z_p1), fill="url(#hatch-osb)", stroke="#0F172A", sw=0.35)
    if v.needs_two_tier_osb:
        sh.line(ew.x(0), ew.y(Z_FFL + 2440), ew.x(2242), ew.y(Z_FFL + 2440), stroke="#0F172A", sw=0.3)
    sh.rect(*ew.rect_mm(1262, Z_FFL, 2100, Z_FFL + 1981), fill="#FFFFFF", stroke="#0F172A", sw=0.28)
    sh.text(ew.x(1681), ew.y(1150), "838", size=1.7, weight="bold", fill="#0F172A", anchor="middle")
    ew2 = ElevTransform(ox=260.0, oy=oy_r, denom=50, span_h=1324.0)
    for h0, h1 in sheet_spans(0, 1324):
        sh.poly([(ew2.x(h0), ew2.y(Z_FFL)), (ew2.x(h1), ew2.y(Z_FFL)), (ew2.x(h1), ew2.y(v.z_joist_bot(v.bath_part_front_y0 + 18 + h1))), (ew2.x(h0), ew2.y(v.z_joist_bot(v.bath_part_front_y0 + 18 + h0)))], fill="url(#hatch-osb)", stroke="#0F172A", sw=0.35)
    if v.needs_two_tier_osb:
        sh.line(ew2.x(0), ew2.y(Z_FFL + 2440), ew2.x(1324), ew2.y(Z_FFL + 2440), stroke="#0F172A", sw=0.3)

    # Dynamic Quantities scaled accurately to variant height & depth!
    floor_str_m2 = round((7.710 * (v.str_y1 - STR_Y0) / 1000.0), 1)
    floor_rw_m2 = round(floor_str_m2 * 0.92, 1)
    roof_rw_m2 = round(floor_str_m2 * 0.99, 1)
    ext_wall_net = round(v.front_wall_net_m2 + v.rear_wall_m2 + 2 * v.side_wall_m2, 1)
    rw_total = round(floor_rw_m2 + ext_wall_net + roof_rw_m2, 1)
    pir_total = round(floor_str_m2 + ext_wall_net, 1)
    ext_osb_m2 = round(ext_wall_net * 0.98, 1)
    ext_osb_sheets = math.ceil(ext_osb_m2 * 1.10 / 2.9768)
    bath_part_both = round(2 * (2.242 * ((z_p1 - Z_FFL) / 1000.0) - 0.838 * 1.981) + 2 * (1.324 * ((v.z_joist_bot(v.bath_y0 + 540) - Z_FFL) / 1000.0)), 1)
    int_osb_m2 = round(ext_wall_net * 0.90 + bath_part_both, 1)
    int_osb_sheets = math.ceil(int_osb_m2 * 1.10 / 2.9768)
    batten_lm = round(262.0 * (ext_wall_net / 53.83), 0)
    vcl_m2 = round(ext_wall_net * 1.02, 1)
    steel_clad_m2 = round(v.rear_wall_m2 + 2 * v.side_wall_m2, 2)
    egger_boards = math.ceil(floor_str_m2 * 1.10 / 1.44)
    pest_sheets = math.ceil(v.gea_m2 * 1.10 / 2.9768)
    skirt_lm = round(26.4 + 2.0 * ((v.ext_d - 4000.0) / 1000.0), 1)
    trims_lm = round(8.02 + 2 * (v.roof_sloped_len_mm / 1000.0) + 2 * (v.z_joist_top(v.ext_d - 17) - Z_PEST_T) / 1000.0, 1)

    sh.table(
        18, y_tbl, [52, 74, 28, 32, 68],
        ["Element / Material", "Specification", "Net Qty", "Order (+10%)", f"Procurement Note ({v.short_dims})"],
        [
            ["Ground Screws", "Ø76×1400mm Galv. Helical + Ø140 Flange", f"{v.screw_count} No.", f"{v.screw_count} No.", f"5 × {len(v.screw_ys)} grid (length TBC soil test)"],
            ["Pest-Barrier Sheet", "3 mm Solid Black Recycled Plastic", f"{v.gea_m2:.1f} m²", f"{v.gea_m2*1.1:.1f} m²", f"{pest_sheets}× 2440×1220 sheets under chassis"],
            ["100 mm Rockwool", "Flexi-Slab 0.038 W/mK (Floor/Wall/Roof)", f"{rw_total:.1f} m²", f"{rw_total*1.1:.1f} m²", f"Floor {floor_rw_m2} + Walls {ext_wall_net:.1f} + Roof {roof_rw_m2}"],
            ["50 mm Rigid PIR", "Celotex / Kingspan Foil-Faced (R=2.25)", f"{pir_total:.1f} m²", f"{pir_total*1.1:.1f} m²", f"{math.ceil(pir_total*1.1/2.88)}× 2400×1200 boards"],
            ["22 mm Egger Protect", "P5 T&G Structural Subfloor (2400×600)", f"{floor_str_m2:.1f} m²", f"{floor_str_m2*1.1:.1f} m²", f"{egger_boards}× boards (staggered T&G)"],
            ["12 mm Ext. OSB3", "Structural Sheathing (2440×1220)", f"{ext_osb_m2:.1f} m²", f"{ext_osb_m2*1.1:.1f} m²", f"{ext_osb_sheets}× full 8×4 sheets"],
            ["18 mm Int. OSB3", "Internal Wall & Partition (2440×1220)", f"{int_osb_m2:.1f} m²", f"{int_osb_m2*1.1:.1f} m²", f"{int_osb_sheets}× full 8×4 sheets ({'2-tier' if v.needs_two_tier_osb else '1-tier'})"],
            ["25×50 Timber Battens", "Treated C16 Counter + Cladding Battens", f"{int(batten_lm)} lm", f"{int(batten_lm*1.1)} lm", "Vertical + horizontal 50 mm cavity"],
            ["18×145 mm Skirting", "Plywood Skirting (Z=231..376 mm)", f"{skirt_lm:.1f} lm", f"{skirt_lm*1.1:.1f} lm", "Main room + washroom both sides"],
            ["VCL Membrane", "500-gauge Polythene + Foil Tape", f"{vcl_m2:.1f} m²", f"{vcl_m2*1.15:.1f} m²", "Continuous warm side of external studs"],
        ],
        row_h=rh_tbl, header_h=5.2, font_size=1.68, title=f"Summary Bill of Quantities ({v.short_dims}) — Full CSV: BILL_OF_QUANTITIES.csv", aligns=["start", "start", "end", "end", "start"],
    )

    sh.note_box(
        304, y_lbl_r + 4, 100, f"QS Take-Off Notes ({v.short_dims})",
        [
            "• Quantities scaled accurately to",
            f"  8000×{int(v.ext_d)}×{int(v.max_h)} mm envelope.",
            "• +10% wastage in Order column.",
            f"• OSB3: {'Staggered 2-tier 2440+top' if v.needs_two_tier_osb else 'Single vertical 1220x2440'}",
            "  panels (ceiling unlined).",
            "• Excludes LGSF kit (Pack 03),",
            "  glazing (Pack 05), cladding &",
            "  roof (Pack 06), M&E (Pack 07).",
        ],
        size=1.76, leading=2.9,
    )
    sh.scale_bar(20, 266, 50)
    sh.save(out_dir, "QS-01_OSB3_Panel_Layout_and_Takeoff")

    write_csv(
        out_dir / "BILL_OF_QUANTITIES.csv",
        ["Category", "Item_Description", "Unit", "Net_Quantity", "Wastage_Pct", "Order_Quantity", "Pack_Ref", "Notes"],
        [
            ["Foundations", f"Galvanised Steel Ground Screws (5x{len(v.screw_ys)} grid, length TBC)", "No.", v.screw_count, 0, v.screw_count, "Pack 04 (FD-01)", "Include Ø140 flange brackets & bolts"],
            ["Substructure", f"3mm Recycled-Plastic Pest-Barrier Sheet (8000x{int(v.ext_d)})", "m2", v.gea_m2, 10, round(v.gea_m2 * 1.10, 1), "Pack 02 (BC-03)", f"{pest_sheets} x 2440x1220 sheets"],
            ["Frame", f"LGSF Complete Steel Frame Kit ({v.short_dims}, {int(v.roof_joist_d)}mm roof)", "Kit", 1, 0, 1, "Pack 03 (ST-01..04)", "See LGSF_OPENINGS_AND_MEMBERS.csv"],
            ["Insulation", f"100mm Rockwool Flexi-Slab (0.038 W/mK) — {v.short_dims}", "m2", rw_total, 10, round(rw_total * 1.10, 1), "Pack 08 (EN-01)", f"Floor {floor_rw_m2} + Walls {ext_wall_net} + Roof {roof_rw_m2} m2"],
            ["Insulation", f"50mm Rigid Foil-Faced PIR (R=2.25) — {v.short_dims}", "m2", pir_total, 10, round(pir_total * 1.10, 1), "Pack 08 (EN-01)", f"{math.ceil(pir_total*1.1/2.88)} x 2400x1200 boards"],
            ["Subfloor", "22mm Egger Protect P5 T&G Structural Flooring (2400x600)", "m2", floor_str_m2, 10, round(floor_str_m2 * 1.10, 1), "Pack 02 (BC-03)", f"{egger_boards} full boards + D4 adhesive"],
            ["Sheathing", f"12mm External Structural OSB3 (2440x1220) — {v.short_dims}", "m2", ext_osb_m2, 10, round(ext_osb_m2 * 1.10, 1), "Pack 02 (BC-03)", f"{ext_osb_sheets} full 8x4 sheets"],
            ["Battens", f"25x50mm Treated Timber Counter & Cladding Battens — {v.short_dims}", "lm", int(batten_lm), 10, int(round(batten_lm * 1.10)), "Pack 02 (BC-03)", "50mm ventilated cavity on all 4 walls"],
            ["Cladding", f"20x125mm Vertical Western Red Cedar (Front {v.short_dims})", "m2", v.front_wall_net_m2, 15, round(v.front_wall_net_m2 * 1.15, 2), "Pack 06 (RC-01)", "64 boards + stainless lost-head nails"],
            ["Cladding", f"33mm Euroclass A1 Anthracite Steel (3 Boundary Walls {v.short_dims})", "m2", steel_clad_m2, 10, round(steel_clad_m2 * 1.10, 2), "Pack 06 (RC-01)", f"Rear {v.rear_wall_m2} + Left/Right 2x{v.side_wall_m2} m2"],
            ["Roofing", f"120mm Kingspan QuadCore KS1000RW Panels (8 x 1000 x {int(v.roof_sloped_len_mm)}mm)", "m2", v.roof_sloped_m2, 0, v.roof_sloped_m2, "Pack 06 (RC-01)", "Exact factory cut lengths @ 4.0 deg"],
            ["Roof Trims", "220mm Folded Anthracite Fascia, Verges & Rear Corners", "lm", trims_lm, 5, round(trims_lm * 1.05, 1), "Pack 06 (RC-01)", "Front + 2x Verges + 2x Rear Corners"],
            ["Drainage", "110x75mm Black Box Gutter + Ø68mm RWP + BRE 365 Soakaway", "Lot", 1, 0, 1, "Pack 06 & 07", f"8.0m gutter + downpipe + soakaway ({v.roof_plan_m2} m2 roof)"],
            ["Glazing", f"PAS 24 French Door (1), Egress Win (2), Clerestory 2000x{int(v.cler_h)} (3)", "No.", 6, 0, 6, "Pack 05 (GL-01)", f"Total {v.total_so_glazing_m2:.2f} m2 SO — see GLAZING_SCHEDULE.csv"],
            ["Membrane", f"Warm-Side Vapour Control Layer (VCL) + Tapes ({v.short_dims})", "m2", vcl_m2, 15, round(vcl_m2 * 1.15, 1), "Pack 08 (EN-01)", "Continuous across external wall warm face"],
            ["Internal Lining", f"18mm Structural OSB3 Wall & Partition Sheets ({v.short_dims})", "m2", int_osb_m2, 10, round(int_osb_m2 * 1.10, 1), "Pack 09 (QS-01)", f"{int_osb_sheets} full 8x4 sheets; ceiling unlined"],
            ["Joinery", "838x1981mm Steel Pocket Door Cassette Kit + Flush Door Leaf", "No.", 1, 0, 1, "Pack 03 (ST-04)", "Part M4(1) width + 10mm Part F undercut"],
            ["Joinery", "18x145mm Plywood Skirting (Main Room + Washroom)", "lm", skirt_lm, 10, round(skirt_lm * 1.10, 1), "Pack 09 (QS-01)", "50mm clear below front window sills"],
            ["M&E / Hot Water", "80L Horizontal G3 Unvented Cylinder + Part P/F First Fix", "Lot", 1, 0, 1, "Pack 07 (ME-01/02)", "LD2 alarms, 15 L/s fan, Ø125 sleeve & SWA feed"],
        ],
    )


def build_nc_01(out_dir: Path) -> None:
    v = get_variant()
    sh = A3Sheet(dwg_no="NC-01", title=f"NEIGHBOUR CONSULTATION & PROPERTY RECORD ({v.tag})", pack_label="Pack 10 — Neighbours & Record", scale_text="1:200 & 1:100", status="FOR INFORMATION & PROPERTY RECORD")
    sh.view_title(18, 20, "Clear Boundary Setback Summary (Zero Encroachment)", "1:200")
    tf = PlanTransform(ox=48.0, oy=100.0 if v.ext_d > 4000 else 96.0, denom=200)
    sh.rect(*tf.rect_mm(-1000, -3000, 9000, v.bound_rear), fill="#F7FAF5", stroke="#DC2626", sw=0.4)
    sh.rect(*tf.rect_mm(0, 0, EXT_W, v.ext_d), fill="#C48850", stroke="#0F172A", sw=0.35, opacity=0.35)
    sh.rect(*tf.rect_mm(0, v.ext_d, EXT_W, v.y_gutter_out), fill="#1E293B", stroke="#0F172A", sw=0.2)
    sh.text(tf.x(4000), tf.y(v.ext_d * 0.56), f"GARDEN WORKSHOP & GYM ({v.short_dims})", size=2.0, weight="bold", fill="#0F172A", anchor="middle")
    sh.text(tf.x(4000), tf.y(v.ext_d * 0.34), f"8.0 m × {v.ext_d/1000:.1f} m  |  100% Within Applicant's Plot", size=1.75, fill="#334155", anchor="middle")
    sh.dim_h(tf.x(-1000), tf.x(0), tf.y(-1100), tf.y(0), tf.y(0), "1.00 m", text_dy=2.8, color="#15803D", font_size=1.8)
    sh.dim_h(tf.x(0), tf.x(8000), tf.y(-1100), tf.y(0), tf.y(0), "8.00 m", text_dy=2.8, font_size=1.8)
    sh.dim_h(tf.x(8000), tf.x(9000), tf.y(-1100), tf.y(0), tf.y(0), "1.00 m", text_dy=2.8, color="#15803D", font_size=1.8)
    sh.dim_v(tf.y(v.bound_rear), tf.y(v.y_gutter_out), tf.x(-2100), tf.x(0), tf.x(0), "0.89 m GUTTER", text_dx=-1.4, color="#15803D", font_size=1.7)
    sh.dim_v(tf.y(v.bound_rear), tf.y(v.ext_d), tf.x(9800), tf.x(8000), tf.x(8000), "1.00 m WALL", text_dx=2.5, color="#15803D", font_size=1.7)
    sh.text(tf.x(4000), tf.y(v.bound_rear + 450), "REAR BOUNDARY — ZERO OVERHANG OR RAINWATER RUN-OFF", size=1.75, weight="bold", fill="#15803D", anchor="middle")

    sh.view_title(18, 126, f"Height & Finish Summary — {v.label}", "1:100")
    from generate_packs_1_to_3 import _draw_front_elevation_100, _draw_side_elevation_100
    _draw_front_elevation_100(sh, ox=34.0, oy=198.0, denom=100, show_dims=True)
    sh.text(74, 214, "FRONT (GARDEN) ELEVATION — WESTERN RED CEDAR (ALL WINDOWS FACE OWN GARDEN)", size=1.7, weight="bold", fill="#334155", anchor="middle")
    _draw_side_elevation_100(sh, ox=160.0 if v.ext_d > 4000 else 168.0, oy=198.0, side="right", denom=100)
    sh.text(192, 214, f"SIDE PROFILE — TAPERS TO {v.rear_eaves/1000:.2f} m AT REAR", size=1.7, weight="bold", fill="#334155", anchor="middle")

    sh.note_box(
        244, 20, 160, f"Key Reassurances for Adjoining Neighbours ({v.short_dims})",
        [
            "1. Zero Boundary Encroachment: Walls sit a full 1.00 m (1000 mm) inside Left, Right,",
            "   and Rear boundaries. Even the rear rainwater gutter stays 0.89 m (890 mm) clear.",
            f"2. Monopitch Height Profile: Roof slopes away from the garden from {v.max_h/1000:.2f} m at",
            f"   the front down to {v.rear_eaves/1000:.2f} m at the rear boundary (4.0° pitch).",
            "3. Complete Privacy: ZERO windows or doors on the Left, Right, or Rear elevations.",
            "   All glazing faces strictly into the applicant's own garden.",
            "4. Non-Combustible Fire-Safe Boundaries: All three boundary-facing walls are clad",
            "   in Euroclass A1 non-combustible Anthracite Grey steel.",
            f"5. Clean, Quiet & Root-Friendly Construction: Installed on {v.screw_count} screw piles (no noisy",
            "   deep concrete trench excavation or damage to shared boundary tree roots).",
            "6. Controlled Surface Water: All roof rainwater drains into an on-site soakaway",
            "   ≥ 5.0 m away — zero run-off towards neighbouring gardens.",
        ],
        size=1.82, leading=3.05, fill="#F0FDF4", accent="#15803D",
    )

    sh.table(
        244, 118, [48, 36, 76], ["Document / Certificate", "Issuing Body", "Status / Purpose for Conveyancing & Insurance"],
        [
            ["Planning / LDC Decision", "Local Council", "[ ] Attach approval notice & stamped PL-01..PL-04"],
            ["Building Control Cert.", "Council / RBCA", "[ ] Attach Full Plans Approval & Completion Cert."],
            ["Part A Structural Calcs", "LGSF SE", "[ ] Attach Eurocode 3 steel & ground screw calcs"],
            ["Part P Electrical (EIC)", "NICEIC / NAPIT", "[ ] Mandatory electrical safety certificate"],
            ["Part G3 Hot Water", "G3 Installer", "[ ] Unvented 80 L cylinder benchmark & notification"],
            ["Glazing / PAS 24 Cert.", "FENSA / Certass", "[ ] Part K safety glass, Part L U=1.2 & PAS 24"],
            ["Thermal Photo Record", "Contractor", "[ ] BREL dated photos of PIR/Rockwool/VCL wrap"],
        ],
        row_h=6.0, header_h=5.6, font_size=1.72, title="Property Conveyancing, Lender & Home Insurer Record Checklist",
    )

    sh.scale_bar(20, 258, 100)
    sh.scale_bar(92, 258, 200)
    sh.north_arrow(174, 260, r=7.0, label="N (TBC)")
    sh.save(out_dir, "NC-01_Neighbour_and_Property_Record")


def build_packs_4_to_10(base_dir: Path) -> None:
    build_fd_01(base_dir / "04-foundations-groundscrews")
    build_gl_01(base_dir / "05-glazing-doors")
    build_rc_01(base_dir / "06-roofing-cladding")
    build_me_01(base_dir / "07-mep-drainage")
    build_me_02(base_dir / "07-mep-drainage")
    build_en_01(base_dir / "08-energy-sap")
    build_qs_01(base_dir / "09-quantities-tendering")
    build_nc_01(base_dir / "10-neighbour-conveyancing")
