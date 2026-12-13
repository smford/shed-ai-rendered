"""
Generate Drawing Packs 1, 2, and 3:
  Pack 1 (01-planning):          PL-01, PL-02, PL-03, PL-04
  Pack 2 (02-building-control):  BC-01, BC-02, BC-03, BC-04
  Pack 3 (03-lgsf-manufacturer): ST-01, ST-02, ST-03, ST-04 + LGSF_OPENINGS_AND_MEMBERS.csv
"""

from __future__ import annotations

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
    FRONT_OPENINGS,
    FW_Y0,
    FW_Y1,
    INT_X0,
    INT_X1,
    INT_Y0,
    INT_Y1,
    LW_X0,
    LW_X1,
    POCKET_CAS_X1,
    POCKET_DOOR_H,
    POCKET_DOOR_X0,
    POCKET_DOOR_X1,
    POCKET_SVC_X1,
    PlanTransform,
    REAR_STUD_XS,
    RT_X0,
    RT_X1,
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
    Z_CLER_B,
    Z_CLER_T,
    Z_FFL,
    Z_JOIST_T,
    Z_LHEAD,
    Z_PEST_T,
    Z_PIR_T,
    Z_SCREW_T,
    Z_SKIRT_T,
    Z_WSILL,
    draw_unfurnished_shell_plan,
    write_csv,
    z_joist_bot,
    z_joist_top,
    z_roof_top,
)


# ==============================================================================
# PACK 1: LOCAL COUNCIL — PLANNING PERMISSION
# ==============================================================================
def build_pl_01(out_dir: Path) -> None:
    sh = A3Sheet(
        dwg_no="PL-01",
        title="PROPOSED SITE / BLOCK PLAN & OS LOCATION PLACEHOLDER",
        pack_label="Pack 01 — Local Council: Planning Permission",
        scale_text="1:200 & 1:1250",
        status="FOR PLANNING",
    )

    # 1:200 Site / Block Plan on Left (1000 mm = 5.0 mm)
    sh.view_title(18, 22, "Proposed Site / Block Plan", "1:200")
    tf = PlanTransform(ox=78.0, oy=106.0, denom=200)

    # Garden plot area (X = -1000..9000, Y = -14000..5000 -> 50 x 95 mm)
    px0, py0, pw, ph = tf.rect_mm(-1000, -14000, 9000, 5000)
    sh.rect(px0, py0, pw, ph, fill="#F7FAF5", stroke="none", sw=0)

    # Indicative lawn & path context
    sh.text(tf.x(4000), tf.y(-2500), "EXISTING REAR GARDEN", size=1.9, fill="#4B5563", anchor="middle")
    sh.text(tf.x(4000), tf.y(-3150), "(TBC ON SITE SURVEY)", size=1.65, fill="#6B7280", anchor="middle")

    # Indicative Rainwater Soakaway Zone (>= 5.0m from outbuilding)
    sk_x, sk_y, sk_w, sk_h = tf.rect_mm(1000, -7200, 2600, -5600)
    sh.rect(sk_x, sk_y, sk_w, sk_h, fill="#DBEAFE", stroke="#1D4ED8", sw=0.25, dash="1.5,1.0")
    sh.text((sk_x + sk_w / 2), sk_y + sk_h / 2 + 0.7, "SOAKAWAY", size=1.6, weight="bold", fill="#1E40AF", anchor="middle")
    sh.text((sk_x + sk_w / 2), sk_y + sk_h + 2.8, "BRE 365 (≥5.0m)", size=1.6, fill="#1E40AF", anchor="middle")
    # Indicative rainwater pipe run from rear-left downpipe to soakaway
    sh.poly(
        [
            (tf.x(150), tf.y(4055)),
            (tf.x(-450), tf.y(4055)),
            (tf.x(-450), tf.y(-6400)),
            (tf.x(1000), tf.y(-6400)),
        ],
        fill="none",
        stroke="#2563EB",
        sw=0.25,
        dash="2.0,1.0",
        close=False,
    )
    sh.dim_v(tf.y(0), tf.y(-5600), tf.x(7400), tf.x(2600), tf.x(2600), "≥ 5000 (TBC)", text_dx=-1.6, color="#1D4ED8", font_size=1.75)

    # Indicative Main Dwelling outline at bottom (TBC distance)
    hx, hy, hw, hh = tf.rect_mm(-400, -14000, 8400, -11200)
    sh.rect(hx, hy, hw, hh, fill="#E5E7EB", stroke="#4B5563", sw=0.3, dash="2.5,1.2")
    sh.text(tf.x(4000), hy + hh / 2 - 0.8, "EXISTING MAIN DWELLING", size=1.9, weight="bold", fill="#374151", anchor="middle")
    sh.text(tf.x(4000), hy + hh / 2 + 2.4, "(DISTANCE & FOOTPRINT TBC)", size=1.65, fill="#4B5563", anchor="middle")
    sh.dim_v(tf.y(0), tf.y(-11200), tf.x(9800), tf.x(8000), tf.x(8400), "DIST. TO HOUSE (TBC)", text_dx=2.8, color="#475569", font_size=1.85)

    # Red-line Planning Application Boundary (slightly offset inside plot)
    rx0, ry0, rw, rh = tf.rect_mm(-1000, -14000, 9000, 5000)
    sh.rect(rx0, ry0, rw, rh, fill="none", stroke="#DC2626", sw=0.55)
    sh.text(rx0 + 1.5, ry0 - 1.5, "RED LINE — APPLICATION SITE BOUNDARY (TBC)", size=1.85, weight="bold", fill="#DC2626")

    # Proposed Outbuilding footprint & roof overhang/gutter
    bx, by, bw, bh = tf.rect_mm(0, 0, EXT_W, EXT_D)
    sh.rect(bx, by, bw, bh, fill="#94A3B8", stroke="#0F172A", sw=0.45)
    # Roof fall hatch & overhang
    gx, gy, gw, gh = tf.rect_mm(0, EXT_D, EXT_W, Y_GUTTER_OUT)
    sh.rect(gx, gy, gw, gh, fill="#CBD5E1", stroke="#1E293B", sw=0.22, dash="1.4,0.8")
    sh.text(tf.x(4000), tf.y(2200), "PROPOSED WORKSHOP & GYM", size=2.1, weight="bold", fill="#0F172A", anchor="middle", halo=True)
    sh.text(tf.x(4000), tf.y(1400), "8000 × 4000 mm (32.00 m² GEA)", size=1.8, fill="#0F172A", anchor="middle", halo=True)

    # Setback dimension chains
    sh.dim_h(tf.x(BOUND_L), tf.x(0), tf.y(-900), tf.y(0), tf.y(0), "1000", text_dy=3.1, color="#DC2626", font_size=1.9)
    sh.dim_h(tf.x(0), tf.x(EXT_W), tf.y(-900), tf.y(0), tf.y(0), "8000", text_dy=3.1, color="#0F172A", font_size=1.9)
    sh.dim_h(tf.x(EXT_W), tf.x(BOUND_R), tf.y(-900), tf.y(0), tf.y(0), "1000", text_dy=3.1, color="#DC2626", font_size=1.9)
    sh.dim_v(tf.y(BOUND_REAR), tf.y(Y_GUTTER_OUT), tf.x(-2200), tf.x(0), tf.x(0), "890 GUTTER", text_dx=-1.4, color="#DC2626", font_size=1.75)
    sh.dim_v(tf.y(EXT_D), tf.y(0), tf.x(-2200), tf.x(0), tf.x(0), "4000", text_dx=-1.4, color="#0F172A", font_size=1.9)
    sh.dim_v(tf.y(BOUND_REAR), tf.y(EXT_D), tf.x(9800), tf.x(8000), tf.x(8000), "1000 WALL", text_dx=2.6, color="#DC2626", font_size=1.75)

    # Boundary labels
    sh.text(tf.x(-1000) - 1.5, tf.y(2200), "LEFT BOUNDARY", size=1.75, weight="bold", fill="#DC2626", anchor="middle", rotate=-90)
    sh.text(tf.x(9000) + 2.8, tf.y(2200), "RIGHT BOUNDARY", size=1.75, weight="bold", fill="#DC2626", anchor="middle", rotate=-90)
    sh.text(tf.x(4000), tf.y(BOUND_REAR) - 4.5, "REAR BOUNDARY (Y = +5000)", size=1.85, weight="bold", fill="#DC2626", anchor="middle")

    # 1:1250 OS Location Plan Placeholder (Upper Right)
    sh.view_title(225, 22, "OS Location Plan Placeholder", "1:1250")
    sh.rect(225, 32, 178, 112, fill="#F8FAFC", stroke="#334155", sw=0.4, dash="3.0,1.5")
    sh.line(225, 32, 403, 144, stroke="#E2E8F0", sw=0.2)
    sh.line(403, 32, 225, 144, stroke="#E2E8F0", sw=0.2)
    sh.rect(256, 66, 116, 44, fill="#FFFFFF", stroke="#64748B", sw=0.3)
    sh.text(314, 77, "INSERT LICENSED ORDNANCE SURVEY 1:1250 EXTRACT", size=2.6, weight="bold", fill="#0F172A", anchor="middle")
    sh.text_lines(
        314,
        83,
        [
            "Mandatory UK Planning Portal Validation Requirement:",
            "• Minimum 1:1250 scale centred on application site (up-to-date OS MasterMap)",
            "• Show at least two named roads and surrounding properties",
            "• Edge application site in RED and other owned land in BLUE",
            "• Confirm true North arrow & OS Licence Number prior to submission",
        ],
        size=1.95,
        leading=3.1,
        fill="#334155",
        anchor="middle",
    )

    # Planning Site Notes Box (Mid Right)
    sh.note_box(
        225,
        152,
        178,
        "Planning Site & Boundary Compliance Notes",
        [
            "1. Proposed Use: Detached Hobby Workshop & Home Gym strictly incidental to main dwelling.",
            "2. External Footprint: 8000 × 4000 mm (32.00 m² GEA); Internal GIA: 25.93 m² (< 30 m²).",
            "3. Boundary Setbacks: 1000 mm clear to Left, Right & Rear walls; 890 mm clear from rear gutter.",
            "4. Zero Boundary Encroachment: No eaves, fascia, gutter or foundation crosses site boundaries.",
            "5. Maximum Height: 3000 mm at front edge, sloping 4.0° down to 2720 mm at rear boundary.",
            "6. Non-Combustible Boundary Walls: Left, Right & Rear clad in Euroclass A1 Anthracite steel.",
            "7. Surface Water: Rear gutter routed via 68 mm downpipe to BRE 365 soakaway (≥ 5.0 m clear).",
            "8. Site Survey TBC: Confirm true North, exact distance to main house & ground levels before issue.",
        ],
        size=1.85,
        leading=2.85,
    )

    # Bottom-left Scale bar & North Arrow
    sh.scale_bar(20, 258, 200)
    sh.north_arrow(110, 260, r=7.5, label="N (TBC)")
    sh.note_box(
        135,
        244,
        142,
        "Legend",
        [
            "Red Solid Line: Application Site Boundary (TBC)",
            "Dashed Blue Line: Surface Water Drainage to Soakaway",
            "Grey Block: Proposed Outbuilding Footprint (8000 × 4000)",
            "Dashed Perimeter at Rear: 45 mm Overhang + 110 mm Gutter",
        ],
        size=1.8,
        leading=2.7,
        accent="#334155",
    )

    sh.save(out_dir, "PL-01_Site_Block_Plan")


def build_pl_02(out_dir: Path) -> None:
    sh = A3Sheet(
        dwg_no="PL-02",
        title="PROPOSED UNFURNISHED FLOOR PLAN & ROOF PLAN",
        pack_label="Pack 01 — Local Council: Planning Permission",
        scale_text="1:50 & 1:100",
        status="FOR PLANNING",
    )

    # 1:50 Proposed Unfurnished Floor Plan (Left)
    sh.view_title(18, 22, "Proposed Floor Plan (Unfurnished Incidental Outbuilding)", "1:50")
    tf = PlanTransform(ox=54.0, oy=192.0, denom=50)
    draw_unfurnished_shell_plan(sh, tf, show_boundaries=True, show_openings=True, show_wall_layers=False, show_pocket_door=True)

    # Room labels (strictly unfurnished incidental use!)
    sh.text(tf.x(5100), tf.y(2050), "HOBBY WORKSHOP & HOME GYM", size=3.1, weight="bold", fill="#0F172A", anchor="middle")
    sh.text(tf.x(5100), tf.y(1700), "(Incidental to Main Dwelling — Open Unfurnished Floor)", size=2.0, fill="#475569", anchor="middle")
    sh.text(tf.x(5100), tf.y(1350), "Main Space: 23.16 m²   |   FFL +0.231 m", size=2.1, weight="bold", fill="#1E293B", anchor="middle")
    sh.text(tf.x(5100), tf.y(1020), "Ceiling: Unlined Exposed Roof Joists (H = 2.51m → 2.23m)", size=1.85, fill="#475569", anchor="middle")

    sh.text(tf.x(1320), tf.y(3230), "WASHROOM / WC", size=2.2, weight="bold", fill="#0F172A", anchor="middle")
    sh.text(tf.x(1320), tf.y(2960), "2100 × 1200 mm", size=1.85, fill="#334155", anchor="middle")
    sh.text(tf.x(1320), tf.y(2710), "2.52 m²", size=1.9, weight="bold", fill="#334155", anchor="middle")

    # Pocket door callout
    sh.callout(
        tf.x(1950),
        tf.y(2460),
        tf.x(2800),
        tf.y(2780),
        ["838 × 1981 mm Pocket Sliding Door", "(Accessible Width, 10 mm Undercut)"],
        anchor="start",
        size=1.8,
    )

    # External dimension chains
    sh.dim_h(tf.x(BOUND_L), tf.x(0), tf.y(-1250), tf.y(0), tf.y(0), "1000", text_dy=3.0, color="#DC2626")
    sh.dim_h(tf.x(0), tf.x(EXT_W), tf.y(-1250), tf.y(0), tf.y(0), "8000 OVERALL EXTERNAL", text_dy=3.0, color="#0F172A")
    sh.dim_h(tf.x(EXT_W), tf.x(BOUND_R), tf.y(-1250), tf.y(0), tf.y(0), "1000", text_dy=3.0, color="#DC2626")

    # Front opening chain
    sh.dim_h(tf.x(0), tf.x(1000), tf.y(-600), tf.y(0), tf.y(0), "1000", text_dy=-1.1, font_size=1.75)
    sh.dim_h(tf.x(1000), tf.x(2000), tf.y(-600), tf.y(0), tf.y(0), "1000 W1", text_dy=-1.1, font_size=1.75)
    sh.dim_h(tf.x(2000), tf.x(3000), tf.y(-600), tf.y(0), tf.y(0), "1000", text_dy=-1.1, font_size=1.75)
    sh.dim_h(tf.x(3000), tf.x(5000), tf.y(-600), tf.y(0), tf.y(0), "2000 FRENCH DOOR", text_dy=-1.1, font_size=1.75)
    sh.dim_h(tf.x(5000), tf.x(6000), tf.y(-600), tf.y(0), tf.y(0), "1000", text_dy=-1.1, font_size=1.75)
    sh.dim_h(tf.x(6000), tf.x(7000), tf.y(-600), tf.y(0), tf.y(0), "1000 W2", text_dy=-1.1, font_size=1.75)
    sh.dim_h(tf.x(7000), tf.x(8000), tf.y(-600), tf.y(0), tf.y(0), "1000", text_dy=-1.1, font_size=1.75)

    # Vertical external & setback dimensions
    sh.dim_v(tf.y(EXT_D), tf.y(0), tf.x(-600), tf.x(0), tf.x(0), "4000 OVERALL", text_dx=-1.4, color="#0F172A")
    sh.dim_v(tf.y(BOUND_REAR), tf.y(Y_GUTTER_OUT), tf.x(-600), tf.x(0), tf.x(0), "890 GUTTER", text_dx=-1.4, color="#DC2626", font_size=1.7)
    sh.dim_v(tf.y(BOUND_REAR), tf.y(EXT_D), tf.x(8550), tf.x(8000), tf.x(8000), "1000 WALL", text_dx=2.5, color="#DC2626", font_size=1.7)
    sh.dim_v(tf.y(INT_Y1), tf.y(INT_Y0), tf.x(7350), tf.x(INT_X1), tf.x(INT_X1), "3475 INT.", text_dx=-1.3, color="#334155", font_size=1.8)
    sh.dim_h(tf.x(INT_X0), tf.x(INT_X1), tf.y(580), tf.y(INT_Y0), tf.y(INT_Y0), "7462 INTERNAL CLEAR (GIA = 25.93 m²)", text_dy=-1.1, color="#334155", font_size=1.8)

    # Boundary captions
    sh.text(tf.x(4000), tf.y(BOUND_REAR) - 2.2, "REAR SITE BOUNDARY (Y = +5000)", size=1.85, weight="bold", fill="#DC2626", anchor="middle")
    sh.text(tf.x(BOUND_L) - 2.0, tf.y(2000), "LEFT BOUNDARY", size=1.75, weight="bold", fill="#DC2626", anchor="middle", rotate=-90)
    sh.text(tf.x(BOUND_R) + 3.0, tf.y(2000), "RIGHT BOUNDARY", size=1.75, weight="bold", fill="#DC2626", anchor="middle", rotate=-90)

    # 1:100 Proposed Roof Plan (Upper Right)
    sh.view_title(272, 22, "Proposed Roof Plan", "1:100")
    rt = PlanTransform(ox=292.0, oy=106.0, denom=100)
    # Boundaries
    sh.poly(
        [(rt.x(-1000), rt.y(0)), (rt.x(-1000), rt.y(5000)), (rt.x(9000), rt.y(5000)), (rt.x(9000), rt.y(0))],
        fill="none",
        stroke="#DC2626",
        sw=0.3,
        dash="3.5,1.5,0.7,1.5",
        close=False,
    )
    # Roof plane (8000 x 4045)
    rx, ry, rw, rh = rt.rect_mm(0, 0, EXT_W, Y_ROOF_OVERHANG)
    sh.rect(rx, ry, rw, rh, fill="url(#hatch-roof-rib)", stroke="#0F172A", sw=0.4)
    # 8 x 1000mm modular panel joint lines
    for i in range(1, 8):
        sh.line(rt.x(i * 1000), rt.y(0), rt.x(i * 1000), rt.y(Y_ROOF_OVERHANG), stroke="#94A3B8", sw=0.16)
    # Rear gutter (110mm) & downpipe
    gx, gy, gw, gh = rt.rect_mm(0, EXT_D, EXT_W, Y_GUTTER_OUT)
    sh.rect(gx, gy, gw, gh, fill="#1E293B", stroke="#0F172A", sw=0.25)
    sh.circle(rt.x(154), rt.y(4054), 0.75, fill="#FFFFFF", stroke="#0F172A", sw=0.25)
    # Fall arrow
    sh.line(rt.x(4000), rt.y(650), rt.x(4000), rt.y(3350), stroke="#FFFFFF", sw=0.55, marker_end="arrow-end")
    sh.text(rt.x(4000), rt.y(2000), "FALL 4.0° (-280 mm)", size=2.0, weight="bold", fill="#0F172A", anchor="middle", halo=True)
    sh.text(rt.x(4000), rt.y(4600), "110 mm BLACK GUTTER (890 mm TO REAR BOUNDARY)", size=1.65, weight="bold", fill="#DC2626", anchor="middle", halo=True)
    sh.dim_h(rt.x(0), rt.x(EXT_W), rt.y(-650), rt.y(0), rt.y(0), "8000", text_dy=2.8, font_size=1.8)
    sh.dim_v(rt.y(Y_ROOF_OVERHANG), rt.y(0), rt.x(8600), rt.x(8000), rt.x(8000), "4045", text_dx=2.5, font_size=1.8)
    sh.text(292, 121, "Kingspan QuadCore KS1000RW (Anthracite Black, 8 × 1000 mm panels)", size=1.8, fill="#334155")
    sh.text(292, 124.2, "Drained Roof Plan Area: 32.36 m²  |  RWP Ø68 mm at Rear-Left Corner", size=1.8, weight="bold", fill="#0F172A")

    # Area Summary Table (Mid Right)
    sh.table(
        272,
        134,
        [56, 36, 40],
        ["Metric", "Value", "Regulatory Note"],
        [
            ["External Footprint (GEA)", "32.00 m²", "8000 × 4000 mm"],
            ["Gross Internal Area (GIA)", "25.93 m²", "< 30 m² (7462 × 3475)"],
            ["Main Workshop & Gym", "23.16 m²", "Open Unfurnished"],
            ["Washroom / WC", "2.52 m²", "2100 × 1200 mm"],
            ["Drained Roof Plan Area", "32.36 m²", "8000 × 4045 mm (H3)"],
            ["Max Roof Height (Front)", "3000 mm", "+3.000 m above GL"],
            ["Rear Eaves Height", "2720 mm", "4.0° Single Pitch"],
            ["Finished Floor Level", "+231 mm", "50 mm Air Gap Below"],
            ["Boundary Setbacks", "1000 / 890", "Walls / Rear Gutter"],
        ],
        row_h=5.0,
        header_h=5.4,
        font_size=1.78,
        title="Schedule of Areas & Key Heights",
        aligns=["start", "end", "start"],
    )

    # Bottom-left Scale Bars & North Arrow
    sh.scale_bar(20, 258, 50)
    sh.scale_bar(92, 258, 100)
    sh.north_arrow(172, 260, r=7.0, label="N (TBC)")

    sh.save(out_dir, "PL-02_Proposed_Floor_and_Roof_Plan")


