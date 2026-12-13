"""
Generate Drawing Packs 1, 2, and 3 for the currently active HeightVariant (3.0m / 3.5m / 4.0m):
  Pack 1 (01-planning):          PL-01, PL-02, PL-03, PL-04
  Pack 2 (02-building-control):  BC-01, BC-02, BC-03, BC-04
  Pack 3 (03-lgsf-manufacturer): ST-01, ST-02, ST-03, ST-04 + LGSF_OPENINGS_AND_MEMBERS.csv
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
    FLOOR_JOIST_XS,
    FW_Y0,
    FW_Y1,
    INT_X0,
    INT_X1,
    INT_Y0,
    INT_Y1,
    POCKET_DOOR_H,
    POCKET_DOOR_X0,
    POCKET_DOOR_X1,
    PlanTransform,
    REAR_STUD_XS,
    ROOF_SLOPE,
    RW_Y0,
    RW_Y1,
    SCREW_XS,
    SCREW_YS,
    SIDE_STUD_YS,
    STR_X0,
    STR_X1,
    STR_Y0,
    STR_Y1,
    Y_GUTTER_OUT,
    Y_ROOF_OVERHANG,
    Z_FFL,
    Z_JOIST_T,
    Z_LHEAD,
    Z_PEST_T,
    Z_PIR_T,
    Z_SCREW_T,
    Z_SKIRT_T,
    Z_WSILL,
    draw_unfurnished_shell_plan,
    get_variant,
    write_csv,
    z_joist_bot,
    z_joist_top,
    z_roof_top,
)


# ==============================================================================
# PACK 1: LOCAL COUNCIL — PLANNING PERMISSION
# ==============================================================================
def build_pl_01(out_dir: Path) -> None:
    v = get_variant()
    sh = A3Sheet(
        dwg_no="PL-01",
        title=f"PROPOSED SITE / BLOCK PLAN & OS LOCATION ({v.tag})",
        pack_label="Pack 01 — Planning",
        scale_text="1:200 & 1:1250",
        status="FOR PLANNING",
    )

    sh.view_title(18, 22, "Proposed Site / Block Plan", "1:200")
    tf = PlanTransform(ox=78.0, oy=106.0, denom=200)

    px0, py0, pw, ph = tf.rect_mm(-1000, -14000, 9000, v.bound_rear)
    sh.rect(px0, py0, pw, ph, fill="#F7FAF5", stroke="none", sw=0)

    sh.text(tf.x(4000), tf.y(-2500), "EXISTING REAR GARDEN", size=1.9, fill="#4B5563", anchor="middle")
    sh.text(tf.x(4000), tf.y(-3150), "(TBC ON SITE SURVEY)", size=1.65, fill="#6B7280", anchor="middle")

    sk_x, sk_y, sk_w, sk_h = tf.rect_mm(1000, -7200, 2600, -5600)
    sh.rect(sk_x, sk_y, sk_w, sk_h, fill="#DBEAFE", stroke="#1D4ED8", sw=0.25, dash="1.5,1.0")
    sh.text(sk_x + sk_w / 2, sk_y + sk_h / 2 + 0.7, "SOAKAWAY", size=1.6, weight="bold", fill="#1E40AF", anchor="middle")
    sh.text(sk_x + sk_w / 2, sk_y + sk_h + 2.8, "BRE 365 (≥5.0m)", size=1.6, fill="#1E40AF", anchor="middle")
    sh.poly([(tf.x(150), tf.y(v.ext_d + 55)), (tf.x(-450), tf.y(v.ext_d + 55)), (tf.x(-450), tf.y(-6400)), (tf.x(1000), tf.y(-6400))], fill="none", stroke="#2563EB", sw=0.25, dash="2.0,1.0", close=False)
    sh.dim_v(tf.y(0), tf.y(-5600), tf.x(7400), tf.x(2600), tf.x(2600), "≥ 5000 (TBC)", text_dx=-1.6, color="#1D4ED8", font_size=1.75)

    hx, hy, hw, hh = tf.rect_mm(-400, -14000, 8400, -11200)
    sh.rect(hx, hy, hw, hh, fill="#E5E7EB", stroke="#4B5563", sw=0.3, dash="2.5,1.2")
    sh.text(tf.x(4000), hy + hh / 2 - 0.8, "EXISTING MAIN DWELLING", size=1.9, weight="bold", fill="#374151", anchor="middle")
    sh.text(tf.x(4000), hy + hh / 2 + 2.4, "(DISTANCE & FOOTPRINT TBC)", size=1.65, fill="#4B5563", anchor="middle")
    sh.dim_v(tf.y(0), tf.y(-11200), tf.x(9800), tf.x(8000), tf.x(8400), "DIST. TO HOUSE (TBC)", text_dx=2.8, color="#475569", font_size=1.85)

    rx0, ry0, rw, rh = tf.rect_mm(-1000, -14000, 9000, v.bound_rear)
    sh.rect(rx0, ry0, rw, rh, fill="none", stroke="#DC2626", sw=0.55)
    sh.text(rx0 + 1.5, ry0 - 1.5, "RED LINE — APPLICATION SITE BOUNDARY (TBC)", size=1.85, weight="bold", fill="#DC2626")

    bx, by, bw, bh = tf.rect_mm(0, 0, EXT_W, v.ext_d)
    sh.rect(bx, by, bw, bh, fill="#94A3B8", stroke="#0F172A", sw=0.45)
    gx, gy, gw, gh = tf.rect_mm(0, v.ext_d, EXT_W, v.y_gutter_out)
    sh.rect(gx, gy, gw, gh, fill="#CBD5E1", stroke="#1E293B", sw=0.22, dash="1.4,0.8")
    sh.text(tf.x(4000), tf.y(v.ext_d * 0.56), f"PROPOSED WORKSHOP ({v.short_dims})", size=2.0, weight="bold", fill="#0F172A", anchor="middle", halo=True)
    sh.text(tf.x(4000), tf.y(v.ext_d * 0.34), f"8000 × {int(v.ext_d)} mm ({v.gea_m2:.2f} m² GEA)", size=1.75, fill="#0F172A", anchor="middle", halo=True)

    sh.dim_h(tf.x(BOUND_L), tf.x(0), tf.y(-900), tf.y(0), tf.y(0), "1000", text_dy=3.1, color="#DC2626", font_size=1.9)
    sh.dim_h(tf.x(0), tf.x(EXT_W), tf.y(-900), tf.y(0), tf.y(0), "8000", text_dy=3.1, color="#0F172A", font_size=1.9)
    sh.dim_h(tf.x(EXT_W), tf.x(BOUND_R), tf.y(-900), tf.y(0), tf.y(0), "1000", text_dy=3.1, color="#DC2626", font_size=1.9)
    sh.dim_v(tf.y(v.bound_rear), tf.y(v.y_gutter_out), tf.x(-2200), tf.x(0), tf.x(0), "890 GUTTER", text_dx=-1.4, color="#DC2626", font_size=1.75)
    sh.dim_v(tf.y(v.ext_d), tf.y(0), tf.x(-2200), tf.x(0), tf.x(0), f"{int(v.ext_d)}", text_dx=-1.4, color="#0F172A", font_size=1.9)
    sh.dim_v(tf.y(v.bound_rear), tf.y(v.ext_d), tf.x(9800), tf.x(8000), tf.x(8000), "1000 WALL", text_dx=2.6, color="#DC2626", font_size=1.75)

    sh.text(tf.x(-1000) - 1.5, tf.y(v.ext_d * 0.55), "LEFT BOUNDARY", size=1.75, weight="bold", fill="#DC2626", anchor="middle", rotate=-90)
    sh.text(tf.x(9000) + 2.8, tf.y(v.ext_d * 0.55), "RIGHT BOUNDARY", size=1.75, weight="bold", fill="#DC2626", anchor="middle", rotate=-90)
    sh.text(tf.x(4000), tf.y(v.bound_rear) - 4.5, f"REAR BOUNDARY (Y = +{int(v.bound_rear)})", size=1.85, weight="bold", fill="#DC2626", anchor="middle")

    sh.view_title(225, 22, "OS Location Plan Placeholder", "1:1250")
    sh.rect(225, 32, 178, 112, fill="#F8FAFC", stroke="#334155", sw=0.4, dash="3.0,1.5")
    sh.line(225, 32, 403, 144, stroke="#E2E8F0", sw=0.2)
    sh.line(403, 32, 225, 144, stroke="#E2E8F0", sw=0.2)
    sh.rect(256, 66, 116, 44, fill="#FFFFFF", stroke="#64748B", sw=0.3)
    sh.text(314, 77, "INSERT LICENSED ORDNANCE SURVEY 1:1250 EXTRACT", size=2.6, weight="bold", fill="#0F172A", anchor="middle")
    sh.text_lines(
        314, 83,
        [
            "Mandatory UK Planning Portal Validation Requirement:",
            "• Minimum 1:1250 scale centred on application site (up-to-date OS MasterMap)",
            "• Show at least two named roads and surrounding properties",
            "• Edge application site in RED and other owned land in BLUE",
            "• Confirm true North arrow & OS Licence Number prior to submission",
        ],
        size=1.95, leading=3.1, fill="#334155", anchor="middle",
    )

    sh.note_box(
        225, 152, 178,
        f"Planning Site & Boundary Notes ({v.label})",
        [
            "1. Proposed Use: Detached Hobby Workshop & Home Gym strictly incidental to main dwelling.",
            f"2. External Footprint: 8000 × {int(v.ext_d)} mm ({v.gea_m2:.2f} m² GEA); Internal GIA: {v.gia_m2:.2f} m² ({'< 30 m²' if v.gia_m2 < 30 else '> 30 m² Mandatory BC'}).",
            "3. Boundary Setbacks: 1000 mm clear to Left, Right & Rear walls; 890 mm clear from rear gutter.",
            "4. Zero Boundary Encroachment: No eaves, fascia, gutter or foundation crosses site boundaries.",
            f"5. Maximum Height: {int(v.max_h)} mm at front edge, sloping 4.0° down to {int(v.rear_eaves)} mm at rear boundary.",
            "6. Non-Combustible Boundary Walls: Left, Right & Rear clad in Euroclass A1 Anthracite steel.",
            "7. Surface Water: Rear gutter routed via Ø68 mm downpipe to BRE 365 soakaway (≥ 5.0 m clear).",
            "8. Site Survey TBC: Confirm true North, exact distance to main house & ground levels before issue.",
        ],
        size=1.85, leading=2.85,
    )

    sh.scale_bar(20, 258, 200)
    sh.north_arrow(110, 260, r=7.5, label="N (TBC)")
    sh.note_box(
        135, 244, 142, "Legend",
        [
            "Red Solid Line: Application Site Boundary (TBC)",
            "Dashed Blue Line: Surface Water Drainage to Soakaway",
            f"Grey Block: Outbuilding 8000 × {int(v.ext_d)} × {int(v.max_h)} mm",
            "Dashed Perimeter at Rear: 45 mm Overhang + 110 mm Gutter",
        ],
        size=1.8, leading=2.7, accent="#334155",
    )
    sh.save(out_dir, "PL-01_Site_Block_Plan")


def build_pl_02(out_dir: Path) -> None:
    v = get_variant()
    sh = A3Sheet(
        dwg_no="PL-02",
        title=f"PROPOSED UNFURNISHED FLOOR & ROOF PLAN ({v.tag})",
        pack_label="Pack 01 — Planning",
        scale_text="1:50 & 1:100",
        status="FOR PLANNING",
    )

    sh.view_title(18, 22, f"Proposed Floor Plan — {v.label} (Unfurnished Incidental Use)", "1:50")
    tf = PlanTransform(ox=54.0, oy=202.0 if v.ext_d > 4000 else 192.0, denom=50)
    draw_unfurnished_shell_plan(sh, tf, show_boundaries=True, show_openings=True, show_wall_layers=False, show_pocket_door=True)

    sh.text(tf.x(5100), tf.y(v.int_y1 * 0.56), "HOBBY WORKSHOP & HOME GYM", size=3.1, weight="bold", fill="#0F172A", anchor="middle")
    sh.text(tf.x(5100), tf.y(v.int_y1 * 0.46), "(Incidental to Main Dwelling — Open Unfurnished Floor)", size=2.0, fill="#475569", anchor="middle")
    sh.text(tf.x(5100), tf.y(v.int_y1 * 0.36), f"Main Space: {v.workshop_m2:.2f} m²   |   FFL +0.231 m", size=2.1, weight="bold", fill="#1E293B", anchor="middle")
    sh.text(tf.x(5100), tf.y(v.int_y1 * 0.27), f"Ceiling: Exposed {int(v.roof_joist_d)} mm Joists (H = {v.clear_front/1000:.2f}m → {v.clear_rear/1000:.2f}m)", size=1.85, fill="#475569", anchor="middle")

    sh.text(tf.x(1320), tf.y(v.bath_y0 + 700), "WASHROOM / WC", size=2.2, weight="bold", fill="#0F172A", anchor="middle")
    sh.text(tf.x(1320), tf.y(v.bath_y0 + 430), "2100 × 1200 mm", size=1.85, fill="#334155", anchor="middle")
    sh.text(tf.x(1320), tf.y(v.bath_y0 + 180), "2.52 m² (Full-H Part.)", size=1.8, weight="bold", fill="#334155", anchor="middle")

    sh.callout(tf.x(1950), tf.y(v.bath_part_front_y0 + 70), tf.x(2800), tf.y(v.bath_part_front_y0 + 390), ["838 × 1981 mm Pocket Sliding Door", "(Part M4(1) Width, 10 mm Undercut)"], anchor="start", size=1.8)

    sh.dim_h(tf.x(BOUND_L), tf.x(0), tf.y(-1250), tf.y(0), tf.y(0), "1000", text_dy=3.0, color="#DC2626")
    sh.dim_h(tf.x(0), tf.x(EXT_W), tf.y(-1250), tf.y(0), tf.y(0), "8000 OVERALL EXTERNAL", text_dy=3.0, color="#0F172A")
    sh.dim_h(tf.x(EXT_W), tf.x(BOUND_R), tf.y(-1250), tf.y(0), tf.y(0), "1000", text_dy=3.0, color="#DC2626")
    sh.dim_h(tf.x(0), tf.x(1000), tf.y(-600), tf.y(0), tf.y(0), "1000", text_dy=-1.1, font_size=1.75)
    sh.dim_h(tf.x(1000), tf.x(2000), tf.y(-600), tf.y(0), tf.y(0), "1000 W1", text_dy=-1.1, font_size=1.75)
    sh.dim_h(tf.x(2000), tf.x(3000), tf.y(-600), tf.y(0), tf.y(0), "1000", text_dy=-1.1, font_size=1.75)
    sh.dim_h(tf.x(3000), tf.x(5000), tf.y(-600), tf.y(0), tf.y(0), "2000 FRENCH DOOR", text_dy=-1.1, font_size=1.75)
    sh.dim_h(tf.x(5000), tf.x(6000), tf.y(-600), tf.y(0), tf.y(0), "1000", text_dy=-1.1, font_size=1.75)
    sh.dim_h(tf.x(6000), tf.x(7000), tf.y(-600), tf.y(0), tf.y(0), "1000 W2", text_dy=-1.1, font_size=1.75)
    sh.dim_h(tf.x(7000), tf.x(8000), tf.y(-600), tf.y(0), tf.y(0), "1000", text_dy=-1.1, font_size=1.75)

    sh.dim_v(tf.y(v.ext_d), tf.y(0), tf.x(-600), tf.x(0), tf.x(0), f"{int(v.ext_d)} OVERALL", text_dx=-1.4, color="#0F172A")
    sh.dim_v(tf.y(v.bound_rear), tf.y(v.y_gutter_out), tf.x(-600), tf.x(0), tf.x(0), "890 GUTTER", text_dx=-1.4, color="#DC2626", font_size=1.7)
    sh.dim_v(tf.y(v.bound_rear), tf.y(v.ext_d), tf.x(8550), tf.x(8000), tf.x(8000), "1000 WALL", text_dx=2.5, color="#DC2626", font_size=1.7)
    sh.dim_v(tf.y(v.int_y1), tf.y(INT_Y0), tf.x(7350), tf.x(INT_X1), tf.x(INT_X1), f"{int(v.int_d)} INT.", text_dx=-1.3, color="#334155", font_size=1.8)
    sh.dim_h(tf.x(INT_X0), tf.x(INT_X1), tf.y(580), tf.y(INT_Y0), tf.y(INT_Y0), f"7462 INTERNAL CLEAR (GIA = {v.gia_m2:.2f} m²)", text_dy=-1.1, color="#334155", font_size=1.8)

    sh.text(tf.x(4000), tf.y(v.bound_rear) - 2.2, f"REAR SITE BOUNDARY (Y = +{int(v.bound_rear)})", size=1.85, weight="bold", fill="#DC2626", anchor="middle")
    sh.text(tf.x(BOUND_L) - 2.0, tf.y(v.ext_d / 2), "LEFT BOUNDARY", size=1.75, weight="bold", fill="#DC2626", anchor="middle", rotate=-90)
    sh.text(tf.x(BOUND_R) + 3.0, tf.y(v.ext_d / 2), "RIGHT BOUNDARY", size=1.75, weight="bold", fill="#DC2626", anchor="middle", rotate=-90)

    sh.view_title(272, 22, "Proposed Roof Plan", "1:100")
    rt = PlanTransform(ox=292.0, oy=108.0, denom=100)
    sh.poly([(rt.x(-1000), rt.y(0)), (rt.x(-1000), rt.y(v.bound_rear)), (rt.x(9000), rt.y(v.bound_rear)), (rt.x(9000), rt.y(0))], fill="none", stroke="#DC2626", sw=0.3, dash="3.5,1.5,0.7,1.5", close=False)
    rx, ry, rw, rh = rt.rect_mm(0, 0, EXT_W, v.y_roof_overhang)
    sh.rect(rx, ry, rw, rh, fill="url(#hatch-roof-rib)", stroke="#0F172A", sw=0.4)
    for i in range(1, 8):
        sh.line(rt.x(i * 1000), rt.y(0), rt.x(i * 1000), rt.y(v.y_roof_overhang), stroke="#94A3B8", sw=0.16)
    gx, gy, gw, gh = rt.rect_mm(0, v.ext_d, EXT_W, v.y_gutter_out)
    sh.rect(gx, gy, gw, gh, fill="#1E293B", stroke="#0F172A", sw=0.25)
    sh.circle(rt.x(154), rt.y(v.ext_d + 54), 0.75, fill="#FFFFFF", stroke="#0F172A", sw=0.25)
    sh.line(rt.x(4000), rt.y(650), rt.x(4000), rt.y(v.ext_d - 650), stroke="#FFFFFF", sw=0.55, marker_end="arrow-end")
    drop_mm = int(round(v.max_h - v.rear_eaves))
    sh.text(rt.x(4000), rt.y(v.ext_d / 2), f"FALL 4.0° (-{drop_mm} mm)", size=2.0, weight="bold", fill="#0F172A", anchor="middle", halo=True)
    sh.text(rt.x(4000), rt.y(v.ext_d + 600), "110 mm BLACK GUTTER (890 mm TO REAR BOUNDARY)", size=1.65, weight="bold", fill="#DC2626", anchor="middle", halo=True)
    sh.dim_h(rt.x(0), rt.x(EXT_W), rt.y(-650), rt.y(0), rt.y(0), "8000", text_dy=2.8, font_size=1.8)
    sh.dim_v(rt.y(v.y_roof_overhang), rt.y(0), rt.x(8600), rt.x(8000), rt.x(8000), f"{int(v.y_roof_overhang)}", text_dx=2.5, font_size=1.8)
    sh.text(292, 121, "Kingspan QuadCore KS1000RW (Anthracite Black, 8 × 1000 mm panels)", size=1.8, fill="#334155")
    sh.text(292, 124.2, f"Drained Roof Plan Area: {v.roof_plan_m2:.2f} m²  |  RWP Ø68 mm at Rear-Left Corner", size=1.8, weight="bold", fill="#0F172A")

    sh.table(
        272, 134, [56, 36, 40],
        ["Metric", "Value", "Regulatory Note"],
        [
            ["External Footprint (GEA)", f"{v.gea_m2:.2f} m²", f"8000 × {int(v.ext_d)} mm"],
            ["Gross Internal Area (GIA)", f"{v.gia_m2:.2f} m²", f"{'< 30 m²' if v.gia_m2 < 30 else '> 30 m² BC'} (7462×{int(v.int_d)})"],
            ["Main Workshop & Gym", f"{v.workshop_m2:.2f} m²", "Open Unfurnished"],
            ["Washroom / WC", "2.52 m²", "2100 × 1200 mm"],
            ["Drained Roof Plan Area", f"{v.roof_plan_m2:.2f} m²", f"8000 × {int(v.y_roof_overhang)} (H3)"],
            ["Max Roof Height (Front)", f"{int(v.max_h)} mm", f"+{v.max_h/1000:.3f} m above GL"],
            ["Rear Eaves Height", f"{int(v.rear_eaves)} mm", "4.0° Single Pitch"],
            ["Clerestory Windows (3×)", f"2000 × {int(v.cler_h)}", f"{int(v.transom_h)} mm Transom"],
            ["Boundary Setbacks", "1000 / 890", "Walls / Rear Gutter"],
        ],
        row_h=5.0, header_h=5.4, font_size=1.78, title=f"Schedule of Areas & Heights ({v.short_dims})", aligns=["start", "end", "start"],
    )

    sh.scale_bar(20, 258, 50)
    sh.scale_bar(92, 258, 100)
    sh.north_arrow(172, 260, r=7.0, label="N (TBC)")
    sh.save(out_dir, "PL-02_Proposed_Floor_and_Roof_Plan")


def _draw_front_elevation_100(sh: A3Sheet, ox: float, oy: float, denom: int = 100, show_dims: bool = True) -> None:
    v = get_variant()
    et = ElevTransform(ox, oy, denom, span_h=EXT_W)
    sh.rect(et.x(-1300), et.y(0), (EXT_W + 2600) * et.s, 4.0, fill="url(#hatch-earth)", stroke="none", sw=0)
    sh.line(et.x(-1300), et.y(0), et.x(9300), et.y(0), stroke="#0F172A", sw=0.45)

    for bx, lbl in [(BOUND_L, "LEFT BOUNDARY"), (BOUND_R, "RIGHT BOUNDARY")]:
        sh.line(et.x(bx), et.y(0), et.x(bx), et.y(v.max_h + 300), stroke="#DC2626", sw=0.3, dash="3.5,1.4,0.7,1.4")
        sh.text(et.x(bx) + (-1.5 if bx < 0 else 2.4), et.y(1250), lbl, size=1.5, weight="bold", fill="#DC2626", anchor="middle", rotate=-90)

    for sx in SCREW_XS:
        x, y, w, h = et.rect_mm(sx - 50, 0, sx + 50, Z_SCREW_T)
        sh.rect(x, y, w, h, fill="#64748B", stroke="#1E293B", sw=0.16)

    # Cedar facade below 220mm fascia
    x, y, w, h = et.rect_mm(0, Z_PEST_T, EXT_W, v.fascia_bot_front)
    sh.rect(x, y, w, h, fill="url(#hatch-cedar)", stroke="#0F172A", sw=0.35)

    # 220mm Anthracite Black Front Fascia
    x, y, w, h = et.rect_mm(-12, v.fascia_bot_front, EXT_W + 12, v.max_h)
    sh.rect(x, y, w, h, fill="#1F242B", stroke="#0F172A", sw=0.35)

    for oid, _, ox0, ox1, oz0, oz1 in v.front_openings:
        fx, fy, fw, fh = et.rect_mm(ox0, oz0, ox1, oz1)
        sh.rect(fx, fy, fw, fh, fill="#2B2E33", stroke="#0F172A", sw=0.28)
        m = 55.0 if oid in ("D1", "W1", "W2") else 45.0
        if oid == "D1":
            mid = (ox0 + ox1) / 2.0
            for lx0, lx1 in [(ox0 + m, mid - 30), (mid + 30, ox1 - m)]:
                gx, gy, gw, gh = et.rect_mm(lx0 + 40, oz0 + 110, lx1 - 40, oz1 - 95)
                sh.rect(gx, gy, gw, gh, fill="#CFE4F2", stroke="#1E293B", sw=0.18)
            sh.line(et.x(mid), et.y(oz0), et.x(mid), et.y(oz1), stroke="#0F172A", sw=0.25)
        else:
            gx, gy, gw, gh = et.rect_mm(ox0 + m, oz0 + m, ox1 - m, oz1 - m)
            sh.rect(gx, gy, gw, gh, fill="#CFE4F2", stroke="#1E293B", sw=0.18)
            if oid in ("W1", "W2"):
                sh.poly([(gx, gy), (gx + gw, gy + gh / 2.0), (gx, gy + gh)], fill="none", stroke="#334155", sw=0.14, dash="1.0,0.8", close=False)

    if show_dims:
        sh.level_marker(et.x(EXT_W) + 1.5, et.y(v.max_h), f"+{v.max_h/1000:.3f} MAX", side="right")
        sh.level_marker(et.x(EXT_W) + 1.5, et.y(Z_LHEAD), "+2.331 HEAD", side="right")
        sh.level_marker(et.x(EXT_W) + 1.5, et.y(Z_FFL), "+0.231 FFL", side="right")
        sh.level_marker(et.x(EXT_W) + 1.5, et.y(0), "±0.000 GL", side="right")
        sh.dim_h(et.x(BOUND_L), et.x(0), et.y(-650), et.y(0), et.y(0), "1000", text_dy=2.8, color="#DC2626", font_size=1.7)
        sh.dim_h(et.x(0), et.x(EXT_W), et.y(-650), et.y(0), et.y(0), "8000", text_dy=2.8, font_size=1.8)
        sh.dim_h(et.x(EXT_W), et.x(BOUND_R), et.y(-650), et.y(0), et.y(0), "1000", text_dy=2.8, color="#DC2626", font_size=1.7)


def _draw_rear_elevation_100(sh: A3Sheet, ox: float, oy: float, denom: int = 100) -> None:
    v = get_variant()
    et = ElevTransform(ox, oy, denom, flip_h=True, span_h=EXT_W)
    sh.rect(et.x(9300), et.y(0), (EXT_W + 2600) * et.s, 4.0, fill="url(#hatch-earth)", stroke="none", sw=0)
    sh.line(et.x(9300), et.y(0), et.x(-1300), et.y(0), stroke="#0F172A", sw=0.45)

    for bx, lbl in [(BOUND_R, "RIGHT BOUNDARY"), (BOUND_L, "LEFT BOUNDARY")]:
        sh.line(et.x(bx), et.y(0), et.x(bx), et.y(v.rear_eaves + 350), stroke="#DC2626", sw=0.3, dash="3.5,1.4,0.7,1.4")
        sh.text(et.x(bx) + (-1.6 if bx == BOUND_R else 2.5), et.y(1400), lbl, size=1.5, weight="bold", fill="#DC2626", anchor="middle", rotate=-90)

    for sx in SCREW_XS:
        x, y, w, h = et.rect_mm(sx - 50, 0, sx + 50, Z_SCREW_T)
        sh.rect(x, y, w, h, fill="#64748B", stroke="#1E293B", sw=0.16)

    z_rclad = v.z_joist_top(v.ext_d)
    x, y, w, h = et.rect_mm(0, Z_PEST_T, EXT_W, z_rclad)
    sh.rect(x, y, w, h, fill="url(#hatch-anth-rib)", stroke="#0F172A", sw=0.35)
    x, y, w, h = et.rect_mm(0, z_rclad, EXT_W, v.rear_eaves)
    sh.rect(x, y, w, h, fill="#1F242B", stroke="#0F172A", sw=0.35)
    x, y, w, h = et.rect_mm(0, v.gutter_z0, EXT_W, v.gutter_z1)
    sh.rect(x, y, w, h, fill="#111827", stroke="#0F172A", sw=0.3)
    x, y, w, h = et.rect_mm(120, 50, 188, v.gutter_z0)
    sh.rect(x, y, w, h, fill="#111827", stroke="#0F172A", sw=0.22)
    x, y, w, h = et.rect_mm(1625, 2256, 1775, 2406)
    sh.rect(x, y, w, h, fill="#64748B", stroke="#0F172A", sw=0.2)

    sh.level_marker(et.x(0) + 1.5, et.y(v.rear_eaves), f"+{v.rear_eaves/1000:.3f} EAVES", side="right")
    sh.level_marker(et.x(0) + 1.5, et.y(0), "±0.000 GL", side="right")
    sh.dim_h(et.x(BOUND_R), et.x(EXT_W), et.y(-650), et.y(0), et.y(0), "1000", text_dy=2.8, color="#DC2626", font_size=1.7)
    sh.dim_h(et.x(EXT_W), et.x(0), et.y(-650), et.y(0), et.y(0), "8000", text_dy=2.8, font_size=1.8)
    sh.dim_h(et.x(0), et.x(BOUND_L), et.y(-650), et.y(0), et.y(0), "1000", text_dy=2.8, color="#DC2626", font_size=1.7)


def _draw_side_elevation_100(sh: A3Sheet, ox: float, oy: float, side: str = "left", denom: int = 100) -> None:
    v = get_variant()
    flip = side == "left"
    et = ElevTransform(ox, oy, denom, flip_h=flip, span_h=v.ext_d)
    y_min_view, y_max_view = -600.0, v.bound_rear + 300.0
    xa, xb = min(et.x(y_min_view), et.x(y_max_view)), max(et.x(y_min_view), et.x(y_max_view))
    sh.rect(xa, et.y(0), xb - xa, 4.0, fill="url(#hatch-earth)", stroke="none", sw=0)
    sh.line(xa, et.y(0), xb, et.y(0), stroke="#0F172A", sw=0.45)

    sh.line(et.x(v.bound_rear), et.y(0), et.x(v.bound_rear), et.y(v.max_h + 250), stroke="#DC2626", sw=0.3, dash="3.5,1.4,0.7,1.4")
    dx_lbl = -1.6 if flip else 2.5
    sh.text(et.x(v.bound_rear) + dx_lbl, et.y(1450), "REAR BOUNDARY", size=1.5, weight="bold", fill="#DC2626", anchor="middle", rotate=-90)

    for sy in v.screw_ys:
        x, y, w, h = et.rect_mm(sy - 50, 0, sy + 50, Z_SCREW_T)
        sh.rect(x, y, w, h, fill="#64748B", stroke="#1E293B", sw=0.16)

    wall_pts = [(et.x(0), et.y(Z_PEST_T)), (et.x(v.ext_d), et.y(Z_PEST_T)), (et.x(v.ext_d), et.y(v.z_roof_top(v.ext_d) - 220)), (et.x(0), et.y(v.z_roof_top(0) - 220))]
    sh.poly(wall_pts, fill="url(#hatch-anth-rib)", stroke="#0F172A", sw=0.35)

    verge_pts = [(et.x(0), et.y(v.z_roof_top(0) - 220)), (et.x(v.y_roof_overhang), et.y(v.z_roof_top(v.y_roof_overhang) - 220)), (et.x(v.y_roof_overhang), et.y(v.z_roof_top(v.y_roof_overhang))), (et.x(0), et.y(v.z_roof_top(0)))]
    sh.poly(verge_pts, fill="#1F242B", stroke="#0F172A", sw=0.35)

    gx, gy, gw, gh = et.rect_mm(v.ext_d, v.gutter_z0, v.y_gutter_out, v.gutter_z1)
    sh.rect(gx, gy, gw, gh, fill="#111827", stroke="#0F172A", sw=0.25)

    drop_mm = int(round(v.max_h - v.rear_eaves))
    sh.text(et.x(v.ext_d / 2), et.y(v.max_h + 140), f"4.0° PITCH (-{drop_mm} mm)", size=1.7, weight="bold", fill="#1E293B", anchor="middle")

    if flip:
        sh.dim_h(et.x(v.bound_rear), et.x(v.y_gutter_out), et.y(-650), et.y(0), et.y(0), "890", text_dy=2.8, color="#DC2626", font_size=1.7)
        sh.dim_h(et.x(v.ext_d), et.x(0), et.y(-650), et.y(0), et.y(0), f"{int(v.ext_d)}", text_dy=2.8, font_size=1.8)
        sh.level_marker(et.x(0) + 1.5, et.y(v.max_h), f"+{v.max_h/1000:.3f}", side="right")
        sh.level_marker(et.x(v.bound_rear) - 1.5, et.y(v.rear_eaves), f"+{v.rear_eaves/1000:.3f}", side="left")
    else:
        sh.dim_h(et.x(0), et.x(v.ext_d), et.y(-650), et.y(0), et.y(0), f"{int(v.ext_d)}", text_dy=2.8, font_size=1.8)
        sh.dim_h(et.x(v.y_gutter_out), et.x(v.bound_rear), et.y(-650), et.y(0), et.y(0), "890", text_dy=2.8, color="#DC2626", font_size=1.7)
        sh.level_marker(et.x(0) - 1.5, et.y(v.max_h), f"+{v.max_h/1000:.3f}", side="left")
        sh.level_marker(et.x(v.bound_rear) + 1.5, et.y(v.rear_eaves), f"+{v.rear_eaves/1000:.3f}", side="right")


def build_pl_03(out_dir: Path) -> None:
    v = get_variant()
    sh = A3Sheet(
        dwg_no="PL-03",
        title=f"PROPOSED ELEVATIONS — FRONT, REAR, LEFT & RIGHT ({v.tag})",
        pack_label="Pack 01 — Planning",
        scale_text="1:100",
        status="FOR PLANNING",
    )

    sh.view_title(20, 20, f"Front Elevation — {v.label} (Western Red Cedar)", "1:100")
    _draw_front_elevation_100(sh, ox=38.0, oy=96.0, denom=100)

    sh.view_title(156, 20, "Rear Elevation (Boundary Facing — Anthracite Steel)", "1:100")
    _draw_rear_elevation_100(sh, ox=174.0, oy=96.0, denom=100)

    sh.view_title(20, 128, "Left Side Elevation (Raked 4.0° — Anthracite Steel)", "1:100")
    _draw_side_elevation_100(sh, ox=46.0, oy=206.0, side="left", denom=100)

    sh.view_title(156, 128, "Right Side Elevation (Raked 4.0° — Anthracite Steel)", "1:100")
    _draw_side_elevation_100(sh, ox=178.0, oy=206.0, side="right", denom=100)

    kx, ky, kw = 286.0, 20.0, 118.0
    sh.rect(kx, ky, kw, 96, fill="#F8FAFC", stroke="#CBD5E1", sw=0.25)
    sh.rect(kx, ky, kw, 5.5, fill="#0F172A", stroke="none", sw=0)
    sh.text(kx + 2.5, ky + 3.8, "EXTERNAL MATERIALS & FINISHES KEY", size=2.1, weight="bold", fill="#FFFFFF")

    swatches = [
        ("url(#hatch-cedar)", "Front Elevation Cladding", "20 mm Vertical Western Red Cedar (#A66E38)", f"{int(v.transom_h)} mm transom + {int(v.upper_cedar_frieze)} mm upper frieze"),
        ("url(#hatch-anth-rib)", "Left, Right & Rear Walls", "33 mm Trapezoidal Steel (Anthracite RAL 7016)", "Euroclass A1 Non-Combustible (boundary walls)"),
        ("#1F242B", "Roof Panels & 220 mm Trims", "Kingspan KS1000RW + Folded Metal Fascia/Verge", f"4.0° monopitch (+{v.max_h/1000:.2f}m → +{v.rear_eaves/1000:.2f}m)"),
        ("#CFE4F2", "Doors & Windows (Front Only)", "Anthracite Black Aluminium, PAS 24, U=1.2 W/m²K", f"Clerestory C1–C3: 2000 × {int(v.cler_h)} mm"),
        ("#111827", "Rear Rainwater Goods", "110 mm Black Box Gutter + Ø68 mm RWP", "45 mm rear overhang; 890 mm clear to boundary"),
    ]
    cy = ky + 9.5
    for fill, h1, h2, h3 in swatches:
        sh.rect(kx + 3.0, cy, 12.0, 11.5, fill=fill, stroke="#0F172A", sw=0.25)
        sh.text(kx + 17.5, cy + 3.0, h1, size=2.0, weight="bold", fill="#0F172A")
        sh.text(kx + 17.5, cy + 6.5, h2, size=1.75, fill="#1E293B")
        sh.text(kx + 17.5, cy + 9.8, h3, size=1.65, fill="#475569")
        cy += 16.5

    sh.note_box(
        286, 124, 118, f"Planning Elevation Notes ({v.tag})",
        [
            "• Zero side or rear windows (protects neighbour privacy).",
            f"• Maximum height +{v.max_h/1000:.3f} m at front garden elevation,",
            f"  tapering down to +{v.rear_eaves/1000:.3f} m at rear boundary.",
            f"• Clerestory glazing proportioned at 2000 × {int(v.cler_h)} mm",
            f"  with {int(v.transom_h)} mm cedar transom & {int(v.upper_cedar_frieze)} mm frieze.",
            "• All 3 boundary walls set 1000 mm off boundaries;",
            "  rear gutter maintains 890 mm clear setback.",
            "• 50 mm under-chassis air gap over ground screws.",
            "• Strictly incidental Workshop & Home Gym use.",
        ],
        size=1.8, leading=2.9,
    )

    sh.scale_bar(20, 258, 100)
    sh.save(out_dir, "PL-03_Proposed_Elevations")


def build_pl_04(out_dir: Path) -> None:
    v = get_variant()
    sh = A3Sheet(
        dwg_no="PL-04",
        title=f"PLANNING DESIGN, INCIDENTAL USE & MATERIALS ({v.tag})",
        pack_label="Pack 01 — Planning",
        scale_text="NTS",
        status="FOR PLANNING",
    )

    sh.view_title(18, 22, f"Planning Design & Incidental Use Statement — {v.label}", "NTS")

    sh.table(
        18, 32, [52, 34, 40, 128],
        ["Parameter", "Proposed", "Benchmark / Limit", "Planning Assessment Note"],
        [
            ["External Footprint (GEA)", f"{v.gea_m2:.2f} m²", f"8000 × {int(v.ext_d)} mm", "Single-storey footprint proportioned to rear garden"],
            ["Gross Internal Area (GIA)", f"{v.gia_m2:.2f} m²", "< 30.0 m²" if v.gia_m2 < 30 else "> 30.0 m² (Mandatory BC)", f"7462 × {int(v.int_d)} mm clear; Workshop ({v.workshop_m2:.2f} m²) + WC (2.52 m²)"],
            ["Drained Roof Plan Area", f"{v.roof_plan_m2:.2f} m²", f"8000 × {int(v.y_roof_overhang)} mm", "Includes 45 mm rear drip overhang; drains to BRE 365 soakaway"],
            ["Maximum Height (Front)", f"{int(v.max_h)} mm", f"+{v.max_h/1000:.3f} m above GL", "Highest point faces applicant's own garden; monopitch falls away to rear"],
            ["Rear Eaves Height", f"{int(v.rear_eaves)} mm", f"+{v.rear_eaves/1000:.3f} m above GL", f"4.0° single-pitch drop (-{int(v.max_h - v.rear_eaves)} mm) towards rear boundary"],
            ["Clerestory Glazing (3×)", f"2000 × {int(v.cler_h)} mm", f"Total {v.total_so_glazing_m2:.2f} m² SO", f"Proportioned {int(v.transom_h)} mm transom & {int(v.upper_cedar_frieze)} mm upper cedar frieze"],
            ["Boundary Setbacks", "1000 mm", "890 mm at gutter", "Clear 1000 mm on Left, Right & Rear walls; zero overhang over boundaries"],
            ["Foundation System", f"{v.screw_count} Ground Screws", "50 mm air gap", "Zero deep concrete trenching; low carbon & root-friendly installation"],
        ],
        row_h=6.2, header_h=6.2, font_size=1.85, title="1. Dimensional, Height & Setback Summary", aligns=["start", "end", "start", "start"],
    )

    sh.table(
        18, 96, [44, 62, 52, 96],
        ["Building Element", "Proposed Material", "Colour / Finish", "Visual & Environmental Justification"],
        [
            ["Front Elevation", "20 mm Vertical Western Red Cedar", "Natural Cedar (#A66E38)", "Warm, sustainable timber softening garden aspect; weathers naturally"],
            ["Left, Right & Rear", "33 mm Trapezoidal Steel Cladding", "Anthracite Grey (RAL 7016)", "Recessive dark tone blends with boundary planting; Euroclass A1 fire rating"],
            ["Roof Panels", "120 mm Kingspan QuadCore KS1000RW", "Anthracite Black", "Low-glare insulated composite roof (U = 0.15 W/m²K); quiet rain attenuation"],
            ["Fascia & Verges", "220 mm Folded Metal Perimeter Trims", "Anthracite Black", "Crisp contemporary architectural edge capping roof profile"],
            ["Doors & Windows", "Thermally Broken Aluminium Frames", "Anthracite Black (RAL 7016)", "PAS 24 security, U = 1.2 W/m²K, Part K safety glass, integrated trickle vents"],
            ["Rainwater Goods", "110 mm Box Gutter + Ø68 mm RWP", "Matt Black", "Concealed on rear elevation, discharging to on-site BRE 365 soakaway"],
        ],
        row_h=6.2, header_h=6.2, font_size=1.85, title="2. External Materials & Finishes Schedule",
    )

    sh.note_box(
        18, 150, 254, "3. Statement of Proposed Incidental Use (Non-Residential)",
        [
            "• Proposed Use: Detached Hobby Workshop & Home Gym with an ancillary Washroom/WC & Gym Shower, used solely by occupants of the main dwelling.",
            "• Strict Incidental Status: The building contains NO sleeping accommodation, NO bedroom partition, NO kitchen or cooking facilities, and NO separate postal",
            "  address, utility meter, or private vehicular access. It is not a self-contained dwelling and remains functionally ancillary to the main residence.",
            f"• Height Rationale ({v.tag}): Provides {v.clear_front/1000:.2f} m → {v.clear_rear/1000:.2f} m clear internal workshop/gym headroom (overhead gym equipment, timber handling, ventilation)",
            "  while keeping all glazing strictly garden-facing with recessive dark non-combustible boundary walls.",
            "• Future Change of Use: Should the property ever be considered for habitable annex use in the future, separate Planning Permission and Building Control",
            "  Change of Use approval will be sought at that time.",
        ],
        size=1.9, leading=3.15,
    )

    sh.note_box(
        18, 186, 254, "4. Surface Water Drainage, Ecology & Neighbour Amenity",
        [
            f"• Surface Water (Part H3 / SuDS): Roof area ({v.roof_plan_m2:.2f} m²) drains via the rear box gutter and Ø68 mm rear-left downpipe to a new on-site BRE Digest 365",
            "  infiltration soakaway located ≥ 5.0 m from the outbuilding, main house, and site boundaries (percolation test TBC on site). Zero run-off onto neighbour land.",
            "• Foul Drainage: Washroom/WC connects to the existing domestic foul sewer serving the main dwelling (route TBC on site drainage survey).",
            "• Neighbour Privacy & Daylight: No windows face Left, Right, or Rear boundaries; confirm 45° daylight/overshadowing check against adjoining gardens.",
            f"• Low-Impact Foundations: {v.screw_count} galvanised ground screws eliminate concrete strip foundations, minimising spoil removal and protecting adjacent tree root zones.",
        ],
        size=1.9, leading=3.15, accent="#334155",
    )

    sh.note_box(
        284, 22, 120, "Planning Portal Submission Checklist",
        [
            "[  ] Application Form (Householder)",
            "[  ] Ownership Certificate A / B",
            "[  ] OS 1:1250 Location Plan (PL-01)",
            f"[X] PL-01 Site / Block Plan ({v.tag})",
            f"[X] PL-02 Floor & Roof Plan ({v.tag})",
            f"[X] PL-03 Proposed Elevations ({v.tag})",
            f"[X] PL-04 Design & Materials ({v.tag})",
            "[  ] Confirm Site Address & Postcode",
            "[  ] Confirm True North Orientation",
            "[  ] Confirm Distance to Main House",
            "[  ] Daylight/45° Neighbour Check" if v.max_h > 3000 else "[  ] Planning Fee Payment",
        ],
        size=1.95, leading=3.4, accent="#0F172A",
    )

    sh.note_box(
        284, 78, 120, "Planning Permission Note",
        [
            "Under GPDO Schedule 2 Part 1 Class E,",
            "outbuildings within 2.0 m of a site",
            "boundary are capped at 2.5 m height",
            "under Permitted Development.",
            "",
            f"At {v.max_h/1000:.1f} m front ({v.rear_eaves/1000:.2f} m rear)",
            "with 1.0 m setbacks, Householder",
            "Planning Permission is required.",
            "Verify daylight impact at rear." if v.max_h > 3000 else "Pack supports full submission.",
        ],
        size=1.9, leading=3.1, fill="#FFFBEB", accent="#B45309",
    )
    sh.save(out_dir, "PL-04_Planning_Design_and_Materials")


# ==============================================================================
# PACK 2: LOCAL COUNCIL — BUILDING CONTROL
# ==============================================================================
def build_bc_01(out_dir: Path) -> None:
    v = get_variant()
    sh = A3Sheet(
        dwg_no="BC-01",
        title=f"DETAILED GA FLOOR PLAN — BUILDING REGS ({v.tag})",
        pack_label="Pack 02 — Building Control",
        scale_text="1:50",
        status="FOR BUILDING CONTROL",
    )

    sh.view_title(18, 22, f"Detailed GA Floor Plan — {v.label} (Unfurnished Habitable-Grade)", "1:50")
    tf = PlanTransform(ox=52.0, oy=202.0 if v.ext_d > 4000 else 194.0, denom=50)
    draw_unfurnished_shell_plan(sh, tf, show_boundaries=True, show_openings=True, show_wall_layers=True, show_pocket_door=True)

    sx = tf.x(4300)
    sh.line(sx, tf.y(-850), sx, tf.y(v.ext_d + 650), stroke="#0284C7", sw=0.32, dash="4.0,1.2,0.8,1.2")
    sh.circle(sx, tf.y(-850), 2.4, fill="#0284C7", stroke="#0F172A", sw=0.2)
    sh.text(sx, tf.y(-850) + 0.8, "A", size=2.1, weight="bold", fill="#FFFFFF", anchor="middle")
    sh.circle(sx, tf.y(v.ext_d + 650), 2.4, fill="#0284C7", stroke="#0F172A", sw=0.2)
    sh.text(sx, tf.y(v.ext_d + 650) + 0.8, "A", size=2.1, weight="bold", fill="#FFFFFF", anchor="middle")

    sy = tf.y(1900)
    sh.line(tf.x(-750), sy, tf.x(8750), sy, stroke="#0284C7", sw=0.32, dash="4.0,1.2,0.8,1.2")
    sh.circle(tf.x(-750), sy, 2.4, fill="#0284C7", stroke="#0F172A", sw=0.2)
    sh.text(tf.x(-750), sy + 0.8, "B", size=2.1, weight="bold", fill="#FFFFFF", anchor="middle")
    sh.circle(tf.x(8750), sy, 2.4, fill="#0284C7", stroke="#0F172A", sw=0.2)
    sh.text(tf.x(8750), sy + 0.8, "B", size=2.1, weight="bold", fill="#FFFFFF", anchor="middle")

    mx, my, mw, mh = tf.rect_mm(BATH_X0 + 40, v.bath_y0 + 40, BATH_X1 - 40, v.bath_y1 - 40)
    sh.rect(mx, my, mw, mh, fill="#EFF6FF", stroke="#2563EB", sw=0.22, dash="1.5,0.9", opacity=0.65)
    sh.text(tf.x(1320), tf.y(v.bath_y0 + 790), "WASHROOM / WC (2.52 m²)", size=2.0, weight="bold", fill="#0F172A", anchor="middle")
    sh.text(tf.x(1320), tf.y(v.bath_y0 + 510), "2100 × 1200 mm CLEAR", size=1.75, fill="#1E40AF", anchor="middle")
    sh.text(tf.x(1320), tf.y(v.bath_y0 + 250), "M4(1) Activity Zone Verified", size=1.65, fill="#1E40AF", anchor="middle")

    for ax, ay, lbl in [(2800, 1450, "LD2-S1"), (3400, v.int_y1 - 680, "LD2-H1"), (6400, 1450, "LD2-S2")]:
        sh.circle(tf.x(ax), tf.y(ay), 1.8, fill="#FEE2E2", stroke="#DC2626", sw=0.28)
        sh.text(tf.x(ax), tf.y(ay) + 0.65, "F", size=1.8, weight="bold", fill="#DC2626", anchor="middle")
        sh.text(tf.x(ax), tf.y(ay) + 3.5, lbl, size=1.55, weight="bold", fill="#DC2626", anchor="middle", halo=True)

    sh.rect(tf.x(1625), tf.y(v.ext_d - 40), 150 * tf.s, 230 * tf.s, fill="#DBEAFE", stroke="#1D4ED8", sw=0.24)
    sh.callout(tf.x(1700), tf.y(v.ext_d - 150), tf.x(1850), tf.y(v.ext_d + 550), ["Part F 15 L/s Extract Fan", "X=1700, Z=2331 (BS 7671 Outside Zone)"], anchor="start", color="#1D4ED8", size=1.7)

    sh.rect(tf.x(3837), tf.y(v.ext_d - 40), 126 * tf.s, 230 * tf.s, fill="#E0F2FE", stroke="#0284C7", sw=0.24, dash="0.8,0.6")
    sh.callout(tf.x(3900), tf.y(v.ext_d - 150), tf.x(4950), tf.y(v.ext_d + 550), ["Capped Ø125 mm Insulated Duct Sleeve", "(Workshop Extract / Future-Proofed)"], anchor="start", color="#0284C7", size=1.7)

    px, py, pw, ph = tf.rect_mm(5000, 132, 5350, 256)
    sh.rect(px, py, pw, ph, fill="#FEF3C7", stroke="#B45309", sw=0.26)
    sh.callout(tf.x(5175), tf.y(245), tf.x(5450), tf.y(950), ["Solid Front Stud Pier (X=5000..5350)", "Zero-Rework Partition Landing Zone"], anchor="start", color="#92400E", size=1.7)

    for wx, wy, tag in [(2600, 130, "W1"), (6200, v.ext_d - 140, "W2"), (135, 1350, "W2"), (7865, v.ext_d - 1200, "W2"), (2440, v.bath_y0 + 570, "P1")]:
        sh.circle(tf.x(wx), tf.y(wy), 2.3, fill="#0F172A", stroke="#FFFFFF", sw=0.2)
        sh.text(tf.x(wx), tf.y(wy) + 0.75, tag, size=1.75, weight="bold", fill="#FFFFFF", anchor="middle")

    for wx, lbl in [(1500, "W1: Egress + Part K + Trickle"), (6500, "W2: Egress + Part K + Trickle"), (4000, "D1: PAS 24 + Part K + 2× Trickle")]:
        sh.text(tf.x(wx), tf.y(-340), lbl, size=1.55, weight="bold", fill="#1E40AF", anchor="middle", halo=True)

    sh.callout(tf.x(1950), tf.y(v.bath_part_front_y0 + 70), tf.x(2580), tf.y(v.bath_part_front_y0 - 130), ["838 × 1981 mm Pocket Door (Part M4(1))", "10 mm Part F Undercut (8380 mm² ≥ 7600 mm²)"], anchor="start", size=1.65)

    sh.text(tf.x(5750), tf.y(v.int_y1 * 0.64), "HOBBY WORKSHOP & HOME GYM", size=2.7, weight="bold", fill="#0F172A", anchor="middle", halo=True)
    sh.text(tf.x(5750), tf.y(v.int_y1 * 0.55), f"GIA = {v.gia_m2:.2f} m²  |  FFL +0.231 m  |  {v.short_dims}", size=1.85, weight="bold", fill="#334155", anchor="middle", halo=True)

    sh.dim_h(tf.x(0), tf.x(EXT_W), tf.y(-1300), tf.y(0), tf.y(0), "8000 EXTERNAL FOOTPRINT", text_dy=3.0)
    sh.dim_h(tf.x(INT_X0), tf.x(INT_X1), tf.y(520), tf.y(INT_Y0), tf.y(INT_Y0), "7462 CLEAR INTERNAL", text_dy=-1.1, font_size=1.8)
    sh.dim_h(tf.x(BATH_X0), tf.x(BATH_X1), tf.y(v.bath_y1 - 210), tf.y(v.bath_y1), tf.y(v.bath_y1), "2100", text_dy=2.4, font_size=1.7)
    sh.dim_h(tf.x(BATH_PART_RIGHT_X1), tf.x(INT_X1), tf.y(v.bath_y1 - 210), tf.y(v.bath_y1), tf.y(v.bath_y1), "5220", text_dy=2.4, font_size=1.7)
    sh.dim_v(tf.y(v.ext_d), tf.y(0), tf.x(-450), tf.x(0), tf.x(0), f"{int(v.ext_d)}", text_dx=-1.3)
    sh.dim_v(tf.y(v.bound_rear), tf.y(v.y_gutter_out), tf.x(-450), tf.x(0), tf.x(0), "890 GUTTER", text_dx=-1.3, color="#DC2626", font_size=1.65)
    sh.dim_v(tf.y(v.int_y1), tf.y(INT_Y0), tf.x(7420), tf.x(INT_X1), tf.x(INT_X1), f"{int(v.int_d)} CLEAR", text_dx=-1.3, font_size=1.75)

    sh.note_box(
        276, 20, 128, "Wall & Partition Type Schedule",
        [
            "W1 — Front Wall (256 mm, U ≈ 0.20 W/m²K):",
            "  20 mm Western Red Cedar + 25 mm H-batten + 25 mm",
            "  V-batten (50 mm cavity) + 50 mm PIR + 12 mm OSB3",
            "  + 106 mm LGSF @ 600 c/c w/ 100 mm Rockwool + VCL",
            "  + 18 mm Int. OSB3 (butt-jointed) + 145 mm skirting.",
            "",
            "W2 — Left, Right & Rear Walls (269 mm, Euroclass A1):",
            "  33 mm Non-Combustible Anthracite Steel + 2×25 mm",
            "  battens + 50 mm PIR + 12 mm OSB3 + 106 mm LGSF",
            "  w/ 100 mm Rockwool + VCL + 18 mm Int. OSB3.",
            "",
            "P1 — Full-Height Washroom Partitions (142 mm):",
            "  18 mm OSB3 + 106 mm LGSF @ 400 c/c (raked full",
            "  height to sloped roof joists) + 18 mm OSB3.",
        ],
        size=1.8, leading=2.85,
    )

    sh.note_box(
        276, 122, 128, f"Building Control Key Provisions ({v.tag})",
        [
            f"• Part A: {v.screw_count} Ground Screws + {int(v.roof_joist_d)} mm roof @ {int(v.roof_joist_cc)} c/c",
            "  engineered for habitable floor & roof loads.",
            "• Part B: Euroclass A1 steel on all 3 walls @ 1.0 m",
            "  from boundaries; W1/W2 egress hinges; LD2 alarms.",
            "• Part F: 7× trickle vents; 15 L/s washroom fan;",
            "  10 mm pocket door undercut; Ø125 mm spare duct.",
            "• Part K & Q: Safety glass < 800 mm; PAS 24 frames.",
            f"• Part L / O: 50 mm continuous PIR wrap; {v.total_so_glazing_m2:.2f} m² glazing.",
            "• Part M: 838 mm pocket door; 2100×1200 washroom.",
            f"• Headroom: {int(v.clear_front)} mm front → {int(v.clear_rear)} mm rear (unlined).",
        ],
        size=1.8, leading=2.85, accent="#334155",
    )

    sh.scale_bar(20, 258, 50)
    sh.north_arrow(102, 260, r=7.0, label="N (TBC)")
    sh.save(out_dir, "BC-01_Detailed_GA_Floor_Plan")


def build_bc_02(out_dir: Path) -> None:
    v = get_variant()
    sh = A3Sheet(
        dwg_no="BC-02",
        title=f"CROSS SECTION A-A & LONGITUDINAL SECTION B-B ({v.tag})",
        pack_label="Pack 02 — Building Control",
        scale_text="1:50",
        status="FOR BUILDING CONTROL",
    )

    # Shift baselines cleanly so 4000mm (=80mm @ 1:50) sits comfortably below titles
    oy_a = 106.0 if v.max_h <= 3000 else (112.0 if v.max_h <= 3500 else 116.0)
    oy_b = 222.0 if v.max_h <= 3000 else (230.0 if v.max_h <= 3500 else 234.0)
    y_title_b = 126.0 if v.max_h <= 3000 else (132.0 if v.max_h <= 3500 else 136.0)

    sh.view_title(18, 19, f"Cross Section A-A — {v.label} (Front-to-Rear @ X = 4300 mm)", "1:50")
    ea = ElevTransform(ox=48.0, oy=oy_a, denom=50, span_h=v.ext_d)

    sh.rect(ea.x(-600), ea.y(0), (v.bound_rear + 1000) * ea.s, 4.0, fill="url(#hatch-earth)", stroke="none", sw=0)
    sh.line(ea.x(-600), ea.y(0), ea.x(v.bound_rear + 400), ea.y(0), stroke="#0F172A", sw=0.45)

    sh.line(ea.x(v.bound_rear), ea.y(0), ea.x(v.bound_rear), ea.y(v.max_h + 180), stroke="#DC2626", sw=0.35, dash="3.5,1.4,0.7,1.4")
    sh.text(ea.x(v.bound_rear) + 2.5, ea.y(v.rear_eaves / 2), f"REAR BOUNDARY (Y={int(v.bound_rear)})", size=1.65, weight="bold", fill="#DC2626", anchor="middle", rotate=-90)

    for sy in v.screw_ys:
        x, y, w, h = ea.rect_mm(sy - 70, 0, sy + 70, Z_SCREW_T)
        sh.rect(x, y, w, h, fill="#64748B", stroke="#0F172A", sw=0.2)
        sh.line(ea.x(sy), ea.y(0), ea.x(sy), ea.y(-200), stroke="#64748B", sw=0.32, dash="1.0,0.6")

    for z0, z1, x0, x1, fl in [
        (Z_SCREW_T, Z_PEST_T, 0, v.ext_d, "#111827"),
        (Z_PEST_T, Z_JOIST_T, STR_Y0, v.str_y1, "url(#hatch-rockwool)"),
        (Z_JOIST_T, Z_PIR_T, STR_Y0, v.str_y1, "url(#hatch-pir)"),
        (Z_PIR_T, Z_FFL, STR_Y0, v.str_y1, "url(#hatch-osb)"),
    ]:
        x, y, w, h = ea.rect_mm(x0, z0, x1, z1)
        sh.rect(x, y, w, h, fill=fl, stroke="#0F172A", sw=0.22)
    bridg_bars = [(STR_Y0, STR_Y0 + 50)] + [(by - 25, by + 25) for by in v.screw_ys[1:-1]] + [(v.str_y1 - 50, v.str_y1)]
    for ry0, ry1 in bridg_bars:
        x, y, w, h = ea.rect_mm(ry0, Z_PEST_T, ry1, Z_JOIST_T)
        sh.rect(x, y, w, h, fill="url(#hatch-steel)", stroke="#0F172A", sw=0.24)

    # Front wall (French door D1 + proportioned transom + Clerestory C2 + upper frieze + 220mm fascia)
    x, y, w, h = ea.rect_mm(70, Z_FFL, 140, Z_LHEAD)
    sh.rect(x, y, w, h, fill="#CFE4F2", stroke="#1E40AF", sw=0.26)
    x, y, w, h = ea.rect_mm(FW_Y0, Z_LHEAD, FW_Y1, v.cler_b)
    sh.rect(x, y, w, h, fill="url(#hatch-steel)", stroke="#0F172A", sw=0.26)
    x, y, w, h = ea.rect_mm(70, v.cler_b, 132, v.cler_t)
    sh.rect(x, y, w, h, fill="#CFE4F2", stroke="#1E40AF", sw=0.24)
    if v.z_joist_bot(FW_Y0) > v.cler_t + 5:
        x, y, w, h = ea.rect_mm(FW_Y0, v.cler_t, FW_Y1, v.z_joist_bot(FW_Y0))
        sh.rect(x, y, w, h, fill="url(#hatch-rockwool)", stroke="#0F172A", sw=0.2)
    x, y, w, h = ea.rect_mm(-12, v.fascia_bot_front, 0, v.max_h)
    sh.rect(x, y, w, h, fill="#1F242B", stroke="#0F172A", sw=0.24)

    # Rear Wall
    z_rw_top = v.z_joist_bot(v.rw_y0)
    for y0, y1, fl in [
        (v.int_y1, v.rw_y0, "url(#hatch-osb)"),
        (v.rw_y0, v.rw_y1, "url(#hatch-rockwool)"),
        (v.rw_y1, v.rw_y1 + 12, "url(#hatch-osb)"),
        (v.rw_y1 + 12, v.rw_y1 + 62, "url(#hatch-pir)"),
        (v.rw_y1 + 62, v.ext_d - 33, "#FFFFFF"),
        (v.ext_d - 33, v.ext_d, "#3B4048"),
    ]:
        x, y, w, h = ea.rect_mm(y0, Z_PEST_T if y0 >= v.rw_y1 else Z_FFL, y1, v.z_joist_top(y1) if y0 >= v.rw_y1 else z_rw_top)
        sh.rect(x, y, w, h, fill=fl, stroke="#0F172A", sw=0.2)

    # Roof joists & Kingspan KS1000RW
    sh.poly([(ea.x(STR_Y0), ea.y(v.z_joist_bot(STR_Y0))), (ea.x(v.str_y1), ea.y(v.z_joist_bot(v.str_y1))), (ea.x(v.str_y1), ea.y(v.z_joist_top(v.str_y1))), (ea.x(STR_Y0), ea.y(v.z_joist_top(STR_Y0)))], fill="url(#hatch-steel)", stroke="#0F172A", sw=0.28)
    sh.poly([(ea.x(0), ea.y(v.z_joist_top(0))), (ea.x(v.y_roof_overhang), ea.y(v.z_joist_top(v.y_roof_overhang))), (ea.x(v.y_roof_overhang), ea.y(v.z_joist_top(v.y_roof_overhang) + 120)), (ea.x(0), ea.y(v.z_joist_top(0) + 120))], fill="url(#hatch-pir)", stroke="#0F172A", sw=0.26)
    sh.line(ea.x(0), ea.y(v.z_roof_top(0)), ea.x(v.y_roof_overhang), ea.y(v.z_roof_top(v.y_roof_overhang)), stroke="#111827", sw=0.45)

    gx, gy, gw, gh = ea.rect_mm(v.ext_d, v.gutter_z0, v.y_gutter_out, v.gutter_z1)
    sh.rect(gx, gy, gw, gh, fill="#111827", stroke="#0F172A", sw=0.25)

    sh.level_marker(ea.x(-500), ea.y(v.max_h), f"+{v.max_h/1000:.3f} MAX", side="left")
    sh.level_marker(ea.x(-500), ea.y(v.z_joist_bot(0)), f"+{v.z_joist_bot(0)/1000:.3f} JOIST", side="left")
    sh.level_marker(ea.x(-500), ea.y(Z_FFL), "+0.231 FFL", side="left")
    sh.level_marker(ea.x(-500), ea.y(0), "±0.000 GL", side="left")

    sh.dim_v(ea.y(v.z_joist_bot(INT_Y0)), ea.y(Z_FFL), ea.x(950), ea.x(950), ea.x(950), f"{int(round(v.z_joist_bot(INT_Y0)-Z_FFL))} CLEAR", text_dx=-1.4, font_size=1.7)
    sh.dim_v(ea.y(v.z_joist_bot(v.int_y1)), ea.y(Z_FFL), ea.x(v.ext_d - 850), ea.x(v.ext_d - 850), ea.x(v.ext_d - 850), f"{int(round(v.z_joist_bot(v.int_y1)-Z_FFL))} CLEAR", text_dx=-1.4, font_size=1.7)
    sh.dim_h(ea.x(0), ea.x(v.ext_d), ea.y(-420), ea.y(0), ea.y(0), f"{int(v.ext_d)}", text_dy=2.8)
    sh.dim_h(ea.x(v.y_gutter_out), ea.x(v.bound_rear), ea.y(-420), ea.y(0), ea.y(0), "890 GUTTER", text_dy=2.8, color="#DC2626", font_size=1.7)
    sh.text(ea.x(v.ext_d / 2), ea.y(v.max_h + 80), f"KINGSPAN KS1000RW (120+35 mm) — 4.0° PITCH (-{int(v.max_h - v.rear_eaves)} mm)", size=1.8, weight="bold", fill="#0F172A", anchor="middle")
    sh.text(ea.x(v.ext_d / 2), ea.y(v.z_joist_bot(v.ext_d / 2) - 380), f"UNLINED CEILING (EXPOSED {int(v.roof_joist_d)} mm ROOF JOISTS @ {int(v.roof_joist_cc)} c/c)", size=1.7, fill="#334155", anchor="middle")

    # Longitudinal Section B-B
    sh.view_title(18, y_title_b, "Longitudinal Section B-B (Left-to-Right @ Y = 1900 mm, Looking Rear)", "1:50")
    eb = ElevTransform(ox=48.0, oy=oy_b, denom=50, span_h=EXT_W)

    sh.rect(eb.x(-1100), eb.y(0), 10200 * eb.s, 4.0, fill="url(#hatch-earth)", stroke="none", sw=0)
    sh.line(eb.x(-1100), eb.y(0), eb.x(9100), eb.y(0), stroke="#0F172A", sw=0.45)

    for bx, lbl in [(BOUND_L, "LEFT BOUNDARY"), (BOUND_R, "RIGHT BOUNDARY")]:
        sh.line(eb.x(bx), eb.y(0), eb.x(bx), eb.y(v.z_roof_top(1900) + 180), stroke="#DC2626", sw=0.32, dash="3.5,1.4,0.7,1.4")
        sh.text(eb.x(bx) + (-2.0 if bx < 0 else 2.6), eb.y(1550), lbl, size=1.6, weight="bold", fill="#DC2626", anchor="middle", rotate=-90)

    for sx in SCREW_XS:
        x, y, w, h = eb.rect_mm(sx - 70, 0, sx + 70, Z_SCREW_T)
        sh.rect(x, y, w, h, fill="#64748B", stroke="#0F172A", sw=0.2)

    x, y, w, h = eb.rect_mm(0, Z_SCREW_T, EXT_W, Z_PEST_T)
    sh.rect(x, y, w, h, fill="#111827", stroke="none", sw=0)
    x, y, w, h = eb.rect_mm(STR_X0, Z_PEST_T, STR_X1, Z_JOIST_T)
    sh.rect(x, y, w, h, fill="url(#hatch-rockwool)", stroke="#0F172A", sw=0.22)
    for jx in FLOOR_JOIST_XS:
        x, y, w, h = eb.rect_mm(jx - 25, Z_PEST_T, jx + 25, Z_JOIST_T)
        sh.rect(x, y, w, h, fill="url(#hatch-steel)", stroke="#0F172A", sw=0.16)
    x, y, w, h = eb.rect_mm(STR_X0, Z_JOIST_T, STR_X1, Z_PIR_T)
    sh.rect(x, y, w, h, fill="url(#hatch-pir)", stroke="#0F172A", sw=0.2)
    x, y, w, h = eb.rect_mm(STR_X0, Z_PIR_T, STR_X1, Z_FFL)
    sh.rect(x, y, w, h, fill="url(#hatch-osb)", stroke="#0F172A", sw=0.22)

    z_jb_mid, z_jt_mid, z_rt_mid = v.z_joist_bot(1900.0), v.z_joist_top(1900.0), v.z_roof_top(1900.0)
    for x0, x1 in [(0, INT_X0), (INT_X1, EXT_W)]:
        x, y, w, h = eb.rect_mm(x0, Z_PEST_T, x1, z_jt_mid)
        sh.rect(x, y, w, h, fill="url(#hatch-rockwool)", stroke="#0F172A", sw=0.28)
    for vx0, vx1 in [(-12, 0), (EXT_W, EXT_W + 12)]:
        x, y, w, h = eb.rect_mm(vx0, z_rt_mid - 220, vx1, z_rt_mid)
        sh.rect(x, y, w, h, fill="#1F242B", stroke="#0F172A", sw=0.22)

    x, y, w, h = eb.rect_mm(STR_X0, z_jb_mid, STR_X1, z_jt_mid)
    sh.rect(x, y, w, h, fill="url(#hatch-rockwool)", stroke="#0F172A", sw=0.22)
    for rx in [STR_X0 + 25] + v.roof_joist_xs + [STR_X1 - 25]:
        x, y, w, h = eb.rect_mm(rx - 25, z_jb_mid, rx + 25, z_jt_mid)
        sh.rect(x, y, w, h, fill="url(#hatch-steel)", stroke="#0F172A", sw=0.18)
    x, y, w, h = eb.rect_mm(0, z_jt_mid, EXT_W, z_jt_mid + 120)
    sh.rect(x, y, w, h, fill="url(#hatch-pir)", stroke="#0F172A", sw=0.22)
    for pi in range(8):
        for off in (167, 500, 833):
            cx = pi * 1000 + off
            sh.poly([(eb.x(cx - 36), eb.y(z_jt_mid + 120)), (eb.x(cx + 36), eb.y(z_jt_mid + 120)), (eb.x(cx + 18), eb.y(z_rt_mid)), (eb.x(cx - 18), eb.y(z_rt_mid))], fill="#2B2E33", stroke="#0F172A", sw=0.16)

    # Full-height washroom partition up to roof joists
    z_bath_top = v.z_joist_bot(v.bath_part_front_y0)
    x, y, w, h = eb.rect_mm(BATH_X0, Z_FFL, BATH_PART_RIGHT_X1, z_bath_top)
    sh.rect(x, y, w, h, fill="#F5EBDC", stroke="#0F172A", sw=0.28)
    dx, dy, dw, dh = eb.rect_mm(POCKET_DOOR_X0, Z_FFL, POCKET_DOOR_X1, Z_FFL + POCKET_DOOR_H)
    sh.rect(dx, dy, dw, dh, fill="#FFFFFF", stroke="#0F172A", sw=0.28)
    sh.text(eb.x(1950), eb.y(1250), "838 × 1981", size=1.7, weight="bold", fill="#0F172A", anchor="middle")
    sh.text(eb.x(1950), eb.y(1020), "POCKET DOOR", size=1.55, fill="#334155", anchor="middle")
    sh.text(eb.x(1950), eb.y(800), "(10 mm undercut)", size=1.45, fill="#1E40AF", anchor="middle")
    sh.line(eb.x(BATH_PART_RIGHT_X1), eb.y(Z_SKIRT_T), eb.x(INT_X1), eb.y(Z_SKIRT_T), stroke="#92400E", sw=0.2)

    sh.dim_h(eb.x(BOUND_L), eb.x(0), eb.y(-420), eb.y(0), eb.y(0), "1000", text_dy=2.8, color="#DC2626", font_size=1.75)
    sh.dim_h(eb.x(0), eb.x(EXT_W), eb.y(-420), eb.y(0), eb.y(0), "8000", text_dy=2.8)
    sh.dim_h(eb.x(EXT_W), eb.x(BOUND_R), eb.y(-420), eb.y(0), eb.y(0), "1000", text_dy=2.8, color="#DC2626", font_size=1.75)

    sh.table(
        262, 20, [28, 30, 84],
        ["Z Datum (mm)", "Thickness", f"Vertical Element Stack ({v.tag})"],
        [
            ["0 → 50", "50 mm", "Exposed Ground Screws (ventilated air gap)"],
            ["50 → 53", "3 mm", "Solid black recycled-plastic pest barrier"],
            ["53 → 159", "106 mm", "LGSF Floor Joists @ 400 c/c + 100 Rockwool"],
            ["159 → 209", "50 mm", "Rigid PIR Insulation (R = 2.25 m²K/W)"],
            ["209 → 231", "22 mm", "Egger Protect Subfloor (FFL = +231 mm)"],
            ["231 → 376", "145 mm", "18 mm Plywood Skirting (50 mm < sill)"],
            ["426 → 2331", "1905 mm", "Front Windows W1/W2 (195 mm sill > FFL)"],
            ["231 → 2331", "2100 mm", "Central French Door D1 (head flush W1/W2)"],
            [f"2331 → {int(v.cler_b)}", f"{int(v.transom_h)} mm", "Cedar Transom Band + Boxed LGSF Header"],
            [f"{int(v.cler_b)} → {int(v.cler_t)}", f"{int(v.cler_h)} mm", "3× Clerestory Windows C1/C2/C3"],
            [f"{int(v.z_joist_bot(0))} → {int(v.z_joist_bot(v.ext_d))}", "4.0° slope", f"Underside of {int(v.roof_joist_d)} mm Roof Joists (unlined)"],
            [f"{int(v.z_joist_top(0))} → {int(v.z_joist_top(v.ext_d))}", f"{int(v.roof_joist_d)} mm", "Top of Roof Joists / Kingspan Liner"],
            [f"{int(v.max_h)} → {int(v.rear_eaves)}", "155 mm", "Kingspan KS1000RW (120 core + 35 crowns)"],
        ],
        row_h=5.2, header_h=5.4, font_size=1.72, title=f"Master Vertical Elevation Stack ({v.tag})",
    )

    sh.note_box(
        262, 104, 142, "Section Compliance Notes",
        [
            "• Floor Joists @ 400 mm c/c bear over 106 mm rim-beam",
            f"  directly above the 5 × {len(v.screw_ys)} ({v.screw_count}) ground screw grid.",
            f"• Roof Joists ({int(v.roof_joist_d)} mm @ {int(v.roof_joist_cc)} c/c) span front-to-back",
            "  for direct Eurocode 3 vertical & snow load transfer.",
            "• Ceiling remains completely unlined; washroom partitions",
            "  rise full-height cleanly to the sloped roof joists.",
            f"• {int(v.upper_cedar_frieze)} mm upper cedar frieze sits cleanly between clerestory",
            f"  heads (+{int(v.cler_t)}) and underside of 220 mm fascia (+{int(v.fascia_bot_front)}).",
            "• Rear gutter maintains 890 mm clear to rear boundary.",
        ],
        size=1.8, leading=2.9,
    )

    sh.scale_bar(20, 264, 50)
    sh.save(out_dir, "BC-02_Sections_AA_and_BB")


def build_bc_03(out_dir: Path) -> None:
    v = get_variant()
    d3a_denom = 10 if v.cler_h <= 350 else 20
    sh = A3Sheet(
        dwg_no="BC-03",
        title=f"TYPICAL CONSTRUCTION DETAILS ({v.tag})",
        pack_label="Pack 02 — Building Control",
        scale_text=f"1:10 & 1:{d3a_denom}" if d3a_denom != 10 else "1:10",
        status="FOR BUILDING CONTROL",
    )

    # DETAIL 1 (1:10) — identical base junction
    sh.view_title(18, 20, "Detail 01 — Ground Screw, Floor & Front Wall Base", "1:10")
    d1 = ElevTransform(ox=64.0, oy=124.0, denom=10, span_h=800.0)
    sh.rect(d1.x(-150), d1.y(0), 1150 * d1.s, 7.0, fill="url(#hatch-earth)", stroke="none", sw=0)
    sh.line(d1.x(-150), d1.y(0), d1.x(1000), d1.y(0), stroke="#0F172A", sw=0.45)
    sh.rect(*d1.rect_mm(112, 0, 188, 40), fill="#94A3B8", stroke="#0F172A", sw=0.25)
    sh.rect(*d1.rect_mm(80, 40, 220, 50), fill="#64748B", stroke="#0F172A", sw=0.28)
    sh.rect(d1.x(112), d1.y(0), 76 * d1.s, 6.5, fill="#CBD5E1", stroke="#475569", sw=0.2, dash="1.0,0.6")
    sh.rect(*d1.rect_mm(0, 50, 900, 53), fill="#111827", stroke="#111827", sw=0.2)
    sh.rect(*d1.rect_mm(132, 53, 182, 159), fill="url(#hatch-steel)", stroke="#0F172A", sw=0.35)
    sh.rect(*d1.rect_mm(182, 53, 900, 159), fill="url(#hatch-rockwool)", stroke="#0F172A", sw=0.22)
    sh.rect(*d1.rect_mm(132, 159, 900, 209), fill="url(#hatch-pir)", stroke="#0F172A", sw=0.25)
    sh.rect(*d1.rect_mm(132, 209, 900, 231), fill="url(#hatch-osb)", stroke="#0F172A", sw=0.28)
    for y0, y1, z0, z1, fl in [
        (0, 20, 53, 680, "url(#hatch-cedar)"), (20, 45, 53, 680, "#FFFFFF"), (45, 70, 53, 680, "#F8FAFC"),
        (70, 120, 53, 680, "url(#hatch-pir)"), (120, 132, 53, 680, "url(#hatch-osb)"),
        (132, 238, 231, 680, "url(#hatch-rockwool)"), (238, 256, 231, 680, "url(#hatch-osb)"),
    ]:
        sh.rect(*d1.rect_mm(y0, z0, y1, z1), fill=fl, stroke="#0F172A", sw=0.22)
    for zb in (78, 400):
        sh.rect(*d1.rect_mm(20, zb - 25, 45, zb + 25), fill="url(#hatch-timber)", stroke="#0F172A", sw=0.2)
    sh.rect(*d1.rect_mm(132, 231, 238, 281), fill="url(#hatch-steel)", stroke="#0F172A", sw=0.28)
    sh.line(d1.x(238), d1.y(231), d1.x(238), d1.y(680), stroke="#0284C7", sw=0.45)
    sh.rect(*d1.rect_mm(256, 231, 274, 376), fill="#E5CFA9", stroke="#0F172A", sw=0.25)
    sh.line(d1.x(20), d1.y(53), d1.x(70), d1.y(53), stroke="#DC2626", sw=0.45)
    sh.callout(d1.x(10), d1.y(580), d1.x(-110), d1.y(620), ["20 mm Western Red Cedar", "Vertical Cladding"], anchor="end", size=1.7)
    sh.callout(d1.x(45), d1.y(450), d1.x(-110), d1.y(470), ["2×25 mm Counter-Battens", "(50 mm Ventilated Cavity)"], anchor="end", size=1.7)
    sh.callout(d1.x(95), d1.y(310), d1.x(-110), d1.y(320), ["50 mm Continuous PIR", "+ 12 mm Ext. OSB3"], anchor="end", size=1.7)
    sh.callout(d1.x(150), d1.y(25), d1.x(-110), d1.y(120), ["Galvanised Ground Screw", "(50 mm Air Gap + 3 mm Pest Sheet)"], anchor="end", size=1.7)
    sh.callout(d1.x(185), d1.y(540), d1.x(420), d1.y(620), ["106 mm LGSF Stud + 100 mm Rockwool", "+ Blue VCL + 18 mm Int. OSB3"], anchor="start", size=1.7)
    sh.callout(d1.x(265), d1.y(320), d1.x(420), d1.y(440), ["18 × 145 mm Plywood Skirting", "(50 mm below Z=426 Window Sill)"], anchor="start", size=1.7)
    sh.callout(d1.x(550), d1.y(220), d1.x(420), d1.y(315), ["FFL +231: 22 mm Egger Protect", "over 50 mm PIR + 106 mm Floor Joists"], anchor="start", size=1.7)

    # DETAIL 2 (1:10) — Boundary Steel Wall Horizontal Section
    sh.view_title(18, 146, "Detail 02 — Boundary Wall Horizontal Section (269 mm Euroclass A1)", "1:10")
    d2 = PlanTransform(ox=32.0, oy=230.0, denom=10)
    for x0, x1, fl in [(0, 33, "#3B4048"), (33, 58, "#FFFFFF"), (58, 83, "#F8FAFC"), (83, 133, "url(#hatch-pir)"), (133, 145, "url(#hatch-osb)"), (145, 251, "url(#hatch-rockwool)"), (251, 269, "url(#hatch-osb)")]:
        sh.rect(*d2.rect_mm(x0, 0, x1, 560), fill=fl, stroke="#0F172A", sw=0.22)
    sh.rect(*d2.rect_mm(58, 255, 83, 305), fill="url(#hatch-timber)", stroke="#0F172A", sw=0.2)
    sh.rect(*d2.rect_mm(145, 255, 251, 305), fill="url(#hatch-steel)", stroke="#0F172A", sw=0.28)
    sh.line(d2.x(251), d2.y(0), d2.x(251), d2.y(560), stroke="#0284C7", sw=0.45)
    sh.dim_h(d2.x(0), d2.x(269), d2.y(-110), d2.y(0), d2.y(0), "269 mm TOTAL BOUNDARY WALL", text_dy=2.8, font_size=1.8)
    sh.callout(d2.x(16), d2.y(490), d2.x(380), d2.y(520), ["33 mm Anthracite Trapezoidal Steel (Euroclass A1)", "1000 mm off Left / Right / Rear Boundaries"], anchor="start", size=1.7)
    sh.callout(d2.x(70), d2.y(390), d2.x(380), d2.y(410), ["50 mm Ventilated Cavity (25+25 mm Timber Battens)"], anchor="start", size=1.7)
    sh.callout(d2.x(108), d2.y(280), d2.x(380), d2.y(300), ["50 mm Continuous PIR (Eliminates Steel Cold-Bridge)", "+ 12 mm External OSB3 Structural Sheathing"], anchor="start", size=1.7)
    sh.callout(d2.x(198), d2.y(180), d2.x(380), d2.y(180), ["106 mm LGSF C-Studs @ 600 c/c + 100 mm Rockwool"], anchor="start", size=1.7)
    sh.callout(d2.x(258), d2.y(80), d2.x(380), d2.y(75), ["Continuous Blue VCL + 18 mm Butt-Jointed Int. OSB3"], anchor="start", size=1.7)

    # DETAIL 3A: Front Clerestory & 220mm Fascia (1:10 for 3.0m, 1:20 for 3.5m/4.0m)
    sh.view_title(172, 20, f"Detail 03A — Front Clerestory & 220 mm Fascia ({v.tag})", f"1:{d3a_denom}")
    s3a = 1.0 / d3a_denom
    z_base_3a = 2300.0
    oy_3a = 122.0
    def x3a(y_r: float) -> float: return 200.0 + y_r * s3a
    def y3a(z_r: float) -> float: return oy_3a - (z_r - z_base_3a) * s3a

    span_y = 800.0 if d3a_denom == 10 else 1200.0
    sh.poly([(x3a(0), y3a(v.z_joist_top(0))), (x3a(span_y), y3a(v.z_joist_top(span_y))), (x3a(span_y), y3a(v.z_joist_top(span_y) + 120)), (x3a(0), y3a(v.z_joist_top(0) + 120))], fill="url(#hatch-pir)", stroke="#0F172A", sw=0.25)
    sh.line(x3a(0), y3a(v.z_roof_top(0)), x3a(span_y), y3a(v.z_roof_top(span_y)), stroke="#111827", sw=0.45)
    sh.rect(x3a(-12), y3a(v.max_h), 12 * s3a, 220 * s3a, fill="#1F242B", stroke="#0F172A", sw=0.28)
    sh.rect(x3a(-12), y3a(v.max_h + 4), 77 * s3a, 4 * s3a, fill="#1F242B", stroke="#0F172A", sw=0.22)
    sh.poly([(x3a(132), y3a(v.z_joist_bot(132))), (x3a(238), y3a(v.z_joist_bot(238))), (x3a(238), y3a(v.z_joist_top(238))), (x3a(132), y3a(v.z_joist_top(132)))], fill="url(#hatch-steel)", stroke="#0F172A", sw=0.3)
    sh.poly([(x3a(238), y3a(v.z_joist_bot(238))), (x3a(span_y), y3a(v.z_joist_bot(span_y))), (x3a(span_y), y3a(v.z_joist_top(span_y))), (x3a(238), y3a(v.z_joist_top(238)))], fill="url(#hatch-rockwool)", stroke="#0F172A", sw=0.22)
    # Upper cedar frieze
    sh.rect(x3a(0), y3a(v.fascia_bot_front), 20 * s3a, v.upper_cedar_frieze * s3a, fill="url(#hatch-cedar)", stroke="#0F172A", sw=0.2)
    # Clerestory frame + glass
    sh.rect(x3a(70), y3a(v.cler_t), 62 * s3a, v.cler_h * s3a, fill="#2B2E33", stroke="#0F172A", sw=0.25)
    sh.rect(x3a(88), y3a(v.cler_t - 45), 28 * s3a, (v.cler_h - 90) * s3a, fill="#CFE4F2", stroke="#1E40AF", sw=0.2)
    # Transom cedar & boxed header
    sh.rect(x3a(0), y3a(v.cler_b), 20 * s3a, v.transom_h * s3a, fill="url(#hatch-cedar)", stroke="#0F172A", sw=0.2)
    sh.rect(x3a(132), y3a(Z_LHEAD + 106), 106 * s3a, 106 * s3a, fill="url(#hatch-steel)", stroke="#0F172A", sw=0.28)

    tx_3a = x3a(span_y + (140 if d3a_denom == 10 else 220))
    sh.callout(x3a(-6), y3a(v.max_h - 80), tx_3a, y3a(v.max_h - 20), [f"220 mm Anthracite Fascia (+{v.max_h/1000:.3f} m MAX)", f"Overlaps {int(v.upper_cedar_frieze)} mm Cedar Frieze Above Clerestory"], anchor="start", size=1.7)
    sh.callout(x3a(185), y3a(v.z_joist_bot(185) + 50), tx_3a, y3a(v.z_joist_bot(185) - 60), [f"Continuous Boxed {int(v.roof_joist_d)} mm Front Ring-Header", f"Carrying {int(v.roof_joist_d)} mm Roof Joists @ {int(v.roof_joist_cc)} c/c"], anchor="start", size=1.7)
    sh.callout(x3a(100), y3a((v.cler_b + v.cler_t) / 2), tx_3a, y3a((v.cler_b + v.cler_t) / 2), [f"{int(v.cler_h)} mm Clerestory Window (Z={int(v.cler_b)}..{int(v.cler_t)})", "Integrated Part F Trickle Vent in Head"], anchor="start", size=1.7)
    sh.callout(x3a(185), y3a(Z_LHEAD + 53), tx_3a, y3a(Z_LHEAD + 60), [f"{int(v.transom_h)} mm Transom Band (106 mm Boxed LGSF Header)", "Separating Main Openings (+2331) & Clerestory"], anchor="start", size=1.7)

    # DETAIL 3B (1:10): Rear 45mm Overhang & 110mm Box Gutter
    sh.view_title(172, 134, f"Detail 03B — Rear 45 mm Overhang & 110 mm Box Gutter ({v.short_dims})", "1:10")
    z_ref_3b = v.rear_eaves - 620.0
    y_start_3b = v.ext_d - 500.0
    def x3b(y_r: float) -> float: return 200.0 + (y_r - y_start_3b) * 0.10
    def y3b(z_r: float) -> float: return 225.0 - (z_r - z_ref_3b) * 0.10

    for y0, y1, fl in [
        (v.int_y1, v.rw_y0, "url(#hatch-osb)"),
        (v.rw_y0, v.rw_y1, "url(#hatch-rockwool)"),
        (v.rw_y1, v.rw_y1 + 12, "url(#hatch-osb)"),
        (v.rw_y1 + 12, v.rw_y1 + 62, "url(#hatch-pir)"),
        (v.rw_y1 + 62, v.rw_y1 + 112, "#FFFFFF"),
        (v.rw_y1 + 112, v.ext_d, "#3B4048"),
    ]:
        ztop = v.z_joist_bot(y0) if y1 <= v.rw_y1 else v.z_joist_top(y1)
        sh.rect(x3b(y0), y3b(ztop), (y1 - y0) * 0.1, (ztop - (z_ref_3b + 20)) * 0.1, fill=fl, stroke="#0F172A", sw=0.22)
    sh.line(x3b(v.rw_y0), y3b(z_ref_3b + 20), x3b(v.rw_y0), y3b(v.z_joist_bot(v.rw_y0)), stroke="#0284C7", sw=0.42)
    sh.poly([(x3b(y_start_3b), y3b(v.z_joist_bot(y_start_3b))), (x3b(v.rw_y1), y3b(v.z_joist_bot(v.rw_y1))), (x3b(v.rw_y1), y3b(v.z_joist_top(v.rw_y1))), (x3b(y_start_3b), y3b(v.z_joist_top(y_start_3b)))], fill="url(#hatch-steel)", stroke="#0F172A", sw=0.26)
    sh.poly([(x3b(y_start_3b), y3b(v.z_joist_top(y_start_3b))), (x3b(v.y_roof_overhang), y3b(v.z_joist_top(v.y_roof_overhang))), (x3b(v.y_roof_overhang), y3b(v.z_joist_top(v.y_roof_overhang) + 120)), (x3b(y_start_3b), y3b(v.z_joist_top(y_start_3b) + 120))], fill="url(#hatch-pir)", stroke="#0F172A", sw=0.25)
    sh.line(x3b(y_start_3b), y3b(v.z_roof_top(y_start_3b)), x3b(v.y_roof_overhang), y3b(v.z_roof_top(v.y_roof_overhang)), stroke="#111827", sw=0.45)
    sh.rect(x3b(v.ext_d), y3b(v.gutter_z1), 110 * 0.1, 75 * 0.1, fill="#1E293B", stroke="#0F172A", sw=0.3)
    sh.rect(x3b(v.ext_d + 6), y3b(v.gutter_z1), 98 * 0.1, 69 * 0.1, fill="#FFFFFF", stroke="#0F172A", sw=0.18)

    sh.dim_h(x3b(v.ext_d), x3b(v.y_roof_overhang), y3b(v.rear_eaves + 80), y3b(v.rear_eaves), y3b(v.rear_eaves - 3), "45", text_dy=-1.2, font_size=1.7)
    sh.dim_h(x3b(v.ext_d), x3b(v.y_gutter_out), y3b(v.gutter_z0 - 60), y3b(v.gutter_z0), y3b(v.gutter_z0), "110 GUTTER", text_dy=2.8, font_size=1.7)
    sh.callout(x3b(v.ext_d + 30), y3b(v.rear_eaves - 40), x3b(v.ext_d + 220), y3b(v.rear_eaves + 40), [f"Kingspan KS1000RW (+{int(v.rear_eaves)} @ Y={int(v.ext_d)})", "45 mm Drip Overhang into Box Gutter"], anchor="start", size=1.7)
    sh.callout(x3b(v.y_gutter_out), y3b(v.gutter_z1 - 38), x3b(v.ext_d + 220), y3b(v.gutter_z1 + 5), [f"110 mm Black Box Gutter (Y={int(v.ext_d)}..{int(v.y_gutter_out)})", f"Maintains 890 mm Clear to Rear Boundary (Y={int(v.bound_rear)})"], anchor="start", color="#DC2626", size=1.7)
    sh.callout(x3b(v.ext_d - 17), y3b(v.gutter_z0 - 200), x3b(v.ext_d + 220), y3b(v.gutter_z0 - 160), ["33 mm Euroclass A1 Anthracite Steel", "Over 50 mm Cavity + 50 mm PIR"], anchor="start", size=1.7)

    sh.scale_bar(20, 260, 10)
    if d3a_denom != 10:
        sh.scale_bar(92, 260, d3a_denom)
    sh.save(out_dir, "BC-03_Typical_Construction_Details")


def build_bc_04(out_dir: Path) -> None:
    v = get_variant()
    sh = A3Sheet(
        dwg_no="BC-04",
        title=f"UK BUILDING REGULATIONS COMPLIANCE MATRIX ({v.tag})",
        pack_label="Pack 02 — Building Control",
        scale_text="NTS",
        status="FOR BUILDING CONTROL",
    )

    sh.view_title(18, 20, f"UK Building Regulations Compliance Matrix — {v.label} (Unfurnished Shell)", "NTS")
    part_a_extra = " Verify wall stud slenderness & mid-height noggings for taller wall height." if v.max_h > 3000 else ""
    part_l_extra = f" Total glazing {v.total_so_glazing_m2:.2f} m² — check Part O solar gain on True North." if v.max_h > 3000 else ""

    sh.table(
        18, 30, [20, 38, 198],
        ["Part", "Approved Document", f"Compliance Specification Built into {v.tag} Unfurnished Shell (Zero Future Structural Rework)"],
        [
            ["Part A", "Structure", f"{v.screw_count} ground screws (5×{len(v.screw_ys)} grid) + 106 mm LGSF floor @ 400 c/c, walls @ 600 c/c & {int(v.roof_joist_d)} mm roof @ {int(v.roof_joist_cc)} c/c; domestic habitable loads (1.5 kN/m²).{part_a_extra}"],
            ["Part B", "Fire Safety", "Euroclass A1 non-combustible 33 mm steel cladding on Left, Right & Rear walls @ 1000 mm setbacks. W1/W2 fitted with Part B egress hinges (sill 195 mm). LD2 alarms pre-wired."],
            ["Part C", "Site Prep & Moisture", "50 mm ventilated air gap above ground screws + 3 mm solid black pest/moisture sheet + 50 mm ventilated wall cladding cavities with insect mesh + continuous warm-side VCL."],
            ["Part F", "Ventilation", "7× habitable-sized integrated trickle vents across all front glazing; 15 L/s rear-wall washroom extract fan; 10 mm pocket door undercut (8380 mm² ≥ 7600 mm²); capped Ø125 mm spare duct."],
            ["Part G", "Sanitation & G3 HW", "Washroom/WC sized for Part G sanitaryware; 80 L slimline horizontal unvented G3 electric cylinder (gym shower/basin) with 8 L vessel, PRV, visible tundish & 22 mm copper D2 discharge."],
            ["Part H", "Drainage (H1 & H3)", f"Foul drain from back-left washroom (+ capped spare rear waste stub) to existing domestic sewer. Drained roof {v.roof_plan_m2:.2f} m² (> 25 m² H3 trigger) routed to BRE 365 soakaway ≥ 5.0 m clear."],
            ["Part K", "Impact & Glazing", "Central French door (Z=231..2331) and both tall front windows (sill 195 mm above FFL, < 800 mm threshold) glazed with BS EN 12150 / 12600 toughened/laminated safety glass."],
            ["Part L/O", "Energy & Overheating", f"Roof ~0.11 W/m²K (KS1000RW 0.15 + 100 RW); Walls ~0.20 W/m²K (50 continuous PIR + 100 RW); Floor ~0.19; Glazing 1.20.{part_l_extra}"],
            ["Part M", "Access (M4(1))", "Low-threshold 2000 mm French door; 838 mm (2'9\") washroom pocket door across all models; verified 2100 × 1200 mm washroom layout satisfying M4(1) Diagram 1.3 clearances."],
            ["Part P", "Electrical Safety", "Dedicated armoured SWA sub-main from main dwelling; RCBO consumer unit with spare ways; BS 7671 Section 701 bathroom zones observed (15 L/s fan Outside Zones); Part P cert."],
            ["Part Q", "Security", "PAS 24 certified central French door & both ground-level front windows with multi-point locking & laminated security glazing (future dwelling-ready)."],
        ],
        row_h=9.6, header_h=5.8, font_size=1.70, title="1. Approved Documents A – Q Compliance Summary",
    )

    sh.table(
        18, 150, [36, 134, 42, 44],
        ["Thermal Element", "Verified Layer Build-up", "Est. U-Value", "Part L New Target"],
        [
            ["Roof (4.0° Pitch)", "120 mm Kingspan QuadCore KS1000RW (U=0.15) + 100 mm Rockwool (0.038)", "0.11 (0.15 panel)", "≤ 0.16 W/m²K (PASS)"],
            ["External Walls (4×)", "50 mm Continuous Ext. PIR (R=2.25) + 12 OSB + 106 LGSF/100 Rockwool + VCL + 18 OSB", "~0.20 W/m²K", "≤ 0.26 W/m²K (PASS)"],
            ["Suspended Floor", "22 Egger Protect + 50 mm PIR (R=2.25) + 106 LGSF/100 Rockwool + 3 mm Pest Sheet", "~0.19 W/m²K", "≤ 0.18–0.22 (PASS)"],
            ["Doors & Windows", f"Thermally broken Anthracite aluminium ({v.total_so_glazing_m2:.2f} m² SO), PAS 24", "1.20 W/m²K", "≤ 1.40 W/m²K (PASS)"],
        ],
        row_h=6.2, header_h=5.6, font_size=1.78, title="2. Elemental Thermal Performance Summary (Part L Readiness)", aligns=["start", "start", "center", "center"],
    )

    gx, gy = 282.0, 20.0
    sh.rect(gx, gy, 122, 102, fill="#F8FAFC", stroke="#CBD5E1", sw=0.28)
    sh.rect(gx, gy, 122, 5.4, fill="#0F172A", stroke="none", sw=0)
    sh.text(gx + 2.2, gy + 3.7, "PART G3 UNVENTED HOT WATER SCHEMATIC", size=1.95, weight="bold", fill="#FFFFFF")
    sh.rect(gx + 10, gy + 14, 52, 18, fill="#FFFFFF", stroke="#0F172A", sw=0.35, rx=2.5)
    sh.text(gx + 36, gy + 22, "80 L HORIZONTAL G3 CYLINDER", size=1.8, weight="bold", fill="#0F172A", anchor="middle")
    sh.text(gx + 36, gy + 26.5, "e.g. Ariston Velis Evo (3 kW / 16 A)", size=1.55, fill="#475569", anchor="middle")
    sh.text(gx + 36, gy + 30.2, "Z = 1880..2386 (Rear Wall Bolted)", size=1.5, fill="#475569", anchor="middle")
    sh.poly([(gx + 62, gy + 23), (gx + 69, gy + 23), (gx + 69, gy + 45)], fill="none", stroke="#B45309", sw=0.35, close=False)
    sh.poly([(gx + 65.5, gy + 45), (gx + 72.5, gy + 45), (gx + 69, gy + 51)], fill="#111827", stroke="#0F172A", sw=0.2)
    sh.text(gx + 74, gy + 47.5, "Visible Air-Gap Tundish", size=1.55, weight="bold", fill="#0F172A")
    sh.text(gx + 74, gy + 50.6, "(Z = 1470..1560, ≤600 mm", size=1.45, fill="#475569")
    sh.text(gx + 74, gy + 53.4, "from T&P valve)", size=1.45, fill="#475569")
    sh.poly([(gx + 69, gy + 51), (gx + 69, gy + 74), (gx + 111, gy + 74), (gx + 111, gy + 84)], fill="none", stroke="#C2410C", sw=0.45, close=False)
    sh.line(gx + 105, gy + 12, gx + 105, gy + 94, stroke="#475569", sw=0.4, dash="2.0,1.0")
    sh.text(gx + 106.2, gy + 18, "REAR WALL", size=1.4, weight="bold", fill="#475569")
    sh.text(gx + 106.2, gy + 89, "D2 Copper", size=1.5, weight="bold", fill="#C2410C")
    sh.text(gx + 106.2, gy + 92.2, "Z=+140mm", size=1.45, fill="#C2410C")
    sh.circle(gx + 22, gy + 66, 7.0, fill="#DBEAFE", stroke="#1D4ED8", sw=0.3)
    sh.text(gx + 22, gy + 65.5, "8 L", size=1.8, weight="bold", fill="#1E40AF", anchor="middle")
    sh.text(gx + 22, gy + 69.0, "Vessel", size=1.45, fill="#1E40AF", anchor="middle")
    sh.line(gx + 22, gy + 59, gx + 22, gy + 32, stroke="#1D4ED8", sw=0.3)
    sh.rect(gx + 34, gy + 58, 22, 11, fill="#FEF3C7", stroke="#B45309", sw=0.25)
    sh.text(gx + 45, gy + 63.0, "PRV + Check", size=1.55, weight="bold", fill="#92400E", anchor="middle")
    sh.text(gx + 45, gy + 66.5, "Valve (3 bar)", size=1.45, fill="#92400E", anchor="middle")
    sh.text(gx + 6, gy + 84, "• G3 Competent Person Notification Required", size=1.65, weight="bold", fill="#0F172A")
    sh.text(gx + 6, gy + 88, "• Serves Gym Shower & Washroom Basin at mains pressure", size=1.6, fill="#334155")
    sh.text(gx + 6, gy + 92, "• Continuous fall on D2 ≥ 1:80, metal pipework throughout", size=1.6, fill="#334155")

    sh.note_box(
        282, 128, 122, "Part H3 Rainwater Soakaway Specification",
        [
            f"• Drained Roof Plan Area: {v.roof_plan_m2:.2f} m² (> 25 m² H3 trigger).",
            "• Rear 110 mm gutter + Ø68 mm rear-left downpipe routed",
            "  via silt trap to modular attenuation crate soakaway.",
            "• Minimum Siting: ≥ 5.0 m clear of outbuilding, main",
            "  dwelling, and all site boundaries (BRE Digest 365).",
            "• Percolation Test: Carry out on-site trial pit prior to",
            f"  sizing crate volume (typically {v.roof_plan_m2 / 28.0:.1f}–{v.roof_plan_m2 / 21.0:.1f} m³ for {v.roof_plan_m2:.1f} m²).",
            "• Overflow: Safe overland routing within applicant's plot.",
        ],
        size=1.78, leading=2.95, fill="#EFF6FF", accent="#1D4ED8",
    )
    sh.save(out_dir, "BC-04_Building_Regs_Compliance_Matrix")


# ==============================================================================
# PACK 3: LGSF MANUFACTURER & STRUCTURAL ENGINEER
# ==============================================================================
def build_st_01(out_dir: Path) -> None:
    v = get_variant()
    sh = A3Sheet(
        dwg_no="ST-01",
        title=f"STRUCTURAL GRID & FLOOR CHASSIS ({v.tag})",
        pack_label="Pack 03 — LGSF Manufacturer",
        scale_text="1:50",
        status="FOR STRUCTURAL TENDER & DETAILING",
    )

    sh.view_title(18, 22, "Floor Chassis Framing Plan (106 mm LGSF @ 400 mm c/c)", "1:50")
    tf = PlanTransform(ox=54.0, oy=202.0 if v.ext_d > 4000 else 192.0, denom=50)
    sh.rect(*tf.rect_mm(0, 0, EXT_W, v.ext_d), fill="none", stroke="#94A3B8", sw=0.22, dash="2.0,1.2")

    for lbl, gx in zip(["A", "B", "C", "D", "E"], SCREW_XS):
        sh.line(tf.x(gx), tf.y(-800), tf.x(gx), tf.y(v.ext_d + 550), stroke="#64748B", sw=0.16, dash="3.0,1.2,0.6,1.2")
        sh.circle(tf.x(gx), tf.y(v.ext_d + 650), 2.3, fill="#FFFFFF", stroke="#0F172A", sw=0.28)
        sh.text(tf.x(gx), tf.y(v.ext_d + 650) + 0.8, lbl, size=2.0, weight="bold", fill="#0F172A", anchor="middle")
    for gi, gy in enumerate(v.screw_ys, start=1):
        sh.line(tf.x(-750), tf.y(gy), tf.x(8750), tf.y(gy), stroke="#64748B", sw=0.16, dash="3.0,1.2,0.6,1.2")
        sh.circle(tf.x(-850), tf.y(gy), 2.3, fill="#FFFFFF", stroke="#0F172A", sw=0.28)
        sh.text(tf.x(-850), tf.y(gy) + 0.8, str(gi), size=2.0, weight="bold", fill="#0F172A", anchor="middle")

    for x0, y0, x1, y1 in [(STR_X0, STR_Y0, STR_X1, STR_Y0 + 50), (STR_X0, v.str_y1 - 50, STR_X1, v.str_y1), (STR_X0, STR_Y0 + 50, STR_X0 + 50, v.str_y1 - 50), (STR_X1 - 50, STR_Y0 + 50, STR_X1, v.str_y1 - 50)]:
        sh.rect(*tf.rect_mm(x0, y0, x1, y1), fill="#1E3A8A", stroke="#0F172A", sw=0.25)
    for jx in FLOOR_JOIST_XS:
        sh.rect(*tf.rect_mm(jx - 25, STR_Y0 + 50, jx + 25, v.str_y1 - 50), fill="#93C5FD", stroke="#1E3A8A", sw=0.18)
    for by in v.screw_ys[1:-1]:
        sh.rect(*tf.rect_mm(STR_X0 + 50, by - 25, STR_X1 - 50, by + 25), fill="#3B82F6", stroke="#1E3A8A", sw=0.2)
    for sx in SCREW_XS:
        for sy in v.screw_ys:
            sh.circle(tf.x(sx), tf.y(sy), 1.6, fill="#FEF3C7", stroke="#DC2626", sw=0.35)
            sh.line(tf.x(sx) - 1.2, tf.y(sy), tf.x(sx) + 1.2, tf.y(sy), stroke="#DC2626", sw=0.2)
            sh.line(tf.x(sx), tf.y(sy) - 1.2, tf.x(sx), tf.y(sy) + 1.2, stroke="#DC2626", sw=0.2)

    sh.dim_h(tf.x(STR_X0), tf.x(STR_X1), tf.y(-1200), tf.y(STR_Y0), tf.y(STR_Y0), "7710 STRUCTURAL STEEL CHASSIS", text_dy=3.0)
    for a, b in [(150, 2075), (2075, 4000), (4000, 5925), (5925, 7850)]:
        sh.dim_h(tf.x(a), tf.x(b), tf.y(-600), tf.y(150), tf.y(150), "1925", text_dy=-1.1, font_size=1.8)
    sh.dim_v(tf.y(v.str_y1), tf.y(STR_Y0), tf.x(8450), tf.x(STR_X1), tf.x(STR_X1), f"{int(v.str_y1 - STR_Y0)} CHASSIS", text_dx=2.5)
    for a, b in zip(v.screw_ys[:-1], v.screw_ys[1:]):
        sh.dim_v(tf.y(b), tf.y(a), tf.x(-420), tf.x(150), tf.x(150), f"{int(round(b - a))}", text_dx=-1.3, font_size=1.8)
    sh.callout(tf.x(4400), tf.y(v.ext_d * 0.72), tf.x(4900), tf.y(v.ext_d + 300), ["19× 106×50 mm LGSF Floor Joists @ 400 mm c/c", f"Bridging Spine(s) Over 5×{len(v.screw_ys)} ({v.screw_count}) Ground Screws"], anchor="start", size=1.75)

    sh.note_box(
        276, 20, 128, f"LGSF Floor Design Criteria ({v.short_dims})",
        [
            f"• Structural Core Footprint: 7710 × {int(v.str_y1 - STR_Y0)} mm",
            f"  (X = 145..7855 mm, Y = 132..{int(v.str_y1)} mm).",
            "• Elevation Band: Z = +53 to +159 mm (106 mm deep)",
            f"  bearing on 3 mm pest sheet over {v.screw_count} ground screws.",
            "• Imposed Floor Load: ≥ 1.5 kN/m² domestic habitable",
            "  + 0.5 kN/m² future internal partition allowance",
            "  + 2.0 kN point load (gym/workshop equipment).",
            f"• Wind Overturning ({v.tag} Wall): Verify hold-down",
            "  straps & screw uplift for increased facade area.",
            "• Corrosion Protection: Min Z275 galvanised steel.",
        ],
        size=1.8, leading=2.95,
    )
    sh.note_box(
        276, 118, 128, "Important Manufacturer Disclaimer",
        [
            "NOT FOR MANUFACTURE UNTIL STRUCTURAL SIGN-OFF.",
            "Final cold-formed steel gauges, lip sizes, web",
            "stiffeners over ground screws, screw patterns,",
            "and Eurocode 3 Part A calculations are to be",
            "completed and stamped by the LGSF Supplier's",
            "Chartered Structural Engineer.",
        ],
        size=1.8, leading=2.95, fill="#FFFBEB", accent="#B45309",
    )
    sh.scale_bar(20, 258, 50)
    sh.save(out_dir, "ST-01_Structural_Grid_and_Floor_Chassis")


def build_st_02(out_dir: Path) -> None:
    v = get_variant()
    sh = A3Sheet(
        dwg_no="ST-02",
        title=f"ROOF JOIST & BOXED HEADER FRAMING PLAN ({v.tag})",
        pack_label="Pack 03 — LGSF Manufacturer",
        scale_text="1:50",
        status="FOR STRUCTURAL TENDER & DETAILING",
    )
    sh.view_title(18, 22, f"Sloped Roof Framing Plan — {v.label} ({int(v.roof_joist_d)} mm LGSF @ {int(v.roof_joist_cc)} c/c, 4.0°)", "1:50")
    tf = PlanTransform(ox=54.0, oy=202.0 if v.ext_d > 4000 else 192.0, denom=50)
    sh.rect(*tf.rect_mm(0, 0, EXT_W, v.y_roof_overhang), fill="#F8FAFC", stroke="#64748B", sw=0.24, dash="2.2,1.2")
    sh.rect(*tf.rect_mm(STR_X0, FW_Y0, STR_X1, FW_Y1), fill="#1E3A8A", stroke="#0F172A", sw=0.3)
    sh.rect(*tf.rect_mm(STR_X0, v.rw_y1 - 50, STR_X1, v.rw_y1), fill="#1D4ED8", stroke="#0F172A", sw=0.25)
    for jx in [STR_X0 + 25] + v.roof_joist_xs + [STR_X1 - 25]:
        sh.rect(*tf.rect_mm(jx - 25, FW_Y1, jx + 25, v.rw_y1 - 50), fill="#93C5FD", stroke="#1E3A8A", sw=0.2)
    for cx0, cx1, lbl in [(650, 2650, "2000 SPAN C1"), (3000, 5000, "2000 SPAN C2/D1"), (5350, 7350, "2000 SPAN C3")]:
        sh.rect(*tf.rect_mm(cx0, FW_Y0 - 110, cx1, FW_Y0), fill="#FEF3C7", stroke="#D97706", sw=0.25)
        sh.text(tf.x((cx0 + cx1) / 2), tf.y(-280), lbl, size=1.65, weight="bold", fill="#B45309", anchor="middle")
    for kp_x in [600, 2700, 2950, 5050, 5300, 7400]:
        sh.circle(tf.x(kp_x), tf.y(185), 1.4, fill="#DC2626", stroke="#FFFFFF", sw=0.2)

    sh.line(tf.x(4000), tf.y(750), tf.x(4000), tf.y(v.ext_d - 700), stroke="#0F172A", sw=0.45, marker_end="arrow-end")
    sh.text(tf.x(4000), tf.y(v.ext_d * 0.52), "4.0° FALL (-0.070)", size=2.3, weight="bold", fill="#0F172A", anchor="middle", halo=True)
    sh.text(tf.x(4000), tf.y(v.ext_d * 0.43), f"Joist Underside: +{int(round(v.z_joist_bot(FW_Y0)))} (Front) → +{int(round(v.z_joist_bot(v.rw_y1)))} (Rear)", size=1.75, fill="#334155", anchor="middle", halo=True)

    sh.dim_h(tf.x(STR_X0), tf.x(STR_X1), tf.y(-950), tf.y(FW_Y0), tf.y(FW_Y0), "7710 ROOF FRAME WIDTH", text_dy=3.0)
    cc_step = int(v.roof_joist_cc)
    sh.dim_h(tf.x(4000 - 2 * cc_step), tf.x(4000 - cc_step), tf.y(v.ext_d + 300), tf.y(v.rw_y1), tf.y(v.rw_y1), f"{cc_step} TYP", text_dy=-1.2, font_size=1.75)
    sh.dim_h(tf.x(4000 - cc_step), tf.x(4000), tf.y(v.ext_d + 300), tf.y(v.rw_y1), tf.y(v.rw_y1), f"{cc_step} TYP", text_dy=-1.2, font_size=1.75)
    sh.dim_v(tf.y(v.rw_y1), tf.y(FW_Y0), tf.x(-480), tf.x(STR_X0), tf.x(STR_X0), f"{int(v.rw_y1 - FW_Y0)} FRAME SPAN", text_dx=-1.4)
    sh.dim_v(tf.y(v.y_roof_overhang), tf.y(v.ext_d), tf.x(8450), tf.x(EXT_W), tf.x(EXT_W), "45", text_dx=2.2, font_size=1.7)

    n_rj = len(v.roof_joist_xs) + 2
    clear_span_mm = int(v.rw_y1 - 50 - FW_Y1)
    sh.note_box(
        276, 20, 128, f"Roof Framing & Load Path ({v.short_dims})",
        [
            f"• {n_rj}× Sloped Roof Joists: {int(v.roof_joist_d)} × 50 mm LGSF C-sections",
            f"  ({len(v.roof_joist_xs)} interior @ {cc_step} mm c/c + 2 verge joists at X=145",
            f"  and X=7855), spanning {clear_span_mm} mm clear front-to-back.",
            "• Eurocode 3 Load Path: Roof joists bear directly onto",
            "  rear wall top track & continuous front boxed header.",
            "• Continuous Front Boxed Ring-Header (Y=132..238):",
            f"  Heavy-duty {int(v.roof_joist_d)} mm boxed header spanning all three",
            "  2000 mm clerestory openings, bearing onto double",
            "  boxed 106×100 mm king posts (red dots).",
            "• Roof Deck: 120 mm Kingspan KS1000RW panels fixed",
            "  directly to top flanges (45 mm rear overhang).",
            "• Imposed Roof Load: Snow ≥ 0.75 kN/m² + wind uplift.",
        ],
        size=1.8, leading=2.95,
    )
    sh.scale_bar(20, 258, 50)
    sh.save(out_dir, "ST-02_Roof_Joist_and_Header_Plan")


def build_st_03(out_dir: Path) -> None:
    v = get_variant()
    sh = A3Sheet(
        dwg_no="ST-03",
        title=f"UNFOLDED EXTERNAL LGSF WALL PANEL ELEVATIONS ({v.tag})",
        pack_label="Pack 03 — LGSF Manufacturer",
        scale_text="1:50",
        status="FOR STRUCTURAL TENDER & DETAILING",
    )

    oy_top = 92.0 if v.max_h <= 3000 else (102.0 if v.max_h <= 3500 else 110.0)
    y_title_r = 114.0 if v.max_h <= 3000 else (122.0 if v.max_h <= 3500 else 128.0)
    oy_bot = 186.0 if v.max_h <= 3000 else (204.0 if v.max_h <= 3500 else 218.0)

    # 1. FRONT WALL
    sh.view_title(18, 19, f"Panel WF-01 — Front Wall Structural Frame ({v.tag}, Y = 132..238)", "1:50")
    ef = ElevTransform(ox=24.0, oy=oy_top, denom=50, span_h=EXT_W)
    zf_top = v.z_joist_bot(185.0)
    for x0, x1 in [(STR_X0, 3000), (5000, STR_X1)]:
        sh.rect(*ef.rect_mm(x0, Z_FFL, x1, Z_FFL + 50), fill="#93C5FD", stroke="#1E3A8A", sw=0.2)
    sh.rect(*ef.rect_mm(STR_X0, zf_top, STR_X1, zf_top + 106), fill="#1E3A8A", stroke="#0F172A", sw=0.28)

    for x0, x1, kp in [(145, 195, False), (201, 251, False), (550, 650, True), (2650, 2750, True), (2900, 3000, True), (5000, 5100, True), (5250, 5350, True), (7350, 7450, True), (7749, 7799, False), (7805, 7855, False)]:
        sh.rect(*ef.rect_mm(x0, Z_FFL + 50, x1, zf_top), fill="#1D4ED8" if kp else "#93C5FD", stroke="#0F172A", sw=0.2)
    for x0, x1, kp in [(900, 1000, True), (2000, 2100, True), (2325, 2375, False), (5625, 5675, False), (5900, 6000, True), (7000, 7100, True)]:
        sh.rect(*ef.rect_mm(x0, Z_FFL + 50, x1, Z_LHEAD), fill="#1D4ED8" if kp else "#93C5FD", stroke="#0F172A", sw=0.18)
    for wx0, wx1 in [(1000, 2000), (6000, 7000)]:
        sh.rect(*ef.rect_mm(wx0, Z_WSILL - 50, wx1, Z_WSILL), fill="#93C5FD", stroke="#0F172A", sw=0.18)
        cx = (wx0 + wx1) / 2.0
        sh.rect(*ef.rect_mm(cx - 25, Z_FFL + 50, cx + 25, Z_WSILL - 50), fill="#93C5FD", stroke="#0F172A", sw=0.18)
    # Transom headers & clerestory top tracks (when upper frieze exists)
    for hx0, hx1 in [(650, 2650), (3000, 5000), (5350, 7350)]:
        sh.rect(*ef.rect_mm(hx0, Z_LHEAD, hx1, Z_LHEAD + 106), fill="#1E3A8A", stroke="#0F172A", sw=0.24)
        if v.cler_b > Z_LHEAD + 120:
            sh.rect(*ef.rect_mm(hx0, v.cler_b - 50, hx1, v.cler_b), fill="#93C5FD", stroke="#0F172A", sw=0.18)
        if zf_top > v.cler_t + 40:
            sh.rect(*ef.rect_mm(hx0, v.cler_t, hx1, v.cler_t + 50), fill="#93C5FD", stroke="#0F172A", sw=0.18)

    sh.rect(*ef.rect_mm(5000, Z_FFL, 5350, zf_top), fill="#FEF3C7", stroke="#D97706", sw=0.25, dash="1.2,0.8", opacity=0.45)
    sh.text(ef.x(5175), ef.y(1300), "SOLID PIER", size=1.45, weight="bold", fill="#92400E", anchor="middle", rotate=-90)
    for oid, _, ox0, ox1, oz0, oz1 in v.front_openings:
        sh.text(ef.x((ox0 + ox1) / 2), ef.y((oz0 + oz1) / 2), f"{oid}: {int(ox1-ox0)}×{int(oz1-oz0)}", size=1.55, weight="bold", fill="#334155", anchor="middle")
    sh.dim_h(ef.x(STR_X0), ef.x(STR_X1), ef.y(-200), ef.y(Z_FFL), ef.y(Z_FFL), "7710 (X=145..7855)", text_dy=2.6, font_size=1.8)

    # 2. REAR WALL
    sh.view_title(18, y_title_r, f"Panel WR-01 — Rear Wall Frame ({v.short_dims}, Y = {int(v.rw_y0)}..{int(v.rw_y1)}, 600 c/c)", "1:50")
    er = ElevTransform(ox=24.0, oy=oy_bot, denom=50, span_h=EXT_W)
    zr_top = v.z_joist_bot(v.rw_y0 + 53.0)
    sh.rect(*er.rect_mm(STR_X0, Z_FFL, STR_X1, Z_FFL + 50), fill="#93C5FD", stroke="#1E3A8A", sw=0.2)
    sh.rect(*er.rect_mm(STR_X0, zr_top - 50, STR_X1, zr_top), fill="#93C5FD", stroke="#1E3A8A", sw=0.2)
    for x0, x1 in [(145, 195), (201, 251)] + [(xc - 25, xc + 25) for xc in REAR_STUD_XS] + [(7749, 7799), (7805, 7855)]:
        sh.rect(*er.rect_mm(x0, Z_FFL + 50, x1, zr_top - 50), fill="#93C5FD", stroke="#0F172A", sw=0.18)
    # Mid-height horizontal lateral restraint / OSB seam nogging for 3.5m & 4.0m!
    if v.max_h > 3000:
        z_nog = Z_FFL + 2440.0
        sh.rect(*er.rect_mm(STR_X0 + 50, z_nog - 25, STR_X1 - 50, z_nog + 25), fill="#60A5FA", stroke="#1E3A8A", sw=0.2)
    for zb0, zb1, zlbl, lbl in [(1820, 2390, 2245, "HIGH PLANT/SHELVING BACKING (80L CYLINDER)"), (750, 1100, 925, "LOW SERVICE / BENCH BACKING")]:
        sh.rect(*er.rect_mm(2511, zb0, 5030, zb1), fill="#FEF3C7", stroke="#D97706", sw=0.26, dash="1.5,0.9", opacity=0.65)
        sh.text(er.x(3770), er.y(zlbl), lbl, size=1.5, weight="bold", fill="#92400E", anchor="middle", halo=True)
    sh.circle(er.x(1700), er.y(2331), 1.5, fill="#DBEAFE", stroke="#1D4ED8", sw=0.25)
    sh.circle(er.x(3900), er.y(2100), 1.5, fill="#E0F2FE", stroke="#0284C7", sw=0.25, dash="0.7,0.5")
    sh.dim_h(er.x(STR_X0), er.x(STR_X1), er.y(-200), er.y(Z_FFL), er.y(Z_FFL), f"7710 (13 STUDS @ 600 c/c, H≈{int(zr_top-Z_FFL)} mm)", text_dy=2.6, font_size=1.8)

    # 3 & 4. LEFT & RIGHT RAKED SIDE WALLS
    side_ox_l = 200.0 if v.ext_d > 4000 else 214.0
    side_ox_r = 306.0 if v.ext_d > 4000 else 312.0
    for title, ox_s, flip_s in [("Panel WL-01 — Left Raked Wall (X = 145..251)", side_ox_l, True), ("Panel WRt-01 — Right Raked Wall (X = 7749..7855)", side_ox_r, False)]:
        sh.view_title(ox_s - 6, 19, title, "1:50")
        es = ElevTransform(ox_s, oy_top, denom=50, flip_h=flip_s, span_h=v.ext_d)
        sh.rect(*es.rect_mm(FW_Y1, Z_FFL, v.rw_y0, Z_FFL + 50), fill="#93C5FD", stroke="#1E3A8A", sw=0.2)
        zt0, zt1 = v.z_joist_bot(FW_Y1), v.z_joist_bot(v.rw_y0)
        sh.poly([(es.x(FW_Y1), es.y(zt0 - 50)), (es.x(v.rw_y0), es.y(zt1 - 50)), (es.x(v.rw_y0), es.y(zt1)), (es.x(FW_Y1), es.y(zt0))], fill="#93C5FD", stroke="#1E3A8A", sw=0.22)
        for y0, y1 in [(FW_Y1, FW_Y1 + 50)] + [(yc - 25, yc + 25) for yc in v.side_stud_ys] + [(v.rw_y0 - 50, v.rw_y0)]:
            sh.poly([(es.x(y0), es.y(Z_FFL + 50)), (es.x(y1), es.y(Z_FFL + 50)), (es.x(y1), es.y(v.z_joist_bot(y1) - 50)), (es.x(y0), es.y(v.z_joist_bot(y0) - 50))], fill="#93C5FD", stroke="#0F172A", sw=0.18)
        if v.max_h > 3000:
            z_nog = Z_FFL + 2440.0
            sh.rect(*es.rect_mm(FW_Y1 + 50, z_nog - 25, v.rw_y0 - 50, z_nog + 25), fill="#60A5FA", stroke="#1E3A8A", sw=0.18)
        sh.dim_h(min(es.x(FW_Y1), es.x(v.rw_y0)), max(es.x(FW_Y1), es.x(v.rw_y0)), es.y(-200), es.y(Z_FFL), es.y(Z_FFL), f"{int(v.rw_y0 - FW_Y1)} (600 c/c)", text_dy=2.6, font_size=1.75)

    slenderness_note = (
        f"• Taller Stud Slenderness ({v.tag}): Mid-height horizontal nogging row shown at Z={int(Z_FFL+2440)} mm (2440 mm OSB seam); LGSF SE to verify 106 mm vs 120–150 mm stud gauge."
        if v.max_h > 3000
        else "• External Racking Diaphragm: 12 mm Structural OSB3 sheathing screw-fixed externally across all 4 walls."
    )
    sh.note_box(
        208, y_title_r + 6, 196, f"External Wall Panel Framing Key ({v.tag})",
        [
            "• Dark Blue Members: Double Boxed 106×100 mm King Posts & Boxed 106 mm Headers.",
            "• Light Blue Members: Standard 106×50 mm LGSF C-Studs (@ 600 mm c/c) & 50 mm U-Tracks.",
            "• Amber Dashed Zones: Front Solid Pier X=5000..5350 (future partition landing) & Rear Backing X=2511..5030.",
            slenderness_note,
            f"• Raked Side Walls: Continuous 4.0° slope matching joist soffit z = {int(v.z_joist_bot(0))} - 0.070·y (mm).",
            "• All Structural Openings (SO) are exact nominal frame openings — verify tolerance with GL-01.",
        ],
        size=1.8, leading=2.95,
    )
    sh.scale_bar(20, 264, 50)
    sh.save(out_dir, "ST-03_External_Wall_Panel_Elevations")


def build_st_04(out_dir: Path) -> None:
    v = get_variant()
    p_denom = 25 if v.max_h <= 3000 else 50
    sh = A3Sheet(
        dwg_no="ST-04",
        title=f"INTERNAL WASHROOM PARTITION FRAMING & SCHEDULE ({v.tag})",
        pack_label="Pack 03 — LGSF Manufacturer",
        scale_text=f"1:{p_denom}",
        status="FOR STRUCTURAL TENDER & DETAILING",
    )

    oy_p = 132.0 if p_denom == 25 else 116.0
    ox_p2 = 156.0 if p_denom == 25 else 148.0
    sh.view_title(18, 20, f"Panel WP-01 — Front Partition (Y={int(v.bath_part_front_y0)}..{int(v.bath_part_front_y1)})", f"1:{p_denom}")
    ep1 = ElevTransform(ox=28.0, oy=oy_p, denom=p_denom, span_h=2242.0)
    z_p1_top = v.z_joist_bot(v.bath_part_front_y0 + 71.0)
    sh.rect(*ep1.rect_mm(0, Z_FFL, 1262, Z_FFL + 50), fill="#93C5FD", stroke="#1E3A8A", sw=0.22)
    sh.rect(*ep1.rect_mm(2100, Z_FFL, 2242, Z_FFL + 50), fill="#93C5FD", stroke="#1E3A8A", sw=0.22)
    sh.rect(*ep1.rect_mm(0, z_p1_top - 50, 2242, z_p1_top), fill="#93C5FD", stroke="#1E3A8A", sw=0.22)
    for h0, h1 in [(0, 50), (323, 373)]:
        sh.rect(*ep1.rect_mm(h0, Z_FFL + 50, h1, z_p1_top - 50), fill="#93C5FD", stroke="#0F172A", sw=0.2)
    sh.rect(*ep1.rect_mm(373, Z_FFL + 50, 1262, Z_FFL + POCKET_DOOR_H), fill="#E2E8F0", stroke="#334155", sw=0.24, dash="2.0,1.0")
    sh.text(ep1.x(817), ep1.y(1300), "889 CASSETTE", size=1.65 if p_denom == 25 else 1.4, weight="bold", fill="#1E293B", anchor="middle")
    sh.text(ep1.x(817), ep1.y(1060), "(NO FIXINGS)", size=1.45 if p_denom == 25 else 1.25, weight="bold", fill="#DC2626", anchor="middle")
    sh.rect(*ep1.rect_mm(373, Z_FFL + POCKET_DOOR_H, 2100, Z_FFL + POCKET_DOOR_H + 80), fill="#1E3A8A", stroke="#0F172A", sw=0.24)
    for hc in [600, 1000, 1400, 1800]:
        sh.rect(*ep1.rect_mm(hc - 25, Z_FFL + POCKET_DOOR_H + 80, hc + 25, z_p1_top - 50), fill="#93C5FD", stroke="#0F172A", sw=0.18)
    for h0, h1 in [(2100, 2150), (2192, 2242)]:
        sh.rect(*ep1.rect_mm(h0, Z_FFL + 50, h1, z_p1_top - 50), fill="#1D4ED8", stroke="#0F172A", sw=0.2)
    sh.rect(*ep1.rect_mm(1262, Z_FFL, 2100, Z_FFL + POCKET_DOOR_H), fill="#FFFFFF", stroke="#0F172A", sw=0.26)
    sh.text(ep1.x(1681), ep1.y(1280), "838×1981", size=1.75 if p_denom == 25 else 1.45, weight="bold", fill="#0F172A", anchor="middle")
    sh.text(ep1.x(1681), ep1.y(1040), "OPENING", size=1.55 if p_denom == 25 else 1.3, fill="#1D4ED8", anchor="middle")
    sh.dim_h(ep1.x(0), ep1.x(373), ep1.y(-200), ep1.y(Z_FFL), ep1.y(Z_FFL), "373", text_dy=2.8, font_size=1.6)
    sh.dim_h(ep1.x(373), ep1.x(1262), ep1.y(-200), ep1.y(Z_FFL), ep1.y(Z_FFL), "889", text_dy=2.8, font_size=1.65)
    sh.dim_h(ep1.x(1262), ep1.x(2100), ep1.y(-200), ep1.y(Z_FFL), ep1.y(Z_FFL), "838", text_dy=2.8, font_size=1.65)
    sh.dim_v(ep1.y(Z_FFL + POCKET_DOOR_H), ep1.y(Z_FFL), ep1.x(2380), ep1.x(2242), ep1.x(2242), "1981", text_dx=2.2, font_size=1.7)

    sh.view_title(ox_p2 - 6, 20, "Panel WP-02 — Right Return (X=2369..2511)", f"1:{p_denom}")
    ep2 = ElevTransform(ox=ox_p2, oy=oy_p, denom=p_denom, span_h=1324.0)
    sh.rect(*ep2.rect_mm(0, Z_FFL, 1324, Z_FFL + 50), fill="#93C5FD", stroke="#1E3A8A", sw=0.2)
    z0_r, z1_r = v.z_joist_bot(v.bath_part_front_y0 + 18.0), v.z_joist_bot(v.bath_y1)
    sh.poly([(ep2.x(0), ep2.y(z0_r - 50)), (ep2.x(1324), ep2.y(z1_r - 50)), (ep2.x(1324), ep2.y(z1_r)), (ep2.x(0), ep2.y(z0_r))], fill="#93C5FD", stroke="#1E3A8A", sw=0.22)
    for h0, h1 in [(0, 50), (420, 470), (540, 590), (1095, 1145), (1274, 1324)]:
        za, zb = v.z_joist_bot(v.bath_part_front_y0 + 18.0 + h0) - 50, v.z_joist_bot(v.bath_part_front_y0 + 18.0 + h1) - 50
        sh.poly([(ep2.x(h0), ep2.y(Z_FFL + 50)), (ep2.x(h1), ep2.y(Z_FFL + 50)), (ep2.x(h1), ep2.y(zb)), (ep2.x(h0), ep2.y(za))], fill="#93C5FD", stroke="#0F172A", sw=0.2)
    sh.rect(*ep2.rect_mm(590, Z_FFL + 50, 1095, 1400), fill="#DBEAFE", stroke="#1D4ED8", sw=0.24, dash="1.5,0.9")
    sh.text(ep2.x(842), ep2.y(960), "505 BAY", size=1.55 if p_denom == 25 else 1.35, weight="bold", fill="#1E40AF", anchor="middle")
    sh.text(ep2.x(842), ep2.y(760), "CISTERN", size=1.45 if p_denom == 25 else 1.25, fill="#1E40AF", anchor="middle")
    sh.dim_h(ep2.x(0), ep2.x(1324), ep2.y(-200), ep2.y(Z_FFL), ep2.y(Z_FFL), "1324 (4.0°)", text_dy=2.8, font_size=1.7)

    sh.table(
        18, 152, [18, 42, 34, 34, 34, 86],
        ["ID", "Panel / Location", "SO Width", "SO Height", "Sill / Head Z", "Structural Header & Jamb Spec"],
        [
            ["D1", "WF-01 Front Centre", "2000 mm", "2100 mm", "231 / 2331", "Double boxed 106×100 king posts + 106 boxed transom"],
            ["W1", "WF-01 Front Left", "1000 mm", "1905 mm", "426 / 2331", "Double boxed jambs + sill track + 2000 boxed transom"],
            ["W2", "WF-01 Front Right", "1000 mm", "1905 mm", "426 / 2331", "Double boxed jambs + sill track + 2000 boxed transom"],
            ["C1", "WF-01 Clerestory L", "2000 mm", f"{int(v.cler_h)} mm", f"{int(v.cler_b)} / {int(v.cler_t)}", "Continuous boxed 106 mm front roof ring-header above"],
            ["C2", "WF-01 Clerestory C", "2000 mm", f"{int(v.cler_h)} mm", f"{int(v.cler_b)} / {int(v.cler_t)}", "Continuous boxed 106 mm front roof ring-header above"],
            ["C3", "WF-01 Clerestory R", "2000 mm", f"{int(v.cler_h)} mm", f"{int(v.cler_b)} / {int(v.cler_t)}", "Continuous boxed 106 mm front roof ring-header above"],
            ["ID1", "WP-01 Washroom", "838 mm", "1981 mm", "231 / 2212", "889 mm steel pocket cassette + overhead slider track"],
        ],
        row_h=5.6, header_h=5.6, font_size=1.75, title=f"Structural Openings Schedule ({v.tag}) — CSV: LGSF_OPENINGS_AND_MEMBERS.csv", aligns=["center", "start", "end", "end", "center", "start"],
    )

    n_bridg = 20 * len(v.screw_ys[1:-1])
    n_rj = len(v.roof_joist_xs) + 2
    n_side_studs = 2 * (len(v.side_stud_ys) + 2)
    sh.note_box(
        248, 20, 156, f"LGSF Member Count Summary ({v.short_dims})",
        [
            f"• Floor Chassis (Z=53..159): 4 perimeter rim beams + 19 joists @ 400 c/c",
            f"  + {n_bridg} bridging blocks ({len(v.screw_ys[1:-1])} spine row(s), 106×50 C-section).",
            f"• External Walls (H = {int(v.max_h)}, D = {int(v.ext_d)}): {25 + n_side_studs} standard 106×50 C-studs",
            "  + 10 double boxed 106×100 mm king posts + 3 boxed transom headers.",
            f"• Roof Framing (4.0° slope): {n_rj}× {int(v.roof_joist_d)}×50 roof joists ({len(v.roof_joist_xs)} @ {int(v.roof_joist_cc)} c/c + 2 verge)",
            f"  + 1 continuous 7710 mm boxed {int(v.roof_joist_d)} mm front ring-header + 1 rear rim joist.",
            f"• Washroom Partitions (Full-Height to Z≈{int(z_p1_top)} mm): 106×50 mm @ 400 c/c,",
            "  889 mm pocket cassette bay (838 mm door), 505 mm concealed cistern bay.",
            "• Structural Backing: Heavy steel noggings at rear wall X=2511..5030.",
            "• CSV Schedule: LGSF_OPENINGS_AND_MEMBERS.csv",
        ],
        size=1.8, leading=3.1,
    )

    sh.scale_bar(20, 258, p_denom)
    sh.save(out_dir, "ST-04_Internal_Partition_Framing_and_Schedule")

    h_front_stud = int(round(v.z_joist_bot(185.0) - (Z_FFL + 50)))
    h_rear_stud = int(round(v.z_joist_bot(v.rw_y0 + 53.0) - (Z_FFL + 100)))
    h_side_avg = int(round((v.z_joist_bot(FW_Y1) + v.z_joist_bot(v.rw_y0)) / 2.0 - (Z_FFL + 100)))
    fl_span = int(v.str_y1 - STR_Y0 - 100)
    side_trk_len = int(v.rw_y0 - FW_Y1)
    rj_len = int(round((v.rw_y1 - 50 - FW_Y1) * math.hypot(1.0, abs(ROOF_SLOPE))))
    rows = [
        ["FLOOR", "Floor_RimBeam_Front", "106x50 C-Rim", 1, 7710, "X=145..7855, Y=132..182, Z=53..159", "Bears on 5 front ground screws"],
        ["FLOOR", "Floor_RimBeam_Rear", "106x50 C-Rim", 1, 7710, f"X=145..7855, Y={int(v.str_y1-50)}..{int(v.str_y1)}, Z=53..159", "Bears on 5 rear ground screws"],
        ["FLOOR", "Floor_RimBeam_Sides", "106x50 C-Rim", 2, fl_span, f"X=145 & X=7805, Y=182..{int(v.str_y1-50)}, Z=53..159", "Left & right perimeter rim"],
        ["FLOOR", "Floor_Joists_400cc", "106x50 C-Joist", 19, fl_span, "X=400..7600 @ 400 c/c, Z=53..159", "Domestic 1.5 kN/m2 + partition allow."],
        ["FLOOR", "Floor_MidBridging", "106x50 Blocking", n_bridg, 350, f"{len(v.screw_ys[1:-1])} spine row(s) over interior screws", f"5x{len(v.screw_ys)} ({v.screw_count}) ground screw grid"],
        ["WALL_FRONT", "WF-01_BotTrack", "106x50 U-Track", 2, 2855, "X=145..3000 & 5000..7855, Z=231..281", "Cut cleanly at 2000mm French door"],
        ["WALL_FRONT", "WF-01_FullKingPosts", "106x100 Boxed", 6, h_front_stud, "X=600,2700,2950,5050,5300,7400", f"Full-height king posts ({v.short_dims})"],
        ["WALL_FRONT", "WF-01_LowerKingPosts", "106x100 Boxed", 4, 2050, "X=950,2050,5950,7050, Z=281..2331", "Window W1/W2 jamb king posts"],
        ["WALL_FRONT", "WF-01_CornerAndInfill", "106x50 C-Stud", 6, h_front_stud, "Corners + X=2350 & X=5650", "4 corner studs + 2 lower infill studs"],
        ["WALL_FRONT", "WF-01_BoxedTransoms", "106x106 Boxed", 3, 2000, f"X=650..2650, 3000..5000, 5350..7350 ({int(v.transom_h)}mm band)", "Transom lintels separating main & clerestory"],
        ["WALL_REAR", "WR-01_Tracks", "106x50 U-Track", 2, 7710, f"X=145..7855, Y={int(v.rw_y0)}..{int(v.rw_y1)}", "Bottom + raked top track"],
        ["WALL_REAR", "WR-01_Studs_600cc", "106x50 C-Stud", 17, h_rear_stud, "4 corner + 13 @ 600 c/c (X=400..7600)", f"Rear studs ({v.short_dims}); + backing X=2511..5030"],
        ["WALL_SIDES", "WL-01_WRt-01_Tracks", "106x50 U-Track", 4, side_trk_len, "Left X=145..251, Right X=7749..7855", "Bottom flat + top raked 4.0 deg"],
        ["WALL_SIDES", "WL-01_WRt-01_Studs", "106x50 C-Stud", n_side_studs, h_side_avg, f"{len(v.side_stud_ys)+2} per side @ 600 c/c (avg height)", f"Raked 4.0 deg ({v.short_dims})"],
        ["ROOF", "Roof_FrontBoxedHeader", f"{int(v.roof_joist_d)}x106 Boxed", 1, 7710, "X=145..7855, Y=132..238", "Continuous front clerestory ring-header"],
        ["ROOF", "Roof_RearRimJoist", f"{int(v.roof_joist_d)}x50 C-Rim", 1, 7710, f"X=145..7855, Y={int(v.rw_y1-50)}..{int(v.rw_y1)}", "Rear eaves rim closure"],
        ["ROOF", f"Roof_Joists_{int(v.roof_joist_cc)}cc", f"{int(v.roof_joist_d)}x50 C-Joist", n_rj, rj_len, f"2 verge + {len(v.roof_joist_xs)} @ {int(v.roof_joist_cc)} c/c, 4.0 deg slope", f"True sloped length across Y=238..{int(v.rw_y1-50)}"],
        ["PARTITION", "WP-01_WashroomFront", "106x50 Stud/Track", 1, 2242, f"X=269..2511, Y={int(v.bath_part_front_y0)}..{int(v.bath_part_front_y1)} (H={int(z_p1_top-Z_FFL)}mm)", "373 svc + 889 pocket cassette + 838 door"],
        ["PARTITION", "WP-02_WashroomRight", "106x50 Stud/Track", 1, 1324, f"X=2369..2511, Y={int(v.bath_part_front_y0+18)}..{int(v.bath_y1)} (full-height)", "400 c/c studs + 505mm concealed cistern bay"],
        ["OPENING_SO", "D1_CentralFrenchDoor", "Structural Opening", 1, 2000, "W=2000 x H=2100 (Z=231..2331, X=3000..5000)", "PAS 24 low-threshold twin French doors"],
        ["OPENING_SO", "W1_FrontLeftWindow", "Structural Opening", 1, 1000, "W=1000 x H=1905 (Z=426..2331, X=1000..2000)", "Part B egress + Part K safety glass"],
        ["OPENING_SO", "W2_FrontRightWindow", "Structural Opening", 1, 1000, "W=1000 x H=1905 (Z=426..2331, X=6000..7000)", "Part B egress + Part K safety glass"],
        ["OPENING_SO", "C1_ClerestoryLeft", "Structural Opening", 1, 2000, f"W=2000 x H={int(v.cler_h)} (Z={int(v.cler_b)}..{int(v.cler_t)}, X=650..2650)", "Trickle vent in head"],
        ["OPENING_SO", "C2_ClerestoryCentre", "Structural Opening", 1, 2000, f"W=2000 x H={int(v.cler_h)} (Z={int(v.cler_b)}..{int(v.cler_t)}, X=3000..5000)", "Trickle vent in head"],
        ["OPENING_SO", "C3_ClerestoryRight", "Structural Opening", 1, 2000, f"W=2000 x H={int(v.cler_h)} (Z={int(v.cler_b)}..{int(v.cler_t)}, X=5350..7350)", "Trickle vent in head"],
        ["OPENING_SO", "ID1_WashroomPocketDoor", "Structural Opening", 1, 838, "W=838 x H=1981 (Z=231..2212, X=1531..2369)", "Part M4(1) pocket slider, 10mm undercut"],
    ]
    write_csv(out_dir / "LGSF_OPENINGS_AND_MEMBERS.csv", ["Zone", "Member_or_Opening_ID", "Section_Type", "Qty", "Nominal_Length_or_Width_mm", "Coordinates_mm", "Engineering_Notes"], rows)


def build_packs_1_to_3(base_dir: Path) -> None:
    p1, p2, p3 = base_dir / "01-planning", base_dir / "02-building-control", base_dir / "03-lgsf-manufacturer"
    build_pl_01(p1); build_pl_02(p1); build_pl_03(p1); build_pl_04(p1)
    build_bc_01(p2); build_bc_02(p2); build_bc_03(p2); build_bc_04(p2)
    build_st_01(p3); build_st_02(p3); build_st_03(p3); build_st_04(p3)