def _draw_front_elevation_100(sh: A3Sheet, ox: float, oy: float, denom: int = 100, show_dims: bool = True) -> None:
    et = ElevTransform(ox, oy, denom, span_h=EXT_W)
    # Ground line & earth strip
    sh.rect(et.x(-1300), et.y(0), (EXT_W + 2600) * et.s, 4.0, fill="url(#hatch-earth)", stroke="none", sw=0)
    sh.line(et.x(-1300), et.y(0), et.x(9300), et.y(0), stroke="#0F172A", sw=0.45)

    # Site boundary lines
    for bx, lbl in [(BOUND_L, "LEFT BOUNDARY"), (BOUND_R, "RIGHT BOUNDARY")]:
        sh.line(et.x(bx), et.y(0), et.x(bx), et.y(3350), stroke="#DC2626", sw=0.3, dash="3.5,1.4,0.7,1.4")
        sh.text(et.x(bx) + (-1.5 if bx < 0 else 2.4), et.y(1250), lbl, size=1.55, weight="bold", fill="#DC2626", anchor="middle", rotate=-90)

    # Exposed ground screws (5 visible on front row)
    for sx in SCREW_XS:
        x, y, w, h = et.rect_mm(sx - 50, 0, sx + 50, Z_SCREW_T)
        sh.rect(x, y, w, h, fill="#64748B", stroke="#1E293B", sw=0.16)

    # Main Western Red Cedar facade (Z = 53 .. 2780 below 220mm fascia)
    x, y, w, h = et.rect_mm(0, Z_PEST_T, EXT_W, 2780.0)
    sh.rect(x, y, w, h, fill="url(#hatch-cedar)", stroke="#0F172A", sw=0.35)

    # 220mm Anthracite Black Front Fascia (Z = 2780 .. 3000)
    x, y, w, h = et.rect_mm(-12, 2780.0, EXT_W + 12, 3000.0)
    sh.rect(x, y, w, h, fill="#1F242B", stroke="#0F172A", sw=0.35)

    # Front Openings (Anthracite frames + glazing)
    for oid, _, ox0, ox1, oz0, oz1 in FRONT_OPENINGS:
        fx, fy, fw, fh = et.rect_mm(ox0, oz0, ox1, oz1)
        sh.rect(fx, fy, fw, fh, fill="#2B2E33", stroke="#0F172A", sw=0.28)
        m = 55.0 if oid in ("D1", "W1", "W2") else 45.0
        if oid == "D1":
            # Twin French leaves
            mid = (ox0 + ox1) / 2.0
            for lx0, lx1 in [(ox0 + m, mid - 30), (mid + 30, ox1 - m)]:
                gx, gy, gw, gh = et.rect_mm(lx0 + 40, oz0 + 110, lx1 - 40, oz1 - 95)
                sh.rect(gx, gy, gw, gh, fill="#CFE4F2", stroke="#1E293B", sw=0.18)
            sh.line(et.x(mid), et.y(oz0), et.x(mid), et.y(oz1), stroke="#0F172A", sw=0.25)
        else:
            gx, gy, gw, gh = et.rect_mm(ox0 + m, oz0 + m, ox1 - m, oz1 - m)
            sh.rect(gx, gy, gw, gh, fill="#CFE4F2", stroke="#1E293B", sw=0.18)
            if oid in ("W1", "W2"):
                # Side-hung casement egress indicator (dashed triangle)
                sh.poly(
                    [(gx, gy), (gx + gw, gy + gh / 2.0), (gx, gy + gh)],
                    fill="none",
                    stroke="#334155",
                    sw=0.14,
                    dash="1.0,0.8",
                    close=False,
                )

    if show_dims:
        sh.level_marker(et.x(EXT_W) + 1.5, et.y(3000), "+3.000 MAX", side="right")
        sh.level_marker(et.x(EXT_W) + 1.5, et.y(2331), "+2.331 HEAD", side="right")
        sh.level_marker(et.x(EXT_W) + 1.5, et.y(231), "+0.231 FFL", side="right")
        sh.level_marker(et.x(EXT_W) + 1.5, et.y(0), "±0.000 GL", side="right")
        sh.dim_h(et.x(BOUND_L), et.x(0), et.y(-650), et.y(0), et.y(0), "1000", text_dy=2.8, color="#DC2626", font_size=1.7)
        sh.dim_h(et.x(0), et.x(EXT_W), et.y(-650), et.y(0), et.y(0), "8000", text_dy=2.8, font_size=1.8)
        sh.dim_h(et.x(EXT_W), et.x(BOUND_R), et.y(-650), et.y(0), et.y(0), "1000", text_dy=2.8, color="#DC2626", font_size=1.7)


def _draw_rear_elevation_100(sh: A3Sheet, ox: float, oy: float, denom: int = 100) -> None:
    et = ElevTransform(ox, oy, denom, flip_h=True, span_h=EXT_W)
    sh.rect(et.x(9300), et.y(0), (EXT_W + 2600) * et.s, 4.0, fill="url(#hatch-earth)", stroke="none", sw=0)
    sh.line(et.x(9300), et.y(0), et.x(-1300), et.y(0), stroke="#0F172A", sw=0.45)

    for bx, lbl in [(BOUND_R, "RIGHT BOUNDARY"), (BOUND_L, "LEFT BOUNDARY")]:
        sh.line(et.x(bx), et.y(0), et.x(bx), et.y(3250), stroke="#DC2626", sw=0.3, dash="3.5,1.4,0.7,1.4")
        sh.text(et.x(bx) + (-1.6 if bx == BOUND_R else 2.5), et.y(1600), lbl, size=1.55, weight="bold", fill="#DC2626", anchor="middle", rotate=-90)

    for sx in SCREW_XS:
        x, y, w, h = et.rect_mm(sx - 50, 0, sx + 50, Z_SCREW_T)
        sh.rect(x, y, w, h, fill="#64748B", stroke="#1E293B", sw=0.16)

    # Rear Anthracite Steel Trapezoidal Cladding (Z = 53 .. 2565)
    x, y, w, h = et.rect_mm(0, Z_PEST_T, EXT_W, 2565.0)
    sh.rect(x, y, w, h, fill="url(#hatch-anth-rib)", stroke="#0F172A", sw=0.35)

    # Kingspan rear eaves & 110mm box gutter
    x, y, w, h = et.rect_mm(0, 2565.0, EXT_W, 2720.0)
    sh.rect(x, y, w, h, fill="#1F242B", stroke="#0F172A", sw=0.35)
    # Gutter face
    x, y, w, h = et.rect_mm(0, 2480.0, EXT_W, 2555.0)
    sh.rect(x, y, w, h, fill="#111827", stroke="#0F172A", sw=0.3)
    # Rear-left downpipe (X=120..188, appears on RIGHT in rear elevation)
    x, y, w, h = et.rect_mm(120, 50, 188, 2480)
    sh.rect(x, y, w, h, fill="#111827", stroke="#0F172A", sw=0.22)
    # Washroom extract cowl (X=1700, Z=2331)
    x, y, w, h = et.rect_mm(1625, 2256, 1775, 2406)
    sh.rect(x, y, w, h, fill="#64748B", stroke="#0F172A", sw=0.2)

    sh.level_marker(et.x(0) + 1.5, et.y(2720), "+2.720 EAVES", side="right")
    sh.level_marker(et.x(0) + 1.5, et.y(0), "±0.000 GL", side="right")
    sh.dim_h(et.x(BOUND_R), et.x(EXT_W), et.y(-650), et.y(0), et.y(0), "1000", text_dy=2.8, color="#DC2626", font_size=1.7)
    sh.dim_h(et.x(EXT_W), et.x(0), et.y(-650), et.y(0), et.y(0), "8000", text_dy=2.8, font_size=1.8)
    sh.dim_h(et.x(0), et.x(BOUND_L), et.y(-650), et.y(0), et.y(0), "1000", text_dy=2.8, color="#DC2626", font_size=1.7)


def _draw_side_elevation_100(sh: A3Sheet, ox: float, oy: float, side: str = "left", denom: int = 100) -> None:
    # Left elevation: Rear (Y=4000) on LEFT, Front (Y=0) on RIGHT -> flip_h=True
    # Right elevation: Front (Y=0) on LEFT, Rear (Y=4000) on RIGHT -> flip_h=False
    flip = side == "left"
    et = ElevTransform(ox, oy, denom, flip_h=flip, span_h=EXT_D)
    y_min_view, y_max_view = -600.0, 5300.0
    xa, xb = min(et.x(y_min_view), et.x(y_max_view)), max(et.x(y_min_view), et.x(y_max_view))
    sh.rect(xa, et.y(0), xb - xa, 4.0, fill="url(#hatch-earth)", stroke="none", sw=0)
    sh.line(xa, et.y(0), xb, et.y(0), stroke="#0F172A", sw=0.45)

    # Rear boundary (Y=5000)
    sh.line(et.x(BOUND_REAR), et.y(0), et.x(BOUND_REAR), et.y(3250), stroke="#DC2626", sw=0.3, dash="3.5,1.4,0.7,1.4")
    dx_lbl = -1.6 if flip else 2.5
    sh.text(et.x(BOUND_REAR) + dx_lbl, et.y(1650), "REAR BOUNDARY", size=1.55, weight="bold", fill="#DC2626", anchor="middle", rotate=-90)

    # Ground screws (3 visible)
    for sy in SCREW_YS:
        x, y, w, h = et.rect_mm(sy - 50, 0, sy + 50, Z_SCREW_T)
        sh.rect(x, y, w, h, fill="#64748B", stroke="#1E293B", sw=0.16)

    # Raked Anthracite Steel Wall
    wall_pts = [
        (et.x(0), et.y(Z_PEST_T)),
        (et.x(EXT_D), et.y(Z_PEST_T)),
        (et.x(EXT_D), et.y(z_roof_top(EXT_D) - 220)),
        (et.x(0), et.y(z_roof_top(0) - 220)),
    ]
    sh.poly(wall_pts, fill="url(#hatch-anth-rib)", stroke="#0F172A", sw=0.35)

    # 220mm Deep Raked Verge Trim (Y = 0 .. 4045)
    verge_pts = [
        (et.x(0), et.y(z_roof_top(0) - 220)),
        (et.x(Y_ROOF_OVERHANG), et.y(z_roof_top(Y_ROOF_OVERHANG) - 220)),
        (et.x(Y_ROOF_OVERHANG), et.y(z_roof_top(Y_ROOF_OVERHANG))),
        (et.x(0), et.y(z_roof_top(0))),
    ]
    sh.poly(verge_pts, fill="#1F242B", stroke="#0F172A", sw=0.35)

    # 110mm Rear Box Gutter (Y = 4000..4110)
    gx, gy, gw, gh = et.rect_mm(EXT_D, 2480, Y_GUTTER_OUT, 2555)
    sh.rect(gx, gy, gw, gh, fill="#111827", stroke="#0F172A", sw=0.25)

    # Slope callout
    sh.text(et.x(2000), et.y(3130), "4.0° PITCH (-280 mm)", size=1.7, weight="bold", fill="#1E293B", anchor="middle")

    # Dimensions
    if flip:
        sh.dim_h(et.x(BOUND_REAR), et.x(Y_GUTTER_OUT), et.y(-650), et.y(0), et.y(0), "890", text_dy=2.8, color="#DC2626", font_size=1.7)
        sh.dim_h(et.x(EXT_D), et.x(0), et.y(-650), et.y(0), et.y(0), "4000", text_dy=2.8, font_size=1.8)
        sh.level_marker(et.x(0) + 1.5, et.y(3000), "+3.000", side="right")
        sh.level_marker(et.x(BOUND_REAR) - 1.5, et.y(2720), "+2.720", side="left")
    else:
        sh.dim_h(et.x(0), et.x(EXT_D), et.y(-650), et.y(0), et.y(0), "4000", text_dy=2.8, font_size=1.8)
        sh.dim_h(et.x(Y_GUTTER_OUT), et.x(BOUND_REAR), et.y(-650), et.y(0), et.y(0), "890", text_dy=2.8, color="#DC2626", font_size=1.7)
        sh.level_marker(et.x(0) - 1.5, et.y(3000), "+3.000", side="left")
        sh.level_marker(et.x(BOUND_REAR) + 1.5, et.y(2720), "+2.720", side="right")


def build_pl_03(out_dir: Path) -> None:
    sh = A3Sheet(
        dwg_no="PL-03",
        title="PROPOSED ELEVATIONS (FRONT, REAR, LEFT & RIGHT)",
        pack_label="Pack 01 — Local Council: Planning Permission",
        scale_text="1:100",
        status="FOR PLANNING",
    )

    sh.view_title(20, 22, "Front Elevation (Garden Facing — Western Red Cedar)", "1:100")
    _draw_front_elevation_100(sh, ox=38.0, oy=92.0, denom=100)

    sh.view_title(156, 22, "Rear Elevation (Boundary Facing — Anthracite Steel)", "1:100")
    _draw_rear_elevation_100(sh, ox=174.0, oy=92.0, denom=100)

    sh.view_title(20, 128, "Left Side Elevation (Raked 4.0° — Anthracite Steel)", "1:100")
    _draw_side_elevation_100(sh, ox=46.0, oy=198.0, side="left", denom=100)

    sh.view_title(156, 128, "Right Side Elevation (Raked 4.0° — Anthracite Steel)", "1:100")
    _draw_side_elevation_100(sh, ox=178.0, oy=198.0, side="right", denom=100)

    # Right Material Key & Swatches
    kx, ky, kw = 286.0, 20.0, 118.0
    sh.rect(kx, ky, kw, 96, fill="#F8FAFC", stroke="#CBD5E1", sw=0.25)
    sh.rect(kx, ky, kw, 5.5, fill="#0F172A", stroke="none", sw=0)
    sh.text(kx + 2.5, ky + 3.8, "EXTERNAL MATERIALS & FINISHES KEY", size=2.1, weight="bold", fill="#FFFFFF")

    swatches = [
        ("url(#hatch-cedar)", "Front Elevation Cladding", "20 mm Vertical Western Red Cedar (#A66E38)", "Single continuous flat facade facing garden"),
        ("url(#hatch-anth-rib)", "Left, Right & Rear Walls", "33 mm Trapezoidal Steel (Anthracite RAL 7016)", "Euroclass A1 Non-Combustible (boundary walls)"),
        ("#1F242B", "Roof Panels & 220 mm Trims", "Kingspan KS1000RW + Folded Metal Fascia/Verge", "Anthracite Black, 4.0° monopitch (+3.00m → +2.72m)"),
        ("#CFE4F2", "Doors & Windows (Front Only)", "Anthracite Black Aluminium, PAS 24, U=1.2 W/m²K", "Safety glass (Part K), trickle vents, egress casements"),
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
        286,
        124,
        118,
        "Planning Elevation Notes",
        [
            "• Zero side or rear windows (protects neighbour privacy).",
            "• Maximum height +3.000 m at front garden elevation,",
            "  tapering down to +2.720 m at rear boundary.",
            "• All 3 boundary walls set 1000 mm off boundaries;",
            "  rear gutter maintains 890 mm clear setback.",
            "• 50 mm under-chassis air gap over ground screws",
            "  avoids concrete slab excavation near tree roots.",
            "• Datum ±0.000 = Existing Ground Level (TBC).",
            "• Strictly incidental Workshop & Home Gym use.",
        ],
        size=1.8,
        leading=2.9,
    )

    sh.scale_bar(20, 258, 100)
    sh.save(out_dir, "PL-03_Proposed_Elevations")


def build_pl_04(out_dir: Path) -> None:
    sh = A3Sheet(
        dwg_no="PL-04",
        title="PLANNING DESIGN, INCIDENTAL USE & MATERIAL SCHEDULE",
        pack_label="Pack 01 — Local Council: Planning Permission",
        scale_text="NTS",
        status="FOR PLANNING",
    )

    sh.view_title(18, 22, "Planning Design & Incidental Use Statement", "NTS")

    sh.table(
        18,
        32,
        [52, 34, 40, 128],
        ["Parameter", "Proposed", "Benchmark / Limit", "Planning Assessment Note"],
        [
            ["External Footprint (GEA)", "32.00 m²", "8000 × 4000 mm", "Modest single-storey footprint proportioned to rear garden"],
            ["Gross Internal Area (GIA)", "25.93 m²", "< 30.0 m²", "7462 × 3475 mm clear internal; Workshop/Gym (23.16 m²) + WC (2.52 m²)"],
            ["Drained Roof Plan Area", "32.36 m²", "8000 × 4045 mm", "Includes 45 mm rear drip overhang; drains to BRE 365 soakaway"],
            ["Maximum Height (Front)", "3000 mm", "+3.000 m above GL", "Highest point faces applicant's own garden; monopitch falls away to rear"],
            ["Rear Eaves Height", "2720 mm", "+2.720 m above GL", "Low-profile eaves facing rear boundary; 4.0° fall (-280 mm)"],
            ["Boundary Setbacks", "1000 mm", "890 mm at gutter", "Clear 1000 mm on Left, Right & Rear walls; zero overhang over boundaries"],
            ["Glazing Orientation", "Front Only", "Zero rear/side", "All 6 glazed units face applicant's house/garden; zero neighbour overlooking"],
            ["Foundation System", "15 Ground Screws", "50 mm air gap", "Zero deep concrete trenching; low carbon & root-friendly installation"],
        ],
        row_h=6.2,
        header_h=6.2,
        font_size=1.85,
        title="1. Dimensional, Height & Setback Summary",
        aligns=["start", "end", "start", "start"],
    )

    sh.table(
        18,
        96,
        [44, 62, 52, 96],
        ["Building Element", "Proposed Material", "Colour / Finish", "Visual & Environmental Justification"],
        [
            ["Front Elevation", "20 mm Vertical Western Red Cedar", "Natural Cedar (#A66E38)", "Warm, sustainable timber softening garden aspect; weathers naturally"],
            ["Left, Right & Rear", "33 mm Trapezoidal Steel Cladding", "Anthracite Grey (RAL 7016)", "Recessive dark tone blends with boundary planting; Euroclass A1 fire rating"],
            ["Roof Panels", "120 mm Kingspan QuadCore KS1000RW", "Anthracite Black", "Low-glare insulated composite roof (U = 0.15 W/m²K); quiet rain attenuation"],
            ["Fascia & Verges", "220 mm Folded Metal Perimeter Trims", "Anthracite Black", "Crisp contemporary architectural edge capping roof profile"],
            ["Doors & Windows", "Thermally Broken Aluminium Frames", "Anthracite Black (RAL 7016)", "PAS 24 security, U = 1.2 W/m²K, Part K safety glass, integrated trickle vents"],
            ["Rainwater Goods", "110 mm Box Gutter + Ø68 mm RWP", "Matt Black", "Concealed on rear elevation, discharging to on-site BRE 365 soakaway"],
        ],
        row_h=6.2,
        header_h=6.2,
        font_size=1.85,
        title="2. External Materials & Finishes Schedule",
    )

    sh.note_box(
        18,
        150,
        254,
        "3. Statement of Proposed Incidental Use (Non-Residential)",
        [
            "• Proposed Use: Detached Hobby Workshop & Home Gym with an ancillary Washroom/WC & Gym Shower, used solely by occupants of the main dwelling.",
            "• Strict Incidental Status: The building contains NO sleeping accommodation, NO bedroom partition, NO kitchen or cooking facilities, and NO separate postal",
            "  address, utility meter, or private vehicular access. It is not a self-contained dwelling and remains functionally ancillary to the main residence.",
            "• High-Standard Construction: The owner is voluntarily specifying a high-performance insulated Light Gauge Steel Frame (LGSF) shell and non-combustible",
            "  boundary cladding for longevity, acoustic comfort, year-round workshop usability, and low operational energy consumption.",
            "• Future Change of Use: Should the property ever be considered for habitable annex use in the future, separate Planning Permission and Building Control",
            "  Change of Use approval will be sought at that time.",
        ],
        size=1.9,
        leading=3.15,
    )

    sh.note_box(
        18,
        186,
        254,
        "4. Surface Water Drainage, Ecology & Neighbour Amenity",
        [
            "• Surface Water (Part H3 / SuDS): Roof area (32.36 m²) drains via the rear box gutter and Ø68 mm rear-left downpipe to a new on-site BRE Digest 365",
            "  infiltration soakaway located ≥ 5.0 m from the outbuilding, main house, and site boundaries (percolation test TBC on site). Zero run-off onto neighbour land.",
            "• Foul Drainage: Washroom/WC connects to the existing domestic foul sewer serving the main dwelling (route TBC on site drainage survey).",
            "• Neighbour Privacy & Daylight: No windows face Left, Right, or Rear boundaries; roof slopes away from the garden to a modest 2.72 m rear eaves.",
            "• Low-Impact Foundations: 15 galvanised ground screws eliminate concrete strip foundations, minimising spoil removal and protecting adjacent tree root zones.",
        ],
        size=1.9,
        leading=3.15,
        accent="#334155",
    )

    # Right sidebar validation checklist
    sh.note_box(
        284,
        22,
        120,
        "Planning Portal Submission Checklist",
        [
            "[  ] Application Form (Householder)",
            "[  ] Ownership Certificate A / B",
            "[  ] OS 1:1250 Location Plan (insert",
            "     into PL-01 placeholder)",
            "[X] PL-01 Site / Block Plan (1:200)",
            "[X] PL-02 Floor & Roof Plan",
            "[X] PL-03 Proposed Elevations",
            "[X] PL-04 Design & Materials Sheet",
            "[  ] Confirm Site Address & Postcode",
            "[  ] Confirm True North Orientation",
            "[  ] Confirm Distance to Main House",
            "[  ] Planning Fee Payment",
        ],
        size=1.95,
        leading=3.4,
        accent="#0F172A",
    )

    sh.note_box(
        284,
        78,
        120,
        "Why Planning Permission (Not PD)?",
        [
            "Under GPDO Schedule 2 Part 1 Class E,",
            "outbuildings within 2.0 m of a site",
            "boundary are limited to 2.5 m height",
            "under Permitted Development.",
            "",
            "At 3.0 m front height (2.72 m rear)",
            "with 1.0 m boundary setbacks, this",
            "pack supports a clean Householder",
            "Planning Application.",
        ],
        size=1.9,
        leading=3.1,
        fill="#FFFBEB",
        accent="#B45309",
    )

    sh.save(out_dir, "PL-04_Planning_Design_and_Materials")


# ==============================================================================
# PACK 2: LOCAL COUNCIL — BUILDING CONTROL
# ==============================================================================
def build_bc_01(out_dir: Path) -> None:
    sh = A3Sheet(
        dwg_no="BC-01",
        title="DETAILED GENERAL ARRANGEMENT FLOOR PLAN (BUILDING REGS)",
        pack_label="Pack 02 — Local Council: Building Control",
        scale_text="1:50",
        status="FOR BUILDING CONTROL",
    )

    sh.view_title(18, 22, "Detailed GA Floor Plan (Unfurnished — Habitable-Grade Fabric)", "1:50")
    tf = PlanTransform(ox=52.0, oy=194.0, denom=50)
    draw_unfurnished_shell_plan(sh, tf, show_boundaries=True, show_openings=True, show_wall_layers=True, show_pocket_door=True)

    # Section cut lines A-A (vertical at X=4300) and B-B (horizontal at Y=2000)
    sx = tf.x(4300)
    sh.line(sx, tf.y(-850), sx, tf.y(4650), stroke="#0284C7", sw=0.32, dash="4.0,1.2,0.8,1.2")
    sh.circle(sx, tf.y(-850), 2.4, fill="#0284C7", stroke="#0F172A", sw=0.2)
    sh.text(sx, tf.y(-850) + 0.8, "A", size=2.1, weight="bold", fill="#FFFFFF", anchor="middle")
    sh.circle(sx, tf.y(4650), 2.4, fill="#0284C7", stroke="#0F172A", sw=0.2)
    sh.text(sx, tf.y(4650) + 0.8, "A", size=2.1, weight="bold", fill="#FFFFFF", anchor="middle")

    sy = tf.y(1900)
    sh.line(tf.x(-750), sy, tf.x(8750), sy, stroke="#0284C7", sw=0.32, dash="4.0,1.2,0.8,1.2")
    sh.circle(tf.x(-750), sy, 2.4, fill="#0284C7", stroke="#0F172A", sw=0.2)
    sh.text(tf.x(-750), sy + 0.8, "B", size=2.1, weight="bold", fill="#FFFFFF", anchor="middle")
    sh.circle(tf.x(8750), sy, 2.4, fill="#0284C7", stroke="#0F172A", sw=0.2)
    sh.text(tf.x(8750), sy + 0.8, "B", size=2.1, weight="bold", fill="#FFFFFF", anchor="middle")

    # Part M4(1) Washroom Compliance Envelope (dashed inside 2100 x 1200)
    mx, my, mw, mh = tf.rect_mm(BATH_X0 + 40, BATH_Y0 + 40, BATH_X1 - 40, BATH_Y1 - 40)
    sh.rect(mx, my, mw, mh, fill="#EFF6FF", stroke="#2563EB", sw=0.22, dash="1.5,0.9", opacity=0.65)
    sh.text(tf.x(1320), tf.y(3320), "WASHROOM / WC (2.52 m²)", size=2.0, weight="bold", fill="#0F172A", anchor="middle")
    sh.text(tf.x(1320), tf.y(3040), "2100 × 1200 mm CLEAR", size=1.75, fill="#1E40AF", anchor="middle")
    sh.text(tf.x(1320), tf.y(2780), "M4(1) Activity Zone Verified", size=1.65, fill="#1E40AF", anchor="middle")

    # BS 5839-6 LD2 Interlinked Fire Alarm points (pre-wired)
    for ax, ay, lbl in [(2800, 1450, "LD2-S1"), (3400, 3050, "LD2-H1"), (6400, 1450, "LD2-S2")]:
        sh.circle(tf.x(ax), tf.y(ay), 1.8, fill="#FEE2E2", stroke="#DC2626", sw=0.28)
        sh.text(tf.x(ax), tf.y(ay) + 0.65, "F", size=1.8, weight="bold", fill="#DC2626", anchor="middle")
        sh.text(tf.x(ax), tf.y(ay) + 3.5, lbl, size=1.55, weight="bold", fill="#DC2626", anchor="middle", halo=True)

    # Part F Extract Fan (X=1700, Y=3731) & Spare 125mm Extract Sleeve (X=3900, Y=3731)
    sh.rect(tf.x(1625), tf.y(3960), 150 * tf.s, 230 * tf.s, fill="#DBEAFE", stroke="#1D4ED8", sw=0.24)
    sh.callout(tf.x(1700), tf.y(3850), tf.x(1850), tf.y(4550), ["Part F 15 L/s Extract Fan", "X=1700, Z=2331 (BS 7671 Outside Zone)"], anchor="start", color="#1D4ED8", size=1.7)

    sh.rect(tf.x(3837), tf.y(3960), 126 * tf.s, 230 * tf.s, fill="#E0F2FE", stroke="#0284C7", sw=0.24, dash="0.8,0.6")
    sh.callout(tf.x(3900), tf.y(3850), tf.x(4950), tf.y(4550), ["Capped Ø125 mm Insulated Duct Sleeve", "(Workshop Extract / Future-Proofed)"], anchor="start", color="#0284C7", size=1.7)

    # Solid Front Pier (X=5000..5350) highlight
    px, py, pw, ph = tf.rect_mm(5000, 132, 5350, 256)
    sh.rect(px, py, pw, ph, fill="#FEF3C7", stroke="#B45309", sw=0.26)
    sh.callout(tf.x(5175), tf.y(245), tf.x(5450), tf.y(950), ["Solid Front Stud Pier (X=5000..5350)", "Zero-Rework Partition Landing Zone"], anchor="start", color="#92400E", size=1.7)

    # Wall Type Tags (hex/pill badges)
    for wx, wy, tag in [(2600, 130, "W1"), (6200, 3860, "W2"), (135, 1350, "W2"), (7865, 2800, "W2"), (2440, 3100, "P1")]:
        sh.circle(tf.x(wx), tf.y(wy), 2.3, fill="#0F172A", stroke="#FFFFFF", sw=0.2)
        sh.text(tf.x(wx), tf.y(wy) + 0.75, tag, size=1.75, weight="bold", fill="#FFFFFF", anchor="middle")

    # Part B Egress & Part K glazing tags
    for wx, lbl in [(1500, "W1: Egress + Part K + Trickle"), (6500, "W2: Egress + Part K + Trickle"), (4000, "D1: PAS 24 + Part K + 2× Trickle")]:
        sh.text(tf.x(wx), tf.y(-340), lbl, size=1.55, weight="bold", fill="#1E40AF", anchor="middle", halo=True)

    # Pocket door note
    sh.callout(
        tf.x(1950),
        tf.y(2460),
        tf.x(2580),
        tf.y(2260),
        ["838 × 1981 mm Pocket Door (Part M4(1))", "10 mm Part F Undercut (8380 mm² ≥ 7600 mm²)"],
        anchor="start",
        size=1.65,
    )

    # Main Room Label
    sh.text(tf.x(5750), tf.y(2400), "HOBBY WORKSHOP & HOME GYM", size=2.7, weight="bold", fill="#0F172A", anchor="middle", halo=True)
    sh.text(tf.x(5750), tf.y(2080), "GIA = 25.93 m² (< 30 m²)  |  FFL +0.231 m", size=1.9, weight="bold", fill="#334155", anchor="middle", halo=True)

    # Dimension chains
    sh.dim_h(tf.x(0), tf.x(EXT_W), tf.y(-1300), tf.y(0), tf.y(0), "8000 EXTERNAL FOOTPRINT", text_dy=3.0)
    sh.dim_h(tf.x(INT_X0), tf.x(INT_X1), tf.y(520), tf.y(INT_Y0), tf.y(INT_Y0), "7462 CLEAR INTERNAL", text_dy=-1.1, font_size=1.8)
    sh.dim_h(tf.x(BATH_X0), tf.x(BATH_X1), tf.y(3520), tf.y(BATH_Y1), tf.y(BATH_Y1), "2100", text_dy=2.4, font_size=1.7)
    sh.dim_h(tf.x(BATH_PART_RIGHT_X1), tf.x(INT_X1), tf.y(3520), tf.y(BATH_Y1), tf.y(BATH_Y1), "5220", text_dy=2.4, font_size=1.7)
    sh.dim_v(tf.y(EXT_D), tf.y(0), tf.x(-450), tf.x(0), tf.x(0), "4000", text_dx=-1.3)
    sh.dim_v(tf.y(BOUND_REAR), tf.y(Y_GUTTER_OUT), tf.x(-450), tf.x(0), tf.x(0), "890 GUTTER", text_dx=-1.3, color="#DC2626", font_size=1.65)
    sh.dim_v(tf.y(INT_Y1), tf.y(INT_Y0), tf.x(7420), tf.x(INT_X1), tf.x(INT_X1), "3475 CLEAR", text_dx=-1.3, font_size=1.75)

    # Right sidebar: Wall / Partition Build-ups & Key Reg Notes
    sh.note_box(
        276,
        20,
        128,
        "Wall & Partition Type Schedule",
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
            "P1 — Washroom Partitions (142 mm overall):",
            "  18 mm OSB3 + 106 mm LGSF @ 400 c/c (acoustic",
            "  infill / 80 mm cistern bay) + 18 mm OSB3.",
        ],
        size=1.8,
        leading=2.85,
    )

    sh.note_box(
        276,
        122,
        128,
        "Building Control Key Provisions (Unfurnished)",
        [
            "• Part A: 15 Ground Screws + 106 mm LGSF engineered",
            "  for domestic habitable floor & roof loads (SE Calcs).",
            "• Part B: Euroclass A1 steel on all 3 walls @ 1.0 m",
            "  from boundaries; W1/W2 egress hinges; LD2 alarms.",
            "• Part F: 7× trickle vents; 15 L/s washroom fan;",
            "  10 mm pocket door undercut; Ø125 mm spare duct.",
            "• Part K & Q: Toughened/laminated safety glass on",
            "  all low glazing (< 800 mm); PAS 24 ironmongery.",
            "• Part L: Continuous 50 mm PIR wrap eliminates steel",
            "  cold-bridging; Kingspan roof U = 0.15 (0.11 total).",
            "• Part M: 838 mm pocket door; 2100×1200 washroom.",
            "• Ceiling: Completely unlined (exposed roof joists).",
        ],
        size=1.8,
        leading=2.85,
        accent="#334155",
    )

    sh.scale_bar(20, 258, 50)
    sh.north_arrow(102, 260, r=7.0, label="N (TBC)")
    sh.save(out_dir, "BC-01_Detailed_GA_Floor_Plan")


def build_bc_02(out_dir: Path) -> None:
    sh = A3Sheet(
        dwg_no="BC-02",
        title="CROSS SECTION A-A & LONGITUDINAL SECTION B-B",
        pack_label="Pack 02 — Local Council: Building Control",
        scale_text="1:50",
        status="FOR BUILDING CONTROL",
    )

    # Top: Cross Section A-A (Front Y=0 on LEFT -> Rear Y=4000 on RIGHT) at 1:50
    sh.view_title(18, 20, "Cross Section A-A (Front-to-Rear @ X = 4300 mm)", "1:50")
    ea = ElevTransform(ox=48.0, oy=106.0, denom=50, span_h=EXT_D)

    # Earth & Ground line
    sh.rect(ea.x(-600), ea.y(0), 6000 * ea.s, 4.5, fill="url(#hatch-earth)", stroke="none", sw=0)
    sh.line(ea.x(-600), ea.y(0), ea.x(5400), ea.y(0), stroke="#0F172A", sw=0.45)

    # Rear boundary (Y=5000)
    sh.line(ea.x(BOUND_REAR), ea.y(0), ea.x(BOUND_REAR), ea.y(3250), stroke="#DC2626", sw=0.35, dash="3.5,1.4,0.7,1.4")
    sh.text(ea.x(BOUND_REAR) + 2.5, ea.y(1550), "REAR BOUNDARY (Y=5000)", size=1.7, weight="bold", fill="#DC2626", anchor="middle", rotate=-90)

    # 3 Ground Screws (Y=150, 2000, 3850)
    for sy in SCREW_YS:
        x, y, w, h = ea.rect_mm(sy - 70, 0, sy + 70, Z_SCREW_T)
        sh.rect(x, y, w, h, fill="#64748B", stroke="#0F172A", sw=0.2)
        # Underground helical shaft indicator
        sh.line(ea.x(sy), ea.y(0), ea.x(sy), ea.y(-220), stroke="#64748B", sw=0.35, dash="1.0,0.6")

    # Floor assembly stack
    for z0, z1, x0, x1, fl in [
        (Z_SCREW_T, Z_PEST_T, 0, EXT_D, "#111827"),
        (Z_PEST_T, Z_JOIST_T, STR_Y0, STR_Y1, "url(#hatch-rockwool)"),
        (Z_JOIST_T, Z_PIR_T, STR_Y0, STR_Y1, "url(#hatch-pir)"),
        (Z_PIR_T, Z_FFL, STR_Y0, STR_Y1, "url(#hatch-osb)"),
    ]:
        x, y, w, h = ea.rect_mm(x0, z0, x1, z1)
        sh.rect(x, y, w, h, fill=fl, stroke="#0F172A", sw=0.22)
    # Rim beams & mid bridging
    for ry0, ry1 in [(STR_Y0, STR_Y0 + 50), (1975, 2025), (STR_Y1 - 50, STR_Y1)]:
        x, y, w, h = ea.rect_mm(ry0, Z_PEST_T, ry1, Z_JOIST_T)
        sh.rect(x, y, w, h, fill="url(#hatch-steel)", stroke="#0F172A", sw=0.24)

    # Front Wall (cut through French Door D1 & Clerestory C2)
    # Transom header Z=2331..2437, Fascia Z=2780..3000
    x, y, w, h = ea.rect_mm(70, Z_FFL, 140, Z_LHEAD)
    sh.rect(x, y, w, h, fill="#CFE4F2", stroke="#1E40AF", sw=0.26)
    x, y, w, h = ea.rect_mm(FW_Y0, Z_LHEAD, FW_Y1, 2437)
    sh.rect(x, y, w, h, fill="url(#hatch-steel)", stroke="#0F172A", sw=0.28)
    x, y, w, h = ea.rect_mm(70, Z_CLER_B, 132, Z_CLER_T)
    sh.rect(x, y, w, h, fill="#CFE4F2", stroke="#1E40AF", sw=0.24)
    # Front 220mm fascia
    x, y, w, h = ea.rect_mm(-12, 2780, 0, 3000)
    sh.rect(x, y, w, h, fill="#1F242B", stroke="#0F172A", sw=0.24)

    # Rear Wall (full 269 mm solid stack: int OSB, 106 LGSF+Rockwool, ext OSB, 50 PIR, 50 cavity, 33 steel)
    z_rw_top = z_joist_bot(RW_Y0)
    for y0, y1, fl in [
        (INT_Y1, RW_Y0, "url(#hatch-osb)"),
        (RW_Y0, RW_Y1, "url(#hatch-rockwool)"),
        (RW_Y1, 3867, "url(#hatch-osb)"),
        (3867, 3917, "url(#hatch-pir)"),
        (3917, 3967, "#FFFFFF"),
        (3967, EXT_D, "#3B4048"),
    ]:
        x, y, w, h = ea.rect_mm(y0, Z_PEST_T if y0 >= RW_Y1 else Z_FFL, y1, z_joist_top(y1) if y0 >= RW_Y1 else z_rw_top)
        sh.rect(x, y, w, h, fill=fl, stroke="#0F172A", sw=0.2)

    # Sloped Roof Joist (106 mm) + Kingspan KS1000RW (120 mm core + 35 mm crown)
    joist_pts = [
        (ea.x(STR_Y0), ea.y(z_joist_bot(STR_Y0))),
        (ea.x(STR_Y1), ea.y(z_joist_bot(STR_Y1))),
        (ea.x(STR_Y1), ea.y(z_joist_top(STR_Y1))),
        (ea.x(STR_Y0), ea.y(z_joist_top(STR_Y0))),
    ]
    sh.poly(joist_pts, fill="url(#hatch-steel)", stroke="#0F172A", sw=0.28)
    # Kingspan core (120 mm)
    ks_pts = [
        (ea.x(0), ea.y(z_joist_top(0))),
        (ea.x(Y_ROOF_OVERHANG), ea.y(z_joist_top(Y_ROOF_OVERHANG))),
        (ea.x(Y_ROOF_OVERHANG), ea.y(z_joist_top(Y_ROOF_OVERHANG) + 120)),
        (ea.x(0), ea.y(z_joist_top(0) + 120)),
    ]
    sh.poly(ks_pts, fill="url(#hatch-pir)", stroke="#0F172A", sw=0.26)
    # Kingspan 35mm crown profile line
    sh.line(ea.x(0), ea.y(z_roof_top(0)), ea.x(Y_ROOF_OVERHANG), ea.y(z_roof_top(Y_ROOF_OVERHANG)), stroke="#111827", sw=0.45)

    # Rear 110mm Box Gutter
    gx, gy, gw, gh = ea.rect_mm(EXT_D, 2480, Y_GUTTER_OUT, 2555)
    sh.rect(gx, gy, gw, gh, fill="#111827", stroke="#0F172A", sw=0.25)

    # Annotations & levels on Section A-A
    sh.level_marker(ea.x(-500), ea.y(3000), "+3.000 MAX", side="left")
    sh.level_marker(ea.x(-500), ea.y(2739), "+2.739 JOIST", side="left")
    sh.level_marker(ea.x(-500), ea.y(231), "+0.231 FFL", side="left")
    sh.level_marker(ea.x(-500), ea.y(0), "±0.000 GL", side="left")

    sh.dim_v(ea.y(2722), ea.y(Z_FFL), ea.x(950), ea.x(950), ea.x(950), "2491 CLEAR", text_dx=-1.4, font_size=1.75)
    sh.dim_v(ea.y(2477), ea.y(Z_FFL), ea.x(3150), ea.x(3150), ea.x(3150), "2246 CLEAR", text_dx=-1.4, font_size=1.75)
    sh.dim_h(ea.x(0), ea.x(EXT_D), ea.y(-420), ea.y(0), ea.y(0), "4000", text_dy=2.8)
    sh.dim_h(ea.x(Y_GUTTER_OUT), ea.x(BOUND_REAR), ea.y(-420), ea.y(0), ea.y(0), "890 GUTTER", text_dy=2.8, color="#DC2626", font_size=1.7)
    sh.text(ea.x(2000), ea.y(3060), "KINGSPAN KS1000RW (120+35 mm) — 4.0° PITCH (-280 mm)", size=1.85, weight="bold", fill="#0F172A", anchor="middle")
    sh.text(ea.x(2000), ea.y(2100), "UNLINED CEILING (EXPOSED 106 mm ROOF JOISTS + KINGSPAN LINER)", size=1.75, fill="#334155", anchor="middle")

    # Bottom: Longitudinal Section B-B (Left X=0 -> Right X=8000) at 1:50
    sh.view_title(18, 128, "Longitudinal Section B-B (Left-to-Right @ Y = 1900 mm, Looking Rear)", "1:50")
    eb = ElevTransform(ox=48.0, oy=222.0, denom=50, span_h=EXT_W)

    sh.rect(eb.x(-1100), eb.y(0), 10200 * eb.s, 4.5, fill="url(#hatch-earth)", stroke="none", sw=0)
    sh.line(eb.x(-1100), eb.y(0), eb.x(9100), eb.y(0), stroke="#0F172A", sw=0.45)

    for bx, lbl in [(BOUND_L, "LEFT BOUNDARY"), (BOUND_R, "RIGHT BOUNDARY")]:
        sh.line(eb.x(bx), eb.y(0), eb.x(bx), eb.y(3150), stroke="#DC2626", sw=0.32, dash="3.5,1.4,0.7,1.4")
        sh.text(eb.x(bx) + (-2.0 if bx < 0 else 2.6), eb.y(1550), lbl, size=1.65, weight="bold", fill="#DC2626", anchor="middle", rotate=-90)

    # 5 Ground Screws
    for sx in SCREW_XS:
        x, y, w, h = eb.rect_mm(sx - 70, 0, sx + 70, Z_SCREW_T)
        sh.rect(x, y, w, h, fill="#64748B", stroke="#0F172A", sw=0.2)

    # Floor stack + 19 joists @ 400 c/c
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

    # Left & Right 269 mm external walls cut @ Y=1900 (z_joist_bot(1900)=2606, z_roof_top(1900)=2867)
    z_jb_mid = z_joist_bot(1900.0)
    z_jt_mid = z_joist_top(1900.0)
    z_rt_mid = z_roof_top(1900.0)
    for x0, x1 in [(0, INT_X0), (INT_X1, EXT_W)]:
        x, y, w, h = eb.rect_mm(x0, Z_PEST_T, x1, z_jt_mid)
        sh.rect(x, y, w, h, fill="url(#hatch-rockwool)", stroke="#0F172A", sw=0.28)
    # 220mm left/right verge trims
    for vx0, vx1 in [(-12, 0), (EXT_W, EXT_W + 12)]:
        x, y, w, h = eb.rect_mm(vx0, z_rt_mid - 220, vx1, z_rt_mid)
        sh.rect(x, y, w, h, fill="#1F242B", stroke="#0F172A", sw=0.22)

    # Exposed Roof Joists @ 600 c/c + Kingspan KS1000RW above
    x, y, w, h = eb.rect_mm(STR_X0, z_jb_mid, STR_X1, z_jt_mid)
    sh.rect(x, y, w, h, fill="url(#hatch-rockwool)", stroke="#0F172A", sw=0.22)
    for rx in [STR_X0 + 25] + REAR_STUD_XS + [STR_X1 - 25]:
        x, y, w, h = eb.rect_mm(rx - 25, z_jb_mid, rx + 25, z_jt_mid)
        sh.rect(x, y, w, h, fill="url(#hatch-steel)", stroke="#0F172A", sw=0.18)
    x, y, w, h = eb.rect_mm(0, z_jt_mid, EXT_W, z_jt_mid + 120)
    sh.rect(x, y, w, h, fill="url(#hatch-pir)", stroke="#0F172A", sw=0.22)
    # Trapezoidal roof crowns (3 per 1000mm panel)
    for pi in range(8):
        for off in (167, 500, 833):
            cx = pi * 1000 + off
            sh.poly(
                [
                    (eb.x(cx - 36), eb.y(z_jt_mid + 120)),
                    (eb.x(cx + 36), eb.y(z_jt_mid + 120)),
                    (eb.x(cx + 18), eb.y(z_rt_mid)),
                    (eb.x(cx - 18), eb.y(z_rt_mid)),
                ],
                fill="#2B2E33",
                stroke="#0F172A",
                sw=0.16,
            )

    # Washroom Front Partition in Elevation (X=269..2511, seen beyond Y=1900 at Y=2389)
    z_bath_top = z_joist_bot(2389.0)
    x, y, w, h = eb.rect_mm(BATH_X0, Z_FFL, BATH_PART_RIGHT_X1, z_bath_top)
    sh.rect(x, y, w, h, fill="#F5EBDC", stroke="#0F172A", sw=0.28)
    # 838 x 1981 mm Pocket Door opening (X=1531..2369, Z=231..2212)
    dx, dy, dw, dh = eb.rect_mm(POCKET_DOOR_X0, Z_FFL, POCKET_DOOR_X1, Z_FFL + POCKET_DOOR_H)
    sh.rect(dx, dy, dw, dh, fill="#FFFFFF", stroke="#0F172A", sw=0.28)
    sh.text(eb.x(1950), eb.y(1250), "838 × 1981", size=1.7, weight="bold", fill="#0F172A", anchor="middle")
    sh.text(eb.x(1950), eb.y(1020), "POCKET DOOR", size=1.55, fill="#334155", anchor="middle")
    sh.text(eb.x(1950), eb.y(800), "(10 mm undercut)", size=1.45, fill="#1E40AF", anchor="middle")
    # 145mm skirting line across rear wall
    sh.line(eb.x(BATH_PART_RIGHT_X1), eb.y(Z_SKIRT_T), eb.x(INT_X1), eb.y(Z_SKIRT_T), stroke="#92400E", sw=0.2)

    sh.dim_h(eb.x(BOUND_L), eb.x(0), eb.y(-420), eb.y(0), eb.y(0), "1000", text_dy=2.8, color="#DC2626", font_size=1.75)
    sh.dim_h(eb.x(0), eb.x(EXT_W), eb.y(-420), eb.y(0), eb.y(0), "8000", text_dy=2.8)
    sh.dim_h(eb.x(EXT_W), eb.x(BOUND_R), eb.y(-420), eb.y(0), eb.y(0), "1000", text_dy=2.8, color="#DC2626", font_size=1.75)

    # Right Sidebar: Z-Datum Elevation Stack Table
    sh.table(
        262,
        20,
        [28, 30, 84],
        ["Z Datum (mm)", "Thickness", "Vertical Element / Build-up"],
        [
            ["0 → 50", "50 mm", "Exposed Ground Screws (ventilated air gap)"],
            ["50 → 53", "3 mm", "Solid black recycled-plastic pest barrier"],
            ["53 → 159", "106 mm", "LGSF Floor Joists @ 400 c/c + 100 Rockwool"],
            ["159 → 209", "50 mm", "Rigid PIR Insulation (R = 2.25 m²K/W)"],
            ["209 → 231", "22 mm", "Egger Protect Subfloor (FFL = +231 mm)"],
            ["231 → 376", "145 mm", "18 mm Plywood Skirting (50 mm < sill)"],
            ["426 → 2331", "1905 mm", "Front Windows W1/W2 (195 mm sill > FFL)"],
            ["231 → 2331", "2100 mm", "Central French Door D1 (head flush W1/W2)"],
            ["2331 → 2439", "108 mm", "Boxed 106 mm Transom Header + Lining"],
            ["2439 → 2739", "300 mm", "3× Clerestory Windows C1/C2/C3"],
            ["2739 → 2459", "4.0° slope", "Underside of 106 mm Roof Joists (unlined)"],
            ["2845 → 2565", "106 mm", "Top of Roof Joists / Kingspan Liner"],
            ["3000 → 2720", "155 mm", "Kingspan KS1000RW (120 core + 35 crowns)"],
        ],
        row_h=5.2,
        header_h=5.4,
        font_size=1.72,
        title="Master Vertical Elevation Stack (Z-Datums)",
    )

    sh.note_box(
        262,
        104,
        142,
        "Section Compliance Notes",
        [
            "• Floor Joists @ 400 mm c/c bear over 106 mm rim-beam",
            "  directly above the 5 × 3 ground screw grid.",
            "• Roof Joists @ 600 mm c/c align inline over rear wall",
            "  studs for direct Eurocode 3 vertical load transfer.",
            "• Ceiling remains completely unlined (exposed joists +",
            "  bright white Kingspan internal steel liner).",
            "• 41 mm cedar trim band sits cleanly between clerestory",
            "  heads (+2739) and underside of 220 mm front fascia (+2780).",
            "• Rear gutter (+2480..+2555) maintains 890 mm clearance.",
        ],
        size=1.8,
        leading=2.9,
    )

    sh.scale_bar(20, 260, 50)
    sh.save(out_dir, "BC-02_Sections_AA_and_BB")


def build_bc_03(out_dir: Path) -> None:
    sh = A3Sheet(
        dwg_no="BC-03",
        title="TYPICAL CONSTRUCTION DETAILS (SCALE 1:10)",
        pack_label="Pack 02 — Local Council: Building Control",
        scale_text="1:10",
        status="FOR BUILDING CONTROL",
    )

    # DETAIL 1 (Left): Ground Screw, Floor Chassis & Front Cedar Wall Base Junction (1:10 -> 100mm = 10mm)
    sh.view_title(18, 20, "Detail 01 — Ground Screw, Floor & Front Wall Base", "1:10")
    d1 = ElevTransform(ox=64.0, oy=124.0, denom=10, span_h=800.0)
    # Earth
    sh.rect(d1.x(-150), d1.y(0), 1150 * d1.s, 7.0, fill="url(#hatch-earth)", stroke="none", sw=0)
    sh.line(d1.x(-150), d1.y(0), d1.x(1000), d1.y(0), stroke="#0F172A", sw=0.45)

    # Ground screw at Y=150 (flange Ø140 -> 80..220, shaft Ø76 -> 112..188)
    x, y, w, h = d1.rect_mm(112, 0, 188, 40)
    sh.rect(x, y, w, h, fill="#94A3B8", stroke="#0F172A", sw=0.25)
    x, y, w, h = d1.rect_mm(80, 40, 220, 50)
    sh.rect(x, y, w, h, fill="#64748B", stroke="#0F172A", sw=0.28)
    sh.rect(d1.x(112), d1.y(0), 76 * d1.s, 6.5, fill="#CBD5E1", stroke="#475569", sw=0.2, dash="1.0,0.6")

    # 3mm Pest Barrier (Z=50..53)
    x, y, w, h = d1.rect_mm(0, 50, 900, 53)
    sh.rect(x, y, w, h, fill="#111827", stroke="#111827", sw=0.2)

    # Floor layers (Y=132..900)
    x, y, w, h = d1.rect_mm(132, 53, 182, 159)
    sh.rect(x, y, w, h, fill="url(#hatch-steel)", stroke="#0F172A", sw=0.35)  # Front Rim Beam
    x, y, w, h = d1.rect_mm(182, 53, 900, 159)
    sh.rect(x, y, w, h, fill="url(#hatch-rockwool)", stroke="#0F172A", sw=0.22)  # 100mm Rockwool
    x, y, w, h = d1.rect_mm(132, 159, 900, 209)
    sh.rect(x, y, w, h, fill="url(#hatch-pir)", stroke="#0F172A", sw=0.25)  # 50mm PIR
    x, y, w, h = d1.rect_mm(132, 209, 900, 231)
    sh.rect(x, y, w, h, fill="url(#hatch-osb)", stroke="#0F172A", sw=0.28)  # 22mm Egger Protect

    # Front Wall vertical layers (Y=0..256, up to Z=680)
    wall_layers = [
        (0, 20, 53, 680, "url(#hatch-cedar)"),
        (20, 45, 53, 680, "#FFFFFF"),           # Horizontal batten zone
        (45, 70, 53, 680, "#F8FAFC"),           # Vertical counter-batten zone
        (70, 120, 53, 680, "url(#hatch-pir)"),  # 50mm continuous PIR
        (120, 132, 53, 680, "url(#hatch-osb)"), # 12mm ext OSB3
        (132, 238, 231, 680, "url(#hatch-rockwool)"),  # 106mm LGSF + 100mm Rockwool
        (238, 256, 231, 680, "url(#hatch-osb)"),       # 18mm int OSB3
    ]
    for y0, y1, z0, z1, fl in wall_layers:
        x, y, w, h = d1.rect_mm(y0, z0, y1, z1)
        sh.rect(x, y, w, h, fill=fl, stroke="#0F172A", sw=0.22)

    # Cut horizontal battens (25x50) and bottom LGSF track + skirting
    for zb in (78, 400):
        x, y, w, h = d1.rect_mm(20, zb - 25, 45, zb + 25)
        sh.rect(x, y, w, h, fill="url(#hatch-timber)", stroke="#0F172A", sw=0.2)
    x, y, w, h = d1.rect_mm(132, 231, 238, 281)
    sh.rect(x, y, w, h, fill="url(#hatch-steel)", stroke="#0F172A", sw=0.28)
    # VCL bright blue line at Y=238
    sh.line(d1.x(238), d1.y(231), d1.x(238), d1.y(680), stroke="#0284C7", sw=0.45)
    # 18x145mm Skirting (Y=256..274, Z=231..376)
    x, y, w, h = d1.rect_mm(256, 231, 274, 376)
    sh.rect(x, y, w, h, fill="#E5CFA9", stroke="#0F172A", sw=0.25)
    # Perforated insect mesh at base of 50mm cavity
    sh.line(d1.x(20), d1.y(53), d1.x(70), d1.y(53), stroke="#DC2626", sw=0.45)

    # Detail 1 Callouts
    sh.callout(d1.x(10), d1.y(580), d1.x(-110), d1.y(620), ["20 mm Western Red Cedar", "Vertical Cladding"], anchor="end", size=1.7)
    sh.callout(d1.x(45), d1.y(450), d1.x(-110), d1.y(470), ["2×25 mm Counter-Battens", "(50 mm Ventilated Cavity)"], anchor="end", size=1.7)
    sh.callout(d1.x(95), d1.y(310), d1.x(-110), d1.y(320), ["50 mm Continuous PIR", "+ 12 mm Ext. OSB3"], anchor="end", size=1.7)
    sh.callout(d1.x(150), d1.y(25), d1.x(-110), d1.y(120), ["Galvanised Ground Screw", "(50 mm Air Gap + 3 mm Pest Sheet)"], anchor="end", size=1.7)
    sh.callout(d1.x(185), d1.y(540), d1.x(420), d1.y(620), ["106 mm LGSF Stud + 100 mm Rockwool", "+ Blue VCL + 18 mm Int. OSB3"], anchor="start", size=1.7)
    sh.callout(d1.x(265), d1.y(320), d1.x(420), d1.y(440), ["18 × 145 mm Plywood Skirting", "(50 mm below Z=426 Window Sill)"], anchor="start", size=1.7)
    sh.callout(d1.x(550), d1.y(220), d1.x(420), d1.y(315), ["FFL +231: 22 mm Egger Protect", "over 50 mm PIR + 106 mm Floor Joists"], anchor="start", size=1.7)

    # DETAIL 2 (Bottom-Left): Boundary Steel Wall Horizontal Plan Section (1:10)
    sh.view_title(18, 146, "Detail 02 — Boundary Wall Horizontal Section (269 mm Euroclass A1)", "1:10")
    d2 = PlanTransform(ox=32.0, oy=230.0, denom=10)
    # Build-up along X = 0..269, length Y = 0..560
    b_layers = [
        (0, 33, "#3B4048", "33 Steel"),
        (33, 58, "#FFFFFF", "25 HB"),
        (58, 83, "#F8FAFC", "25 VB"),
        (83, 133, "url(#hatch-pir)", "50 PIR"),
        (133, 145, "url(#hatch-osb)", "12 OSB"),
        (145, 251, "url(#hatch-rockwool)", "106 LGSF"),
        (251, 269, "url(#hatch-osb)", "18 OSB"),
    ]
    for x0, x1, fl, _ in b_layers:
        x, y, w, h = d2.rect_mm(x0, 0, x1, 560)
        sh.rect(x, y, w, h, fill=fl, stroke="#0F172A", sw=0.22)
    # Cut vertical counter-batten & C-stud
    x, y, w, h = d2.rect_mm(58, 255, 83, 305)
    sh.rect(x, y, w, h, fill="url(#hatch-timber)", stroke="#0F172A", sw=0.2)
    x, y, w, h = d2.rect_mm(145, 255, 251, 305)
    sh.rect(x, y, w, h, fill="url(#hatch-steel)", stroke="#0F172A", sw=0.28)
    # VCL at X=251
    sh.line(d2.x(251), d2.y(0), d2.x(251), d2.y(560), stroke="#0284C7", sw=0.45)

    sh.dim_h(d2.x(0), d2.x(269), d2.y(-110), d2.y(0), d2.y(0), "269 mm TOTAL BOUNDARY WALL", text_dy=2.8, font_size=1.8)
    sh.callout(d2.x(16), d2.y(490), d2.x(380), d2.y(520), ["33 mm Anthracite Trapezoidal Steel (Euroclass A1)", "1000 mm off Left / Right / Rear Boundaries"], anchor="start", size=1.7)
    sh.callout(d2.x(70), d2.y(390), d2.x(380), d2.y(410), ["50 mm Ventilated Cavity (25+25 mm Timber Battens)"], anchor="start", size=1.7)
    sh.callout(d2.x(108), d2.y(280), d2.x(380), d2.y(300), ["50 mm Continuous PIR (Eliminates Steel Cold-Bridge)", "+ 12 mm External OSB3 Structural Sheathing"], anchor="start", size=1.7)
    sh.callout(d2.x(198), d2.y(180), d2.x(380), d2.y(180), ["106 mm LGSF C-Studs @ 600 c/c + 100 mm Rockwool"], anchor="start", size=1.7)
    sh.callout(d2.x(258), d2.y(80), d2.x(380), d2.y(75), ["Continuous Blue VCL + 18 mm Butt-Jointed Int. OSB3"], anchor="start", size=1.7)

    # DETAIL 3A (Top-Right): Front Clerestory Header & 220mm Fascia (1:10)
    sh.view_title(172, 20, "Detail 03A — Front Clerestory & 220 mm Fascia", "1:10")
    d3a = ElevTransform(ox=200.0, oy=120.0, denom=10, span_h=800.0)
    # Shift vertical datum so Z=2300 sits at oy=120
    def y3a(z: float) -> float:
        return 120.0 - (z - 2300.0) * 0.10

    # Kingspan roof sloping from Y=0 (Z=3000) to Y=800 (Z=2944)
    sh.poly(
        [(d3a.x(0), y3a(2845)), (d3a.x(800), y3a(z_joist_top(800))), (d3a.x(800), y3a(z_joist_top(800) + 120)), (d3a.x(0), y3a(2965))],
        fill="url(#hatch-pir)",
        stroke="#0F172A",
        sw=0.25,
    )
    sh.line(d3a.x(0), y3a(3000), d3a.x(800), y3a(z_roof_top(800)), stroke="#111827", sw=0.45)
    # 220mm Front Fascia (Z=2780..3000) + Top Cap
    sh.rect(d3a.x(-12), y3a(3000), 12 * 0.1, 220 * 0.1, fill="#1F242B", stroke="#0F172A", sw=0.28)
    sh.rect(d3a.x(-12), y3a(3004), 77 * 0.1, 4 * 0.1, fill="#1F242B", stroke="#0F172A", sw=0.22)
    # Front boxed roof ring-header (Y=132..238, Z=2730..2836)
    sh.poly(
        [(d3a.x(132), y3a(z_joist_bot(132))), (d3a.x(238), y3a(z_joist_bot(238))), (d3a.x(238), y3a(z_joist_top(238))), (d3a.x(132), y3a(z_joist_top(132)))],
        fill="url(#hatch-steel)",
        stroke="#0F172A",
        sw=0.32,
    )
    # Sloped Roof Joist behind header
    sh.poly(
        [(d3a.x(238), y3a(z_joist_bot(238))), (d3a.x(800), y3a(z_joist_bot(800))), (d3a.x(800), y3a(z_joist_top(800))), (d3a.x(238), y3a(z_joist_top(238)))],
        fill="url(#hatch-rockwool)",
        stroke="#0F172A",
        sw=0.22,
    )
    # 41mm cedar band above clerestory (Z=2739..2780)
    sh.rect(d3a.x(0), y3a(2780), 20 * 0.1, 41 * 0.1, fill="url(#hatch-cedar)", stroke="#0F172A", sw=0.2)
    # Clerestory Window (Z=2439..2739)
    sh.rect(d3a.x(70), y3a(2739), 62 * 0.1, 300 * 0.1, fill="#2B2E33", stroke="#0F172A", sw=0.25)
    sh.rect(d3a.x(88), y3a(2694), 28 * 0.1, 210 * 0.1, fill="#CFE4F2", stroke="#1E40AF", sw=0.2)
    # 106mm Boxed Transom Header (Z=2331..2437)
    sh.rect(d3a.x(132), y3a(2437), 106 * 0.1, 106 * 0.1, fill="url(#hatch-steel)", stroke="#0F172A", sw=0.3)

    sh.callout(d3a.x(-6), y3a(2920), d3a.x(920), y3a(2990), ["220 mm Anthracite Fascia (+3.000 m MAX)", "Overlaps 41 mm Cedar Band Above Clerestory"], anchor="start", size=1.7)
    sh.callout(d3a.x(185), y3a(2780), d3a.x(920), y3a(2840), ["Continuous Boxed 106 mm Front Ring-Header", "Carrying Roof Joists Over 2000 mm Clerestories"], anchor="start", size=1.7)
    sh.callout(d3a.x(100), y3a(2590), d3a.x(920), y3a(2640), ["300 mm Clerestory Window (Z=2439..2739)", "Integrated Part F Trickle Vent in Head"], anchor="start", size=1.7)
    sh.callout(d3a.x(185), y3a(2385), d3a.x(920), y3a(2440), ["108 mm Transom (106 mm Boxed LGSF Header)", "Separating Main Openings (+2331) & Clerestory"], anchor="start", size=1.7)

    # DETAIL 3B (Mid-Right): Rear 45mm Overhang & 110mm Box Gutter (1:10)
    sh.view_title(172, 134, "Detail 03B — Rear 45 mm Overhang & 110 mm Box Gutter", "1:10")
    d3b = ElevTransform(ox=200.0, oy=225.0, denom=10, span_h=800.0)
    def x3b(y_real: float) -> float:
        return 200.0 + (y_real - 3500.0) * 0.10
    def y3b(z: float) -> float:
        return 225.0 - (z - 2100.0) * 0.10

    # Rear Wall top (Y=3731..4000)
    for y0, y1, fl in [
        (3731, 3749, "url(#hatch-osb)"),
        (3749, 3855, "url(#hatch-rockwool)"),
        (3855, 3867, "url(#hatch-osb)"),
        (3867, 3917, "url(#hatch-pir)"),
        (3917, 3967, "#FFFFFF"),
        (3967, 4000, "#3B4048"),
    ]:
        ztop = z_joist_bot(y0) if y1 <= 3855 else z_joist_top(y1)
        sh.rect(x3b(y0), y3b(ztop), (y1 - y0) * 0.1, (ztop - 2120) * 0.1, fill=fl, stroke="#0F172A", sw=0.22)
    sh.line(x3b(3749), y3b(2120), x3b(3749), y3b(z_joist_bot(3749)), stroke="#0284C7", sw=0.42)

    # Sloped Roof Joist & Rear Rim Joist
    sh.poly(
        [(x3b(3500), y3b(z_joist_bot(3500))), (x3b(3855), y3b(z_joist_bot(3855))), (x3b(3855), y3b(z_joist_top(3855))), (x3b(3500), y3b(z_joist_top(3500)))],
        fill="url(#hatch-steel)",
        stroke="#0F172A",
        sw=0.26,
    )
    # Kingspan KS1000RW extending to Y=4045 (45mm overhang)
    sh.poly(
        [(x3b(3500), y3b(z_joist_top(3500))), (x3b(4045), y3b(z_joist_top(4045))), (x3b(4045), y3b(z_joist_top(4045) + 120)), (x3b(3500), y3b(z_joist_top(3500) + 120))],
        fill="url(#hatch-pir)",
        stroke="#0F172A",
        sw=0.25,
    )
    sh.line(x3b(3500), y3b(z_roof_top(3500)), x3b(4045), y3b(z_roof_top(4045)), stroke="#111827", sw=0.45)

    # 110 x 75mm Box Gutter (Y=4000..4110)
    sh.rect(x3b(4000), y3b(2554), 110 * 0.1, 75 * 0.1, fill="#1E293B", stroke="#0F172A", sw=0.3)
    sh.rect(x3b(4006), y3b(2554), 98 * 0.1, 69 * 0.1, fill="#FFFFFF", stroke="#0F172A", sw=0.18)

    sh.dim_h(x3b(4000), x3b(4045), y3b(2800), y3b(2720), y3b(2717), "45", text_dy=-1.2, font_size=1.7)
    sh.dim_h(x3b(4000), x3b(4110), y3b(2420), y3b(2480), y3b(2480), "110 GUTTER", text_dy=2.8, font_size=1.7)
    sh.callout(x3b(4030), y3b(2680), x3b(4220), y3b(2760), ["Kingspan KS1000RW (+2720 @ Y=4000)", "45 mm Drip Overhang into Box Gutter"], anchor="start", size=1.7)
    sh.callout(x3b(4110), y3b(2515), x3b(4220), y3b(2560), ["110 mm Black Box Gutter (Y=4000..4110)", "Maintains 890 mm Clear to Rear Boundary"], anchor="start", color="#DC2626", size=1.7)
    sh.callout(x3b(3983), y3b(2280), x3b(4220), y3b(2320), ["33 mm Euroclass A1 Anthracite Steel", "Over 50 mm Cavity + 50 mm PIR"], anchor="start", size=1.7)

    sh.scale_bar(20, 260, 10)
    sh.save(out_dir, "BC-03_Typical_Construction_Details")


def build_bc_04(out_dir: Path) -> None:
    sh = A3Sheet(
        dwg_no="BC-04",
        title="UK BUILDING REGULATIONS COMPLIANCE MATRIX & G3 / H3 SCHEMATICS",
        pack_label="Pack 02 — Local Council: Building Control",
        scale_text="NTS",
        status="FOR BUILDING CONTROL",
    )

    sh.view_title(18, 20, "UK Building Regulations Compliance Matrix (Future-Proofed Unfurnished Shell)", "NTS")

    sh.table(
        18,
        30,
        [20, 38, 198],
        ["Part", "Approved Document", "Compliance Specification Built into Unfurnished Shell (Zero Future Structural Rework)"],
        [
            ["Part A", "Structure", "15 ground screws (5×3 grid) + 106 mm LGSF floor @ 400 c/c, walls & roof @ 600 c/c inline; engineered for habitable domestic loads (1.5 kN/m² + partition allowance). LGSF SE Calcs required prior to manufacture."],
            ["Part B", "Fire Safety", "Euroclass A1 non-combustible 33 mm steel cladding on Left, Right & Rear walls @ 1000 mm setbacks. Front windows W1/W2 fitted with Part B side-hung egress hinges (clear ≥ 0.33 m², sill 195 mm). LD2 mains alarms pre-wired."],
            ["Part C", "Site Prep & Moisture", "50 mm ventilated air gap above ground screws + 3 mm solid black pest/moisture sheet + 50 mm ventilated wall cladding cavities with insect mesh + continuous warm-side VCL."],
            ["Part F", "Ventilation", "7× habitable-sized integrated trickle vents across all front glazing; 15 L/s rear-wall washroom extract fan; 10 mm pocket door undercut (8380 mm² ≥ 7600 mm²); capped Ø125 mm insulated rear-wall spare extract sleeve."],
            ["Part G", "Sanitation & G3 HW", "Washroom/WC sized for Part G sanitaryware; 80 L slimline horizontal unvented G3 electric cylinder (for gym shower/basin) with 8 L vessel, PRV, visible tundish & 22 mm copper D2 discharge to Z=+140 mm."],
            ["Part H", "Drainage (H1 & H3)", "Foul drain from back-left washroom (+ capped spare rear waste stub) to existing domestic sewer. Drained roof plan area 32.36 m² (> 25 m² H3 trigger) routed to BRE Digest 365 soakaway ≥ 5.0 m from all buildings."],
            ["Part K", "Impact & Glazing", "Central French door (Z=231..2331) and both tall front windows (sill 195 mm above FFL, < 800 mm threshold) glazed with BS EN 12150 / 12600 toughened/laminated safety glass."],
            ["Part L", "Energy / Thermal", "Roof ~0.11 W/m²K (KS1000RW 0.15 + 100 Rockwool); Walls ~0.20 W/m²K (50 continuous PIR + 100 Rockwool); Floor ~0.19 W/m²K (50 PIR + 100 Rockwool); Glazing 1.20 W/m²K — meets new-dwelling targets."],
            ["Part M", "Access (M4(1))", "Low-threshold French entrance door (2000 mm wide); upgraded 838 mm (2'9\") washroom pocket door; verified 2100 × 1200 mm washroom layout satisfying Approved Doc M4(1) Diagram 1.3 clearances."],
            ["Part P", "Electrical Safety", "Dedicated armoured SWA sub-main from main dwelling; RCBO consumer unit with spare ways; BS 7671 Section 701 bathroom zones strictly observed (15 L/s fan Outside Zones); NICEIC/NAPIT Part P certificate."],
            ["Part Q", "Security", "PAS 24 certified central French door & both ground-level front windows with multi-point locking & laminated security glazing (future dwelling-ready)."],
        ],
        row_h=9.6,
        header_h=5.8,
        font_size=1.72,
        title="1. Approved Documents A – Q Compliance Summary",
    )

    sh.table(
        18,
        150,
        [36, 134, 42, 44],
        ["Thermal Element", "Verified Layer Build-up", "Est. U-Value", "Part L New Target"],
        [
            ["Roof (4.0° Pitch)", "120 mm Kingspan QuadCore KS1000RW (U=0.15) + 100 mm Rockwool (0.038)", "0.11 (0.15 panel)", "≤ 0.16 W/m²K (PASS)"],
            ["External Walls (4×)", "50 mm Continuous Ext. PIR (R=2.25) + 12 OSB + 106 LGSF/100 Rockwool + VCL + 18 OSB", "~0.20 W/m²K", "≤ 0.26 W/m²K (PASS)"],
            ["Suspended Floor", "22 Egger Protect + 50 mm PIR (R=2.25) + 106 LGSF/100 Rockwool + 3 mm Pest Sheet", "~0.19 W/m²K", "≤ 0.18–0.22 (PASS)"],
            ["Doors & Windows", "Thermally broken Anthracite aluminium, low-E argon double glazing, PAS 24", "1.20 W/m²K", "≤ 1.40 W/m²K (PASS)"],
        ],
        row_h=6.2,
        header_h=5.6,
        font_size=1.78,
        title="2. Elemental Thermal Performance Summary (Part L Readiness)",
        aligns=["start", "start", "center", "center"],
    )

    # Right Upper: Part G3 Hot Water Safety Schematic
    gx, gy = 282.0, 20.0
    sh.rect(gx, gy, 122, 102, fill="#F8FAFC", stroke="#CBD5E1", sw=0.28)
    sh.rect(gx, gy, 122, 5.4, fill="#0F172A", stroke="none", sw=0)
    sh.text(gx + 2.2, gy + 3.7, "PART G3 UNVENTED HOT WATER SCHEMATIC", size=1.95, weight="bold", fill="#FFFFFF")

    # Draw simplified horizontal 80L cylinder, safety group, tundish, D2 rear exit
    sh.rect(gx + 10, gy + 14, 52, 18, fill="#FFFFFF", stroke="#0F172A", sw=0.35, rx=2.5)
    sh.text(gx + 36, gy + 22, "80 L HORIZONTAL G3 CYLINDER", size=1.8, weight="bold", fill="#0F172A", anchor="middle")
    sh.text(gx + 36, gy + 26.5, "e.g. Ariston Velis Evo (3 kW / 16 A)", size=1.55, fill="#475569", anchor="middle")
    sh.text(gx + 36, gy + 30.2, "Z = 1880..2386 (Rear Wall Bolted)", size=1.5, fill="#475569", anchor="middle")

    # T&P relief pipe -> Tundish -> D2 copper through rear wall
    sh.poly([(gx + 62, gy + 23), (gx + 69, gy + 23), (gx + 69, gy + 45)], fill="none", stroke="#B45309", sw=0.35, close=False)
    # Tundish symbol
    sh.poly([(gx + 65.5, gy + 45), (gx + 72.5, gy + 45), (gx + 69, gy + 51)], fill="#111827", stroke="#0F172A", sw=0.2)
    sh.text(gx + 74, gy + 47.5, "Visible Air-Gap Tundish", size=1.55, weight="bold", fill="#0F172A")
    sh.text(gx + 74, gy + 50.6, "(Z = 1470..1560, ≤600 mm", size=1.45, fill="#475569")
    sh.text(gx + 74, gy + 53.4, "from T&P valve)", size=1.45, fill="#475569")
    # 22mm copper D2 discharge drop >= 300mm vertical -> exit rear wall -> turned down to wall @ Z=140mm
    sh.poly([(gx + 69, gy + 51), (gx + 69, gy + 74), (gx + 111, gy + 74), (gx + 111, gy + 84)], fill="none", stroke="#C2410C", sw=0.45, close=False)
    sh.line(gx + 105, gy + 12, gx + 105, gy + 94, stroke="#475569", sw=0.4, dash="2.0,1.0")
    sh.text(gx + 106.2, gy + 18, "REAR WALL", size=1.4, weight="bold", fill="#475569")
    sh.text(gx + 106.2, gy + 89, "D2 Copper", size=1.5, weight="bold", fill="#C2410C")
    sh.text(gx + 106.2, gy + 92.2, "Z=+140mm", size=1.45, fill="#C2410C")

    # 8L Expansion Vessel + PRV below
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

    # Right Mid: Part H3 Soakaway Box
    sh.note_box(
        282,
        128,
        122,
        "Part H3 Rainwater Soakaway Specification",
        [
            "• Drained Roof Plan Area: 32.36 m² (> 25 m² H3 trigger).",
            "• Rear 110 mm gutter + Ø68 mm rear-left downpipe routed",
            "  via silt trap to modular attenuation crate soakaway.",
            "• Minimum Siting: ≥ 5.0 m clear of outbuilding, main",
            "  dwelling, and all site boundaries (BRE Digest 365).",
            "• Percolation Test: Carry out on-site trial pit prior to",
            "  sizing crate volume (typically 1.0–1.5 m³ for 32 m²).",
            "• Overflow: Safe overland routing within applicant's plot.",
        ],
        size=1.78,
        leading=2.95,
        fill="#EFF6FF",
        accent="#1D4ED8",
    )

    sh.save(out_dir, "BC-04_Building_Regs_Compliance_Matrix")


# ==============================================================================
# PACK 3: LGSF MANUFACTURER & STRUCTURAL ENGINEER
# ==============================================================================
def build_st_01(out_dir: Path) -> None:
    sh = A3Sheet(
        dwg_no="ST-01",
        title="STRUCTURAL GRID, FLOOR CHASSIS & GROUND SCREW REACTIONS",
        pack_label="Pack 03 — LGSF Manufacturer & Structural Engineer",
        scale_text="1:50",
        status="FOR STRUCTURAL TENDER & DETAILING",
    )

    sh.view_title(18, 22, "Floor Chassis Framing Plan (106 mm LGSF @ 400 mm c/c)", "1:50")
    tf = PlanTransform(ox=54.0, oy=192.0, denom=50)

    # Outer cladding dashed reference
    x, y, w, h = tf.rect_mm(0, 0, EXT_W, EXT_D)
    sh.rect(x, y, w, h, fill="none", stroke="#94A3B8", sw=0.22, dash="2.0,1.2")

    # Structural Gridlines A-E (X) and 1-3 (Y) aligned with 5x3 ground screw grid
    grid_x_labels = ["A", "B", "C", "D", "E"]
    for lbl, gx in zip(grid_x_labels, SCREW_XS):
        sh.line(tf.x(gx), tf.y(-800), tf.x(gx), tf.y(4550), stroke="#64748B", sw=0.16, dash="3.0,1.2,0.6,1.2")
        sh.circle(tf.x(gx), tf.y(4650), 2.3, fill="#FFFFFF", stroke="#0F172A", sw=0.28)
        sh.text(tf.x(gx), tf.y(4650) + 0.8, lbl, size=2.0, weight="bold", fill="#0F172A", anchor="middle")

    for lbl, gy in zip(["1", "2", "3"], SCREW_YS):
        sh.line(tf.x(-750), tf.y(gy), tf.x(8750), tf.y(gy), stroke="#64748B", sw=0.16, dash="3.0,1.2,0.6,1.2")
        sh.circle(tf.x(-850), tf.y(gy), 2.3, fill="#FFFFFF", stroke="#0F172A", sw=0.28)
        sh.text(tf.x(-850), tf.y(gy) + 0.8, lbl, size=2.0, weight="bold", fill="#0F172A", anchor="middle")

    # Perimeter 106 x 50mm Ring Beams (X=145..7855, Y=132..3855)
    for x0, y0, x1, y1 in [
        (STR_X0, STR_Y0, STR_X1, STR_Y0 + 50),
        (STR_X0, STR_Y1 - 50, STR_X1, STR_Y1),
        (STR_X0, STR_Y0 + 50, STR_X0 + 50, STR_Y1 - 50),
        (STR_X1 - 50, STR_Y0 + 50, STR_X1, STR_Y1 - 50),
    ]:
        rx, ry, rw, rh = tf.rect_mm(x0, y0, x1, y1)
        sh.rect(rx, ry, rw, rh, fill="#1E3A8A", stroke="#0F172A", sw=0.25)

    # 19 Interior Floor Joists @ 400mm c/c
    for jx in FLOOR_JOIST_XS:
        rx, ry, rw, rh = tf.rect_mm(jx - 25, STR_Y0 + 50, jx + 25, STR_Y1 - 50)
        sh.rect(rx, ry, rw, rh, fill="#93C5FD", stroke="#1E3A8A", sw=0.18)

    # Mid-span solid bridging line along Y=2000 (Grid 2)
    rx, ry, rw, rh = tf.rect_mm(STR_X0 + 50, 1975, STR_X1 - 50, 2025)
    sh.rect(rx, ry, rw, rh, fill="#3B82F6", stroke="#1E3A8A", sw=0.2)

    # 15 Ground Screw Reaction Markers
    for sx in SCREW_XS:
        for sy in SCREW_YS:
            sh.circle(tf.x(sx), tf.y(sy), 1.6, fill="#FEF3C7", stroke="#DC2626", sw=0.35)
            sh.line(tf.x(sx) - 1.2, tf.y(sy), tf.x(sx) + 1.2, tf.y(sy), stroke="#DC2626", sw=0.2)
            sh.line(tf.x(sx), tf.y(sy) - 1.2, tf.x(sx), tf.y(sy) + 1.2, stroke="#DC2626", sw=0.2)

    # Dimensions
    sh.dim_h(tf.x(STR_X0), tf.x(STR_X1), tf.y(-1200), tf.y(STR_Y0), tf.y(STR_Y0), "7710 STRUCTURAL STEEL CHASSIS", text_dy=3.0)
    sh.dim_h(tf.x(150), tf.x(2075), tf.y(-600), tf.y(150), tf.y(150), "1925", text_dy=-1.1, font_size=1.8)
    sh.dim_h(tf.x(2075), tf.x(4000), tf.y(-600), tf.y(150), tf.y(150), "1925", text_dy=-1.1, font_size=1.8)
    sh.dim_h(tf.x(4000), tf.x(5925), tf.y(-600), tf.y(150), tf.y(150), "1925", text_dy=-1.1, font_size=1.8)
    sh.dim_h(tf.x(5925), tf.x(7850), tf.y(-600), tf.y(150), tf.y(150), "1925", text_dy=-1.1, font_size=1.8)
    sh.dim_v(tf.y(STR_Y1), tf.y(STR_Y0), tf.x(8450), tf.x(STR_X1), tf.x(STR_X1), "3723 CHASSIS", text_dx=2.5)
    sh.dim_v(tf.y(3850), tf.y(2000), tf.x(-420), tf.x(150), tf.x(150), "1850", text_dx=-1.3, font_size=1.8)
    sh.dim_v(tf.y(2000), tf.y(150), tf.x(-420), tf.x(150), tf.x(150), "1850", text_dx=-1.3, font_size=1.8)

    # Joist pitch callout
    sh.callout(tf.x(4400), tf.y(2900), tf.x(4900), tf.y(4300), ["19× 106×50 mm LGSF Floor Joists @ 400 mm c/c", "Mid-Span Solid Bridging Along Grid 2 (Y=2000)"], anchor="start", size=1.75)

    # Right Sidebar Structural Criteria
    sh.note_box(
        276,
        20,
        128,
        "LGSF Floor Design Criteria (Eurocode 3)",
        [
            "• Structural Core Footprint: 7710 × 3723 mm",
            "  (X = 145..7855 mm, Y = 132..3855 mm).",
            "• Elevation Band: Z = +53 to +159 mm (106 mm deep)",
            "  bearing on 3 mm pest sheet over 15 ground screws.",
            "• Imposed Floor Load: Design for ≥ 1.5 kN/m² domestic",
            "  habitable + 0.5 kN/m² future internal partition",
            "  allowance (plus concentrated gym/workshop point load",
            "  check ≥ 2.0 kN per BS EN 1991-1-1).",
            "• Subfloor Diaphragm: 22 mm Egger Protect P5 T&G",
            "  screw-fixed over 50 mm PIR (verify fastener spec).",
            "• Corrosion Protection: Min Z275 galvanised steel",
            "  (S350GD / S450GD to BS EN 10346).",
        ],
        size=1.8,
        leading=2.95,
    )

    sh.note_box(
        276,
        118,
        128,
        "Important Manufacturer Disclaimer",
        [
            "NOT FOR MANUFACTURE UNTIL STRUCTURAL SIGN-OFF.",
            "This drawing defines nominal architectural envelopes,",
            "grids, openings, and load paths. Final cold-formed",
            "steel section gauges (e.g. 1.2–2.0 mm), lip sizes,",
            "web stiffeners over ground screws, screw patterns,",
            "and Eurocode 3 Part A calculations are to be",
            "completed and stamped by the LGSF Supplier's",
            "Chartered Structural Engineer.",
        ],
        size=1.8,
        leading=2.95,
        fill="#FFFBEB",
        accent="#B45309",
    )

    sh.scale_bar(20, 258, 50)
    sh.save(out_dir, "ST-01_Structural_Grid_and_Floor_Chassis")


def build_st_02(out_dir: Path) -> None:
    sh = A3Sheet(
        dwg_no="ST-02",
        title="ROOF JOIST & BOXED HEADER FRAMING PLAN (4.0° PITCH)",
        pack_label="Pack 03 — LGSF Manufacturer & Structural Engineer",
        scale_text="1:50",
        status="FOR STRUCTURAL TENDER & DETAILING",
    )

    sh.view_title(18, 22, "Sloped Roof Framing Plan (106 mm LGSF @ 600 mm c/c, 4.0° Pitch)", "1:50")
    tf = PlanTransform(ox=54.0, oy=192.0, denom=50)

    # Outer roof panel dashed outline (8000 x 4045)
    x, y, w, h = tf.rect_mm(0, 0, EXT_W, Y_ROOF_OVERHANG)
    sh.rect(x, y, w, h, fill="#F8FAFC", stroke="#64748B", sw=0.24, dash="2.2,1.2")

    # Continuous Boxed Front Roof Ring-Header (Y=132..238, X=145..7855)
    rx, ry, rw, rh = tf.rect_mm(STR_X0, FW_Y0, STR_X1, FW_Y1)
    sh.rect(rx, ry, rw, rh, fill="#1E3A8A", stroke="#0F172A", sw=0.3)

    # Rear Rim Joist (Y=3805..3855, X=145..7855)
    rx, ry, rw, rh = tf.rect_mm(STR_X0, RW_Y1 - 50, STR_X1, RW_Y1)
    sh.rect(rx, ry, rw, rh, fill="#1D4ED8", stroke="#0F172A", sw=0.25)

    # 15 Sloped Roof Joists (Verge Left + 13 @ 600 c/c aligned with rear studs + Verge Right)
    joist_xs = [STR_X0 + 25] + REAR_STUD_XS + [STR_X1 - 25]
    for jx in joist_xs:
        rx, ry, rw, rh = tf.rect_mm(jx - 25, FW_Y1, jx + 25, RW_Y1 - 50)
        sh.rect(rx, ry, rw, rh, fill="#93C5FD", stroke="#1E3A8A", sw=0.2)

    # Highlight the 3 Clerestory clear spans under front header (dashed orange)
    for cx0, cx1, lbl in [(650, 2650, "2000 SPAN C1"), (3000, 5000, "2000 SPAN C2/D1"), (5350, 7350, "2000 SPAN C3")]:
        hx, hy, hw, hh = tf.rect_mm(cx0, FW_Y0 - 110, cx1, FW_Y0)
        sh.rect(hx, hy, hw, hh, fill="#FEF3C7", stroke="#D97706", sw=0.25)
        sh.text(tf.x((cx0 + cx1) / 2), tf.y(-280), lbl, size=1.65, weight="bold", fill="#B45309", anchor="middle")

    # Double boxed king-post support markers along front header
    for kp_x in [600, 2700, 2950, 5050, 5300, 7400]:
        sh.circle(tf.x(kp_x), tf.y(185), 1.4, fill="#DC2626", stroke="#FFFFFF", sw=0.2)

    # Roof slope arrow
    sh.line(tf.x(4000), tf.y(750), tf.x(4000), tf.y(3300), stroke="#0F172A", sw=0.45, marker_end="arrow-end")
    sh.text(tf.x(4000), tf.y(2050), "4.0° FALL (-0.070)", size=2.3, weight="bold", fill="#0F172A", anchor="middle", halo=True)
    sh.text(tf.x(4000), tf.y(1720), "Joist Underside: +2730 (Front) → +2469 (Rear)", size=1.75, fill="#334155", anchor="middle", halo=True)

    # Dimensions
    sh.dim_h(tf.x(STR_X0), tf.x(STR_X1), tf.y(-950), tf.y(FW_Y0), tf.y(FW_Y0), "7710 ROOF FRAME WIDTH", text_dy=3.0)
    sh.dim_h(tf.x(2800), tf.x(3400), tf.y(4300), tf.y(RW_Y1), tf.y(RW_Y1), "600 TYP", text_dy=-1.2, font_size=1.75)
    sh.dim_h(tf.x(3400), tf.x(4000), tf.y(4300), tf.y(RW_Y1), tf.y(RW_Y1), "600 TYP", text_dy=-1.2, font_size=1.75)
    sh.dim_v(tf.y(RW_Y1), tf.y(FW_Y0), tf.x(-480), tf.x(STR_X0), tf.x(STR_X0), "3723 FRAME SPAN", text_dx=-1.4)
    sh.dim_v(tf.y(Y_ROOF_OVERHANG), tf.y(EXT_D), tf.x(8450), tf.x(EXT_W), tf.x(EXT_W), "45", text_dx=2.2, font_size=1.7)

    # Right Sidebar
    sh.note_box(
        276,
        20,
        128,
        "Roof Framing & Load Path Specification",
        [
            "• 15× Sloped Roof Joists: 106 × 50 mm LGSF C-sections",
            "  (13 interior @ 600 mm c/c + 2 verge joists at X=145",
            "  and X=7855), spanning 3567 mm clear front-to-back.",
            "• Inline Eurocode 3 Load Path: All 13 interior roof",
            "  joists sit directly inline over rear wall studs.",
            "• Continuous Front Boxed Ring-Header (Y=132..238):",
            "  Heavy-duty 106 mm boxed header spanning all three",
            "  2000 mm clerestory openings, bearing onto double",
            "  boxed 106×100 mm king posts (red dots).",
            "• Roof Deck: 120 mm Kingspan KS1000RW panels fixed",
            "  directly to top flanges (45 mm rear overhang past",
            "  steel cladding; zero timber roof deck required).",
            "• Imposed Roof Load: Snow ≥ 0.75 kN/m² + maintenance",
            "  + wind uplift tie-down straps to ground screw chassis.",
        ],
        size=1.8,
        leading=2.95,
    )

    sh.scale_bar(20, 258, 50)
    sh.save(out_dir, "ST-02_Roof_Joist_and_Header_Plan")


def build_st_03(out_dir: Path) -> None:
    sh = A3Sheet(
        dwg_no="ST-03",
        title="UNFOLDED EXTERNAL LGSF WALL PANEL FRAMING ELEVATIONS",
        pack_label="Pack 03 — LGSF Manufacturer & Structural Engineer",
        scale_text="1:50",
        status="FOR STRUCTURAL TENDER & DETAILING",
    )

    # 1. FRONT WALL FRAME (Top-Left, 1:50 -> 7710mm = 154.2 mm)
    sh.view_title(18, 19, "Panel WF-01 — Front Wall Structural Frame (Y = 132..238)", "1:50")
    ef = ElevTransform(ox=24.0, oy=90.0, denom=50, span_h=EXT_W)
    zf_top = z_joist_bot(185.0)
    # Bottom tracks (cut at door 3000..5000)
    for x0, x1 in [(STR_X0, 3000), (5000, STR_X1)]:
        rx, ry, rw, rh = ef.rect_mm(x0, Z_FFL, x1, Z_FFL + 50)
        sh.rect(rx, ry, rw, rh, fill="#93C5FD", stroke="#1E3A8A", sw=0.2)
    # Continuous Front Boxed Roof Ring-Header
    rx, ry, rw, rh = ef.rect_mm(STR_X0, zf_top, STR_X1, zf_top + 106)
    sh.rect(rx, ry, rw, rh, fill="#1E3A8A", stroke="#0F172A", sw=0.28)
    # Full-height studs & double boxed king posts
    full_studs = [
        (145, 195, False), (201, 251, False),
        (550, 650, True), (2650, 2750, True), (2900, 3000, True),
        (5000, 5100, True), (5250, 5350, True), (7350, 7450, True),
        (7749, 7799, False), (7805, 7855, False),
    ]
    for x0, x1, kp in full_studs:
        rx, ry, rw, rh = ef.rect_mm(x0, Z_FFL + 50, x1, zf_top)
        sh.rect(rx, ry, rw, rh, fill="#1D4ED8" if kp else "#93C5FD", stroke="#0F172A", sw=0.2)
    # Lower jamb king posts & infill studs (Z=281..2331)
    for x0, x1, kp in [(900, 1000, True), (2000, 2100, True), (2325, 2375, False), (5625, 5675, False), (5900, 6000, True), (7000, 7100, True)]:
        rx, ry, rw, rh = ef.rect_mm(x0, Z_FFL + 50, x1, Z_LHEAD)
        sh.rect(rx, ry, rw, rh, fill="#1D4ED8" if kp else "#93C5FD", stroke="#0F172A", sw=0.18)
    # Sill tracks & cripples
    for wx0, wx1 in [(1000, 2000), (6000, 7000)]:
        rx, ry, rw, rh = ef.rect_mm(wx0, Z_WSILL - 50, wx1, Z_WSILL)
        sh.rect(rx, ry, rw, rh, fill="#93C5FD", stroke="#0F172A", sw=0.18)
        cx = (wx0 + wx1) / 2.0
        rx, ry, rw, rh = ef.rect_mm(cx - 25, Z_FFL + 50, cx + 25, Z_WSILL - 50)
        sh.rect(rx, ry, rw, rh, fill="#93C5FD", stroke="#0F172A", sw=0.18)
    # 3 Boxed Transom Headers (Z=2331..2437)
    for hx0, hx1 in [(650, 2650), (3000, 5000), (5350, 7350)]:
        rx, ry, rw, rh = ef.rect_mm(hx0, Z_LHEAD, hx1, Z_LHEAD + 106)
        sh.rect(rx, ry, rw, rh, fill="#1E3A8A", stroke="#0F172A", sw=0.24)
    # Highlight solid pier X=5000..5350 (future partition landing)
    rx, ry, rw, rh = ef.rect_mm(5000, Z_FFL, 5350, zf_top)
    sh.rect(rx, ry, rw, rh, fill="#FEF3C7", stroke="#D97706", sw=0.25, dash="1.2,0.8", opacity=0.45)
    sh.text(ef.x(5175), ef.y(1300), "SOLID PIER", size=1.45, weight="bold", fill="#92400E", anchor="middle", rotate=-90)
    # Opening SO labels
    for oid, _, ox0, ox1, oz0, oz1 in FRONT_OPENINGS:
        sh.text(ef.x((ox0 + ox1) / 2), ef.y((oz0 + oz1) / 2), f"{oid}: {int(ox1-ox0)}×{int(oz1-oz0)}", size=1.55, weight="bold", fill="#334155", anchor="middle")
    sh.dim_h(ef.x(STR_X0), ef.x(STR_X1), ef.y(-200), ef.y(Z_FFL), ef.y(Z_FFL), "7710 (X=145..7855)", text_dy=2.6, font_size=1.8)

    # 2. REAR WALL FRAME (Bottom-Left, 1:50)
    sh.view_title(18, 114, "Panel WR-01 — Rear Wall Structural Frame (Y = 3749..3855, 600 mm c/c)", "1:50")
    er = ElevTransform(ox=24.0, oy=186.0, denom=50, span_h=EXT_W)
    zr_top = z_joist_bot(3802.0)
    # Tracks
    rx, ry, rw, rh = er.rect_mm(STR_X0, Z_FFL, STR_X1, Z_FFL + 50)
    sh.rect(rx, ry, rw, rh, fill="#93C5FD", stroke="#1E3A8A", sw=0.2)
    rx, ry, rw, rh = er.rect_mm(STR_X0, zr_top - 50, STR_X1, zr_top)
    sh.rect(rx, ry, rw, rh, fill="#93C5FD", stroke="#1E3A8A", sw=0.2)
    # Corner double studs + 13 studs @ 600 c/c
    rear_studs = [(145, 195), (201, 251)] + [(xc - 25, xc + 25) for xc in REAR_STUD_XS] + [(7749, 7799), (7805, 7855)]
    for x0, x1 in rear_studs:
        rx, ry, rw, rh = er.rect_mm(x0, Z_FFL + 50, x1, zr_top - 50)
        sh.rect(rx, ry, rw, rh, fill="#93C5FD", stroke="#0F172A", sw=0.18)
    # Structural Backing / Nogging Zone (X=2511..5030, high Z=1800..2400 & low Z=750..1150)
    for zb0, zb1, zlbl, lbl in [
        (1820, 2390, 2245, "HIGH PLANT/SHELVING BACKING (80L CYLINDER)"),
        (750, 1100, 925, "LOW SERVICE / BENCH BACKING"),
    ]:
        rx, ry, rw, rh = er.rect_mm(2511, zb0, 5030, zb1)
        sh.rect(rx, ry, rw, rh, fill="#FEF3C7", stroke="#D97706", sw=0.26, dash="1.5,0.9", opacity=0.65)
        sh.text(er.x(3770), er.y(zlbl), lbl, size=1.55, weight="bold", fill="#92400E", anchor="middle", halo=True)
    # Duct penetrations (15 L/s fan X=1700, spare 125mm X=3900)
    sh.circle(er.x(1700), er.y(2331), 1.6, fill="#DBEAFE", stroke="#1D4ED8", sw=0.25)
    sh.circle(er.x(3900), er.y(2100), 1.6, fill="#E0F2FE", stroke="#0284C7", sw=0.25, dash="0.7,0.5")
    sh.dim_h(er.x(STR_X0), er.x(STR_X1), er.y(-200), er.y(Z_FFL), er.y(Z_FFL), "7710 (13 STUDS @ 600 c/c INLINE W/ ROOF JOISTS)", text_dy=2.6, font_size=1.8)

    # 3 & 4. LEFT & RIGHT RAKED SIDE WALL FRAMES (Right side, 1:50 -> 3511 mm = 70.2 mm each)
    for idx, (title, ox_s, oy_s, flip_s) in enumerate([
        ("Panel WL-01 — Left Raked Wall (X = 145..251)", 214.0, 90.0, True),
        ("Panel WRt-01 — Right Raked Wall (X = 7749..7855)", 312.0, 90.0, False),
    ]):
        sh.view_title(ox_s - 6, 19, title, "1:50")
        es = ElevTransform(ox_s, oy_s, denom=50, flip_h=flip_s, span_h=EXT_D)
        # Bottom track (Y=238..3749)
        rx, ry, rw, rh = es.rect_mm(FW_Y1, Z_FFL, RW_Y0, Z_FFL + 50)
        sh.rect(rx, ry, rw, rh, fill="#93C5FD", stroke="#1E3A8A", sw=0.2)
        # Raked top track
        zt0, zt1 = z_joist_bot(FW_Y1), z_joist_bot(RW_Y0)
        sh.poly(
            [(es.x(FW_Y1), es.y(zt0 - 50)), (es.x(RW_Y0), es.y(zt1 - 50)), (es.x(RW_Y0), es.y(zt1)), (es.x(FW_Y1), es.y(zt0))],
            fill="#93C5FD",
            stroke="#1E3A8A",
            sw=0.22,
        )
        # Studs
        s_ints = [(FW_Y1, FW_Y1 + 50)] + [(yc - 25, yc + 25) for yc in SIDE_STUD_YS] + [(RW_Y0 - 50, RW_Y0)]
        for y0, y1 in s_ints:
            sh.poly(
                [(es.x(y0), es.y(Z_FFL + 50)), (es.x(y1), es.y(Z_FFL + 50)), (es.x(y1), es.y(z_joist_bot(y1) - 50)), (es.x(y0), es.y(z_joist_bot(y0) - 50))],
                fill="#93C5FD",
                stroke="#0F172A",
                sw=0.18,
            )
        sh.dim_h(min(es.x(FW_Y1), es.x(RW_Y0)), max(es.x(FW_Y1), es.x(RW_Y0)), es.y(-200), es.y(Z_FFL), es.y(Z_FFL), "3511 (600 c/c)", text_dy=2.6, font_size=1.75)

    # Framing Legend & Key Notes (Lower Right above Title Block)
    sh.note_box(
        208,
        118,
        196,
        "External Wall Panel Framing Key & Notes",
        [
            "• Dark Blue Members: Heavy-duty Double Boxed 106×100 mm King Posts & Boxed 106 mm Headers.",
            "• Light Blue Members: Standard 106×50 mm LGSF C-Studs (@ 600 mm c/c) & 50 mm U-Tracks.",
            "• Amber Dashed Zones: (1) Front Solid Pier X=5000..5350 kept clear for future internal partition landing;",
            "  (2) Rear Wall Structural Backing/Noggings X=2511..5030 for 80 L hot-water cylinder & heavy workshop plant.",
            "• External Racking Diaphragm: 12 mm Structural OSB3 sheathing screw-fixed externally across all 4 walls.",
            "• Raked Side Walls: Continuous 4.0° slope matching roof joist soffit plane z = 2739 - 0.070·y (mm).",
            "• All Structural Openings (SO) are exact nominal frame openings — verify glazing tolerance with GL-01.",
        ],
        size=1.8,
        leading=2.95,
    )

    sh.scale_bar(20, 258, 50)
    sh.save(out_dir, "ST-03_External_Wall_Panel_Elevations")


def build_st_04(out_dir: Path) -> None:
    sh = A3Sheet(
        dwg_no="ST-04",
        title="INTERNAL WASHROOM PARTITION FRAMING & LGSF OPENING SCHEDULE",
        pack_label="Pack 03 — LGSF Manufacturer & Structural Engineer",
        scale_text="1:25",
        status="FOR STRUCTURAL TENDER & DETAILING",
    )

    # 1:25 Elevation of Washroom Front Partition (X=269..2511 -> 2242 mm = 89.7 mm @ 1:25)
    sh.view_title(18, 20, "Panel WP-01 — Washroom Front Partition (Y = 2389..2531)", "1:25")
    ep1 = ElevTransform(ox=28.0, oy=132.0, denom=25, span_h=2242.0)
    z_p1_top = z_joist_bot(2460.0)  # 2566.8 mm
    # Map local h = X - 269
    # Bottom track (cut at 838mm doorway X=1531..2369 -> h=1262..2100)
    rx, ry, rw, rh = ep1.rect_mm(0, Z_FFL, 1262, Z_FFL + 50)
    sh.rect(rx, ry, rw, rh, fill="#93C5FD", stroke="#1E3A8A", sw=0.24)
    rx, ry, rw, rh = ep1.rect_mm(2100, Z_FFL, 2242, Z_FFL + 50)
    sh.rect(rx, ry, rw, rh, fill="#93C5FD", stroke="#1E3A8A", sw=0.24)
    # Top track
    rx, ry, rw, rh = ep1.rect_mm(0, z_p1_top - 50, 2242, z_p1_top)
    sh.rect(rx, ry, rw, rh, fill="#93C5FD", stroke="#1E3A8A", sw=0.24)
    # Left solid service wall studs (h=0..373 -> X=269..642)
    for h0, h1 in [(0, 50), (323, 373)]:
        rx, ry, rw, rh = ep1.rect_mm(h0, Z_FFL + 50, h1, z_p1_top - 50)
        sh.rect(rx, ry, rw, rh, fill="#93C5FD", stroke="#0F172A", sw=0.22)
    # Pocket cassette steel zone (h=373..1262 -> 889 mm wide, Z=231..2212)
    rx, ry, rw, rh = ep1.rect_mm(373, Z_FFL + 50, 1262, Z_FFL + POCKET_DOOR_H)
    sh.rect(rx, ry, rw, rh, fill="#E2E8F0", stroke="#334155", sw=0.26, dash="2.0,1.0")
    sh.text(ep1.x(817), ep1.y(1320), "889 mm STEEL", size=1.85, weight="bold", fill="#1E293B", anchor="middle")
    sh.text(ep1.x(817), ep1.y(1170), "POCKET CASSETTE", size=1.8, fill="#334155", anchor="middle")
    sh.text(ep1.x(817), ep1.y(1020), "(NO DEEP FIXINGS)", size=1.6, weight="bold", fill="#DC2626", anchor="middle")
    # Overhead pocket track header (h=373..2100, Z=2212..2292)
    rx, ry, rw, rh = ep1.rect_mm(373, Z_FFL + POCKET_DOOR_H, 2100, Z_FFL + POCKET_DOOR_H + 80)
    sh.rect(rx, ry, rw, rh, fill="#1E3A8A", stroke="#0F172A", sw=0.25)
    # Cripples above pocket header
    for hc in [600, 1000, 1400, 1800]:
        rx, ry, rw, rh = ep1.rect_mm(hc - 25, Z_FFL + POCKET_DOOR_H + 80, hc + 25, z_p1_top - 50)
        sh.rect(rx, ry, rw, rh, fill="#93C5FD", stroke="#0F172A", sw=0.18)
    # Right junction jamb stud (h=2100..2150) & corner return (2192..2242)
    for h0, h1 in [(2100, 2150), (2192, 2242)]:
        rx, ry, rw, rh = ep1.rect_mm(h0, Z_FFL + 50, h1, z_p1_top - 50)
        sh.rect(rx, ry, rw, rh, fill="#1D4ED8", stroke="#0F172A", sw=0.22)
    # Clear 838 x 1981 mm doorway annotation
    rx, ry, rw, rh = ep1.rect_mm(1262, Z_FFL, 2100, Z_FFL + POCKET_DOOR_H)
    sh.rect(rx, ry, rw, rh, fill="#FFFFFF", stroke="#0F172A", sw=0.28)
    sh.text(ep1.x(1681), ep1.y(1280), "838 × 1981 mm", size=1.9, weight="bold", fill="#0F172A", anchor="middle")
    sh.text(ep1.x(1681), ep1.y(1130), "CLEAR OPENING", size=1.7, fill="#334155", anchor="middle")
    sh.text(ep1.x(1681), ep1.y(980), "(Part M4(1) + 10mm", size=1.55, fill="#1D4ED8", anchor="middle")
    sh.text(ep1.x(1681), ep1.y(850), "Part F Undercut)", size=1.55, fill="#1D4ED8", anchor="middle")

    sh.dim_h(ep1.x(0), ep1.x(373), ep1.y(-160), ep1.y(Z_FFL), ep1.y(Z_FFL), "373 SVC", text_dy=2.8, font_size=1.65)
    sh.dim_h(ep1.x(373), ep1.x(1262), ep1.y(-160), ep1.y(Z_FFL), ep1.y(Z_FFL), "889 CASSETTE", text_dy=2.8, font_size=1.7)
    sh.dim_h(ep1.x(1262), ep1.x(2100), ep1.y(-160), ep1.y(Z_FFL), ep1.y(Z_FFL), "838 DOOR", text_dy=2.8, font_size=1.75)
    sh.dim_v(ep1.y(Z_FFL + POCKET_DOOR_H), ep1.y(Z_FFL), ep1.x(2360), ep1.x(2242), ep1.x(2242), "1981", text_dx=2.2, font_size=1.75)

    # 1:25 Elevation of Washroom Right Return Partition (Y=2407..3731 -> 1324 mm = 53.0 mm @ 1:25)
    sh.view_title(148, 20, "Panel WP-02 — Right Return (X = 2369..2511)", "1:25")
    ep2 = ElevTransform(ox=156.0, oy=132.0, denom=25, span_h=1324.0)
    # Bottom track
    rx, ry, rw, rh = ep2.rect_mm(0, Z_FFL, 1324, Z_FFL + 50)
    sh.rect(rx, ry, rw, rh, fill="#93C5FD", stroke="#1E3A8A", sw=0.22)
    # Raked top track (Y=2407 -> Z=2570.5; Y=3731 -> Z=2477.8)
    z0_r, z1_r = z_joist_bot(2407.0), z_joist_bot(3731.0)
    sh.poly(
        [(ep2.x(0), ep2.y(z0_r - 50)), (ep2.x(1324), ep2.y(z1_r - 50)), (ep2.x(1324), ep2.y(z1_r)), (ep2.x(0), ep2.y(z0_r))],
        fill="#93C5FD",
        stroke="#1E3A8A",
        sw=0.22,
    )
    # Studs @ ~400 c/c (leave bay at Y=3000..3500 -> h=593..1093 for 80mm concealed cistern!)
    for h0, h1 in [(0, 50), (420, 470), (540, 590), (1095, 1145), (1274, 1324)]:
        za = z_joist_bot(2407.0 + h0) - 50
        zb = z_joist_bot(2407.0 + h1) - 50
        sh.poly(
            [(ep2.x(h0), ep2.y(Z_FFL + 50)), (ep2.x(h1), ep2.y(Z_FFL + 50)), (ep2.x(h1), ep2.y(zb)), (ep2.x(h0), ep2.y(za))],
            fill="#93C5FD",
            stroke="#0F172A",
            sw=0.2,
        )
    # Concealed 80mm Cistern Bay highlight (h=590..1095, Z=281..1400)
    rx, ry, rw, rh = ep2.rect_mm(590, Z_FFL + 50, 1095, 1400)
    sh.rect(rx, ry, rw, rh, fill="#DBEAFE", stroke="#1D4ED8", sw=0.26, dash="1.5,0.9")
    sh.text(ep2.x(842), ep2.y(960), "505 mm STUD BAY", size=1.7, weight="bold", fill="#1E40AF", anchor="middle")
    sh.text(ep2.x(842), ep2.y(820), "FOR 80 mm CONCEALED", size=1.55, fill="#1E40AF", anchor="middle")
    sh.text(ep2.x(842), ep2.y(690), "WC CISTERN FRAME", size=1.55, fill="#1E40AF", anchor="middle")
    sh.dim_h(ep2.x(0), ep2.x(1324), ep2.y(-160), ep2.y(Z_FFL), ep2.y(Z_FFL), "1324 (RAKED 4.0°)", text_dy=2.8, font_size=1.75)

    # Structural Opening Schedule Table (Bottom-Left)
    sh.table(
        18,
        152,
        [18, 42, 34, 34, 34, 86],
        ["ID", "Panel / Location", "SO Width", "SO Height", "Sill / Head Z", "Structural Header & Jamb Spec"],
        [
            ["D1", "WF-01 Front Centre", "2000 mm", "2100 mm", "231 / 2331", "Double boxed 106×100 king posts + 106 boxed transom"],
            ["W1", "WF-01 Front Left", "1000 mm", "1905 mm", "426 / 2331", "Double boxed jambs + sill track + 2000 boxed transom"],
            ["W2", "WF-01 Front Right", "1000 mm", "1905 mm", "426 / 2331", "Double boxed jambs + sill track + 2000 boxed transom"],
            ["C1", "WF-01 Clerestory L", "2000 mm", "300 mm", "2439 / 2739", "Continuous boxed 106 mm front roof ring-header above"],
            ["C2", "WF-01 Clerestory C", "2000 mm", "300 mm", "2439 / 2739", "Continuous boxed 106 mm front roof ring-header above"],
            ["C3", "WF-01 Clerestory R", "2000 mm", "300 mm", "2439 / 2739", "Continuous boxed 106 mm front roof ring-header above"],
            ["ID1", "WP-01 Washroom", "838 mm", "1981 mm", "231 / 2212", "889 mm steel pocket cassette + overhead slider track"],
        ],
        row_h=5.6,
        header_h=5.6,
        font_size=1.75,
        title="Structural Openings Schedule (Full Member CSV: LGSF_OPENINGS_AND_MEMBERS.csv)",
        aligns=["center", "start", "end", "end", "center", "start"],
    )

    # Right Sidebar Summary
    sh.note_box(
        248,
        20,
        156,
        "LGSF Member Count Summary (Nominal)",
        [
            "• Floor Chassis (Z=53..159): 4 perimeter rim beams + 19 floor joists @ 400 c/c",
            "  + 20 mid-span bridging blocks (106×50 mm C-section).",
            "• External Wall Panels (Z=231..raked): 39 standard 106×50 mm C-studs + 10 double",
            "  boxed 106×100 mm king posts + 3 boxed 106 mm transom headers + U-tracks.",
            "• Roof Framing (4.0° slope): 15× 106×50 mm roof joists (13 @ 600 c/c + 2 verge)",
            "  + 1 continuous 7710 mm boxed front ring-header + 1 rear rim joist.",
            "• Washroom Partitions (WP-01 & WP-02): 106×50 mm studs @ 400 c/c, raked top",
            "  tracks, 889 mm pocket cassette bay, 505 mm concealed cistern bay.",
            "• Structural Backing: Heavy steel noggings at rear wall X=2511..5030 (high & low).",
            "• Detailed CSV Schedule Exported: drawings/03-lgsf-manufacturer/LGSF_OPENINGS_AND_MEMBERS.csv",
        ],
        size=1.8,
        leading=3.1,
    )

    sh.scale_bar(20, 258, 25)
    sh.save(out_dir, "ST-04_Internal_Partition_Framing_and_Schedule")

    # Export LGSF_OPENINGS_AND_MEMBERS.csv
    rows = [
        ["FLOOR", "Floor_RimBeam_Front", "106x50 C-Rim", 1, 7710, "X=145..7855, Y=132..182, Z=53..159", "Bears on 5 front ground screws"],
        ["FLOOR", "Floor_RimBeam_Rear", "106x50 C-Rim", 1, 7710, "X=145..7855, Y=3805..3855, Z=53..159", "Bears on 5 rear ground screws"],
        ["FLOOR", "Floor_RimBeam_Sides", "106x50 C-Rim", 2, 3623, "X=145 & X=7805, Y=182..3805, Z=53..159", "Left & right perimeter rim"],
        ["FLOOR", "Floor_Joists_400cc", "106x50 C-Joist", 19, 3623, "X=400..7600 @ 400 c/c, Z=53..159", "Domestic 1.5 kN/m2 + partition allow."],
        ["FLOOR", "Floor_MidBridging", "106x50 Blocking", 20, 350, "Along Y=2000 (Grid 2), Z=53..159", "Mid-span spine over 5 centre screws"],
        ["WALL_FRONT", "WF-01_BotTrack", "106x50 U-Track", 2, 2855, "X=145..3000 & 5000..7855, Z=231..281", "Cut cleanly at 2000mm French door"],
        ["WALL_FRONT", "WF-01_FullKingPosts", "106x100 Boxed", 6, 2445, "X=600,2700,2950,5050,5300,7400", "Double boxed full-height clerestory/door posts"],
        ["WALL_FRONT", "WF-01_LowerKingPosts", "106x100 Boxed", 4, 2050, "X=950,2050,5950,7050, Z=281..2331", "Window W1/W2 jamb king posts"],
        ["WALL_FRONT", "WF-01_CornerAndInfill", "106x50 C-Stud", 6, 2310, "Corners + X=2350 & X=5650", "4 corner studs + 2 infill studs"],
        ["WALL_FRONT", "WF-01_BoxedTransoms", "106x106 Boxed", 3, 2000, "X=650..2650, 3000..5000, 5350..7350, Z=2331..2437", "Transom lintels separating main & clerestory"],
        ["WALL_REAR", "WR-01_Tracks", "106x50 U-Track", 2, 7710, "X=145..7855, Y=3749..3855", "Bottom + raked top track"],
        ["WALL_REAR", "WR-01_Studs_600cc", "106x50 C-Stud", 17, 2142, "4 corner + 13 @ 600 c/c (X=400..7600)", "Inline with roof joists; + backing X=2511..5030"],
        ["WALL_SIDES", "WL-01_WRt-01_Tracks", "106x50 U-Track", 4, 3511, "Left X=145..251, Right X=7749..7855", "Bottom flat + top raked 4.0 deg"],
        ["WALL_SIDES", "WL-01_WRt-01_Studs", "106x50 C-Stud", 14, 2265, "7 per side @ 600 c/c (avg height)", "Raked from Z=2672 (front) to Z=2427 (rear)"],
        ["ROOF", "Roof_FrontBoxedHeader", "106x106 Boxed", 1, 7710, "X=145..7855, Y=132..238", "Continuous front clerestory ring-header"],
        ["ROOF", "Roof_RearRimJoist", "106x50 C-Rim", 1, 7710, "X=145..7855, Y=3805..3855", "Rear eaves rim closure"],
        ["ROOF", "Roof_Joists_600cc", "106x50 C-Joist", 15, 3576, "2 verge + 13 @ 600 c/c, 4.0 deg slope", "True sloped length across Y=238..3805"],
        ["PARTITION", "WP-01_WashroomFront", "106x50 Stud/Track", 1, 2242, "X=269..2511, Y=2389..2531", "373 svc wall + 889 pocket cassette + 838 door"],
        ["PARTITION", "WP-02_WashroomRight", "106x50 Stud/Track", 1, 1324, "X=2369..2511, Y=2407..3731", "400 c/c studs + 505mm concealed cistern bay"],
        ["OPENING_SO", "D1_CentralFrenchDoor", "Structural Opening", 1, 2000, "W=2000 x H=2100 (Z=231..2331, X=3000..5000)", "PAS 24 low-threshold twin French doors"],
        ["OPENING_SO", "W1_FrontLeftWindow", "Structural Opening", 1, 1000, "W=1000 x H=1905 (Z=426..2331, X=1000..2000)", "Part B egress + Part K safety glass"],
        ["OPENING_SO", "W2_FrontRightWindow", "Structural Opening", 1, 1000, "W=1000 x H=1905 (Z=426..2331, X=6000..7000)", "Part B egress + Part K safety glass"],
        ["OPENING_SO", "C1_ClerestoryLeft", "Structural Opening", 1, 2000, "W=2000 x H=300 (Z=2439..2739, X=650..2650)", "Trickle vent in head"],
        ["OPENING_SO", "C2_ClerestoryCentre", "Structural Opening", 1, 2000, "W=2000 x H=300 (Z=2439..2739, X=3000..5000)", "Trickle vent in head"],
        ["OPENING_SO", "C3_ClerestoryRight", "Structural Opening", 1, 2000, "W=2000 x H=300 (Z=2439..2739, X=5350..7350)", "Trickle vent in head"],
        ["OPENING_SO", "ID1_WashroomPocketDoor", "Structural Opening", 1, 838, "W=838 x H=1981 (Z=231..2212, X=1531..2369)", "Part M4(1) pocket slider, 10mm undercut"],
    ]
    write_csv(
        out_dir / "LGSF_OPENINGS_AND_MEMBERS.csv",
        ["Zone", "Member_or_Opening_ID", "Section_Type", "Qty", "Nominal_Length_or_Width_mm", "Coordinates_mm", "Engineering_Notes"],
        rows,
    )


def main() -> None:
    p1 = DRAWINGS_ROOT / "01-planning"
    p2 = DRAWINGS_ROOT / "02-building-control"
    p3 = DRAWINGS_ROOT / "03-lgsf-manufacturer"
    build_pl_01(p1)
    build_pl_02(p1)
    build_pl_03(p1)
    build_pl_04(p1)
    build_bc_01(p2)
    build_bc_02(p2)
    build_bc_03(p2)
    build_bc_04(p2)
    build_st_01(p3)
    build_st_02(p3)
    build_st_03(p3)
    build_st_04(p3)
    print("Generated Packs 1-3 (12 A3 PDF sheets + 12 SVGs + 1 CSV).")


if __name__ == "__main__":
    main()
