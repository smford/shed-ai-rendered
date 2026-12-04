"""
UK Garden Outbuilding (8000 x 4000 x 3000 mm) — Parametric 3D BIM/CAD Build Script for IngeTrazo
==================================================================================================
Hobby Workshop & Home Gym, future-proofed for a UK Granny Annex conversion.

Execution environment:
    Run inside IngeTrazo's Python environment (via MCP `run_python` or IngeTrazo script console),
    where `scene`, `mesh`, `groups`, `layers`, `QVector3D`, `Mesh`, `Group`, `Layer`,
    `box`, `prism`, and `revolve` are provided in scope.
    Units: METRES, Z-up, origin (0, 0, 0) at front-left external building corner at ground level.
"""

import math


def build_outbuilding():
    # ==========================================================================
    # SHARED HELPERS & MASTER COORDINATE CONSTANTS (Metres)
    # ==========================================================================
    def ensure_layer(name):
        if not any(l.name == name for l in layers):
            layers.append(Layer(name))
        return name

    EXT_X0, EXT_X1 = 0.000, 8.000
    EXT_Y0, EXT_Y1 = 0.000, 4.000

    # Structural core footprint (aligns floor rim beam outer face with LGSF wall stud outer face)
    STR_X0, STR_X1 = 0.145, 7.855   # 7710 mm
    STR_Y0, STR_Y1 = 0.132, 3.855   # 3723 mm

    # Vertical elevation datum stack
    Z_GROUND  = 0.000
    Z_SCREW_T = 0.050
    Z_PEST_T  = 0.053
    Z_JOIST_T = 0.159
    Z_PIR_T   = 0.209
    Z_FFL     = 0.231

    # Wall & framing dimensions
    STUD_D  = 0.106   # 106 mm LGSF C-stud depth
    STUD_W  = 0.050   # 50 mm flange width
    TRACK_H = 0.050   # 50 mm U-track leg height
    OSB_T   = 0.018   # 18 mm internal OSB3 thickness
    SHEET_W = 1.220   # 1220 mm vertical OSB3 sheet width

    # Exact structural wall envelopes matching 7462 x 3475 mm = 25.93 m2 internal area
    FW_Y0, FW_Y1 = 0.132, 0.238   # Front studs (106 mm)
    RW_Y0, RW_Y1 = 3.749, 3.855   # Rear studs  (106 mm)
    LW_X0, LW_X1 = 0.145, 0.251   # Left studs  (106 mm)
    RT_X0, RT_X1 = 7.749, 7.855   # Right studs (106 mm)

    INT_X0, INT_X1 = 0.269, 7.731  # 7462 mm clear X
    INT_Y0, INT_Y1 = 0.256, 3.731  # 3475 mm clear Y

    # Continuous 4.0° roof plane dropping 280 mm over 4000 mm (slope = -0.070)
    ROOF_SLOPE = -0.280 / 4.000

    def z_roof_top(y):
        return 3.000 + ROOF_SLOPE * y

    def z_joist_top(y):
        return 2.845 + ROOF_SLOPE * y   # 155 mm below roof crest (120 mm core + 35 mm crowns)

    def z_joist_bot(y):
        return 2.739 + ROOF_SLOPE * y   # 106 mm below joist top

    def raked_x(x0, x1, y0, y1, z_b0, z_b1, z_t0, z_t1, name, color, layer):
        pts = [
            (x0, y0, z_b0),
            (x0, y1, z_b1),
            (x0, y1, z_t1),
            (x0, y0, z_t0),
        ]
        g = prism(pts, (x1 - x0, 0.0, 0.0), name=name, color=color)
        g.layer = layer
        return g

    def subtract_holes_2d(rects, holes):
        res = list(rects)
        for (hx0, hx1, hz0, hz1) in holes:
            nxt = []
            for (rx0, rx1, rz0, rz1) in res:
                if rx1 <= hx0 + 1e-6 or rx0 >= hx1 - 1e-6 or rz1 <= hz0 + 1e-6 or rz0 >= hz1 - 1e-6:
                    nxt.append((rx0, rx1, rz0, rz1))
                    continue
                if rx0 < hx0 - 1e-6:
                    nxt.append((rx0, hx0, rz0, rz1))
                if rx1 > hx1 + 1e-6:
                    nxt.append((hx1, rx1, rz0, rz1))
                mx0, mx1 = max(rx0, hx0), min(rx1, hx1)
                if mx1 - mx0 > 1e-6:
                    if rz0 < hz0 - 1e-6:
                        nxt.append((mx0, mx1, rz0, hz0))
                    if rz1 > hz1 + 1e-6:
                        nxt.append((mx0, mx1, hz1, rz1))
            res = nxt
        return res

    def vertical_sheet_spans(a0, a1, width=SHEET_W):
        spans = []
        cur = a0
        while cur < a1 - 1e-6:
            nxt = min(round(cur + width, 4), a1)
            spans.append((cur, nxt))
            cur = nxt
        return spans

    # ==========================================================================
    # BIM LAYERS (26 Layers)
    # ==========================================================================
    L_BOUND      = ensure_layer("01_Site_Boundaries")
    L_SCREW      = ensure_layer("02_Ground_Screws")
    L_PEST       = ensure_layer("03_Floor_Pest_Barrier")
    L_LGSF       = ensure_layer("04_Floor_LGSF_Frame")
    L_RW         = ensure_layer("05_Floor_Insulation_Rockwool")
    L_PIR        = ensure_layer("06_Floor_Insulation_PIR")
    L_SUB        = ensure_layer("07_Floor_Subfloor")
    L_WALL_LGSF  = ensure_layer("08_Wall_LGSF_Frame")
    L_WALL_RW    = ensure_layer("09_Wall_Insulation_Rockwool")
    L_ROOF_LGSF  = ensure_layer("10_Roof_LGSF_Joists")
    L_ROOF_RW    = ensure_layer("11_Roof_Insulation_Rockwool")
    L_GLAZ       = ensure_layer("12_Doors_Windows")
    L_EXT_OSB    = ensure_layer("13_Ext_OSB3_Sheathing")
    L_EXT_PIR    = ensure_layer("14_Ext_PIR_Insulation")
    L_BATTENS    = ensure_layer("15_Ext_Timber_Battens")
    L_CLAD_CEDAR = ensure_layer("16_Ext_Cladding_Cedar")
    L_CLAD_STEEL = ensure_layer("17_Ext_Cladding_Steel")
    L_ROOF_PAN   = ensure_layer("18_Roof_Kingspan_Panels")
    L_ROOF_TRIM  = ensure_layer("19_Roof_Fascia_Verge_Trims")
    L_GUTTER     = ensure_layer("20_Roof_Rear_Gutter")
    L_VCL        = ensure_layer("21_Int_VCL_Membrane")
    L_INT_OSB    = ensure_layer("22_Int_OSB3_Wall_Sheets")
    L_SKIRT      = ensure_layer("23_Int_Skirting")
    L_PART_LGSF  = ensure_layer("24_Bathroom_Partition_LGSF")
    L_PART_OSB   = ensure_layer("25_Bathroom_Partition_OSB")
    L_POCKET     = ensure_layer("26_Bathroom_Pocket_Door")

    # ==========================================================================
    # PHASE 1: SITE BOUNDARIES, GROUND SCREWS & FLOOR ASSEMBLY
    # ==========================================================================
    c_bound = (0.88, 0.20, 0.18, 1.0)
    bw, bh = 0.020, 0.003
    for name, pos, sz in [
        ("Boundary_Left_X-1000", (-1.000 - bw/2, 0.000, 0.000), (bw, 5.000 + bw/2, bh)),
        ("Boundary_Right_X9000", (9.000 - bw/2, 0.000, 0.000), (bw, 5.000 + bw/2, bh)),
        ("Boundary_Rear_Y5000",  (-1.000 - bw/2, 5.000 - bw/2, 0.000), (10.000 + bw, bw, bh)),
    ]:
        g = box(pos, sz, name=name, color=c_bound)
        g.layer = L_BOUND

    m_edges = Mesh()
    m_edges.add_edge(QVector3D(-1.0, 0.0, 0.0), QVector3D(-1.0, 5.0, 0.0))
    m_edges.add_edge(QVector3D(9.0, 0.0, 0.0), QVector3D(9.0, 5.0, 0.0))
    m_edges.add_edge(QVector3D(-1.0, 5.0, 0.0), QVector3D(9.0, 5.0, 0.0))
    g_bedges = Group(m_edges, name="Boundary_Reference_Edges")
    g_bedges.layer = L_BOUND
    groups.append(g_bedges)

    screw_xs = [0.150, 2.075, 4.000, 5.925, 7.850]
    screw_ys = [0.150, 2.000, 3.850]
    c_screw = (0.64, 0.67, 0.71, 1.0)
    screw_profile = [(0.038, 0.000), (0.038, 0.040), (0.070, 0.040), (0.070, 0.050)]
    for ix, sx in enumerate(screw_xs, start=1):
        for iy, sy in enumerate(screw_ys, start=1):
            gs = revolve(screw_profile, name=f"GroundScrew_X{ix}_Y{iy}", color=c_screw, segments=24)
            dv = QVector3D(sx, sy, 0.0)
            for v in list(gs.mesh.vertices):
                gs.mesh.move_vertex(v, dv)
            gs.layer = L_SCREW

    g_pest = box((EXT_X0, EXT_Y0, Z_SCREW_T), (EXT_X1 - EXT_X0, EXT_Y1 - EXT_Y0, Z_PEST_T - Z_SCREW_T),
                 name="Pest_Barrier_Sheet_3mm", color=(0.11, 0.11, 0.12, 1.0))
    g_pest.layer = L_PEST

    c_lgsf = (0.75, 0.78, 0.82, 1.0)
    jw, jh = 0.050, Z_JOIST_T - Z_PEST_T
    inner_y0, inner_y1 = STR_Y0 + jw, STR_Y1 - jw
    inner_len_y = inner_y1 - inner_y0

    for name, pos, sz in [
        ("Floor_RimBeam_Front", (STR_X0, STR_Y0, Z_PEST_T), (STR_X1 - STR_X0, jw, jh)),
        ("Floor_RimBeam_Rear",  (STR_X0, STR_Y1 - jw, Z_PEST_T), (STR_X1 - STR_X0, jw, jh)),
        ("Floor_RimBeam_Left",  (STR_X0, inner_y0, Z_PEST_T), (jw, inner_len_y, jh)),
        ("Floor_RimBeam_Right", (STR_X1 - jw, inner_y0, Z_PEST_T), (jw, inner_len_y, jh)),
    ]:
        g = box(pos, sz, name=name, color=c_lgsf)
        g.layer = L_LGSF

    joist_centres = [round(4.000 + 0.400 * m, 4) for m in range(-9, 10)]
    for idx, xc in enumerate(joist_centres, start=1):
        gj = box((xc - jw/2, inner_y0, Z_PEST_T), (jw, inner_len_y, jh),
                 name=f"Floor_Joist_{idx:02d}_X{int(round(xc*1000))}", color=c_lgsf)
        gj.layer = L_LGSF

    mid_y0, mid_y1 = 2.000 - jw/2, 2.000 + jw/2
    member_x_edges = [(STR_X0, STR_X0 + jw)] + [(xc - jw/2, xc + jw/2) for xc in joist_centres] + [(STR_X1 - jw, STR_X1)]
    bays_x = [(member_x_edges[i][1], member_x_edges[i+1][0]) for i in range(len(member_x_edges) - 1)]
    c_rw = (0.71, 0.64, 0.43, 1.0)
    for b_idx, (bx0, bx1) in enumerate(bays_x, start=1):
        gb = box((bx0, mid_y0, Z_PEST_T), (bx1 - bx0, jw, jh), name=f"Floor_MidBridging_{b_idx:02d}", color=c_lgsf)
        gb.layer = L_LGSF
        g_rwf = box((bx0, inner_y0, Z_PEST_T), (bx1 - bx0, mid_y0 - inner_y0, 0.100),
                    name=f"Floor_Rockwool_Front_{b_idx:02d}", color=c_rw)
        g_rwf.layer = L_RW
        g_rwr = box((bx0, mid_y1, Z_PEST_T), (bx1 - bx0, inner_y1 - mid_y1, 0.100),
                    name=f"Floor_Rockwool_Rear_{b_idx:02d}", color=c_rw)
        g_rwr.layer = L_RW

    def lay_staggered_boards(z0, dz, bw_s, bd_s, prefix, color, layer):
        row = 0
        y_cur = STR_Y0
        while y_cur < STR_Y1 - 1e-6:
            y_next = min(y_cur + bd_s, STR_Y1)
            x_offset = (bw_s / 2.0) if (row % 2 == 1) else 0.0
            x_cur, col = STR_X0, 0
            while x_cur < STR_X1 - 1e-6:
                step = (bw_s - x_offset) if (col == 0 and x_offset > 0) else bw_s
                x_next = min(x_cur + step, STR_X1)
                g = box((x_cur, y_cur, z0), (x_next - x_cur, y_next - y_cur, dz),
                        name=f"{prefix}_R{row+1}_C{col+1}", color=color)
                g.layer = layer
                x_cur = x_next
                col += 1
            y_cur = y_next
            row += 1

    lay_staggered_boards(Z_JOIST_T, 0.050, 2.400, 1.200, "Floor_PIR", (0.92, 0.85, 0.58, 1.0), L_PIR)
    lay_staggered_boards(Z_PIR_T,   0.022, 2.400, 0.600, "Subfloor_EggerProtect", (0.66, 0.74, 0.64, 1.0), L_SUB)

    # ==========================================================================
    # PHASE 2: EXTERNAL LGSF WALL FRAMING & SLOPED ROOF JOISTS + 100mm ROCKWOOL
    # ==========================================================================
    c_stud  = (0.74, 0.78, 0.82, 1.0)
    c_boxed = (0.56, 0.62, 0.68, 1.0)
    c_rw_r  = (0.68, 0.61, 0.40, 1.0)

    Z_BTR_T   = Z_FFL + TRACK_H
    Z_LHEAD   = 2.331
    Z_WSILL   = 0.426
    Z_WSILL_B = Z_WSILL - TRACK_H

    # Front wall bottom tracks (cut cleanly at central door opening X=3.0..5.0)
    for name, x0, x1 in [("Wall_Front_BotTrack_L", LW_X0, 3.000), ("Wall_Front_BotTrack_R", 5.000, RT_X1)]:
        g = box((x0, FW_Y0, Z_FFL), (x1 - x0, STUD_D, TRACK_H), name=name, color=c_stud)
        g.layer = L_WALL_LGSF

    zf_b0, zf_b1 = z_joist_bot(FW_Y0), z_joist_bot(FW_Y1)
    for x0, x1, name, is_king in [
        (0.145, 0.195, "Wall_Front_CornerStud_L1", False),
        (0.201, 0.251, "Wall_Front_CornerStud_L2", False),
        (0.550, 0.650, "Wall_Front_KingPost_ClerL_L", True),
        (2.650, 2.750, "Wall_Front_KingPost_ClerL_R", True),
        (2.900, 3.000, "Wall_Front_KingPost_Door_L", True),
        (5.000, 5.100, "Wall_Front_KingPost_Door_R", True),
        (5.250, 5.350, "Wall_Front_KingPost_ClerR_L", True),
        (7.350, 7.450, "Wall_Front_KingPost_ClerR_R", True),
        (7.749, 7.799, "Wall_Front_CornerStud_R1", False),
        (7.805, 7.855, "Wall_Front_CornerStud_R2", False),
    ]:
        raked_x(x0, x1, FW_Y0, FW_Y1, Z_BTR_T, Z_BTR_T, zf_b0, zf_b1,
                name, c_boxed if is_king else c_stud, L_WALL_LGSF)

    for x0, x1, name, is_king in [
        (0.900, 1.000, "Wall_Front_KingPost_WinL_L", True),
        (2.000, 2.100, "Wall_Front_KingPost_WinL_R", True),
        (2.325, 2.375, "Wall_Front_Stud_WinL_Infill", False),
        (5.625, 5.675, "Wall_Front_Stud_WinR_Infill", False),
        (5.900, 6.000, "Wall_Front_KingPost_WinR_L", True),
        (7.000, 7.100, "Wall_Front_KingPost_WinR_R", True),
    ]:
        g = box((x0, FW_Y0, Z_BTR_T), (x1 - x0, STUD_D, Z_LHEAD - Z_BTR_T),
                name=name, color=c_boxed if is_king else c_stud)
        g.layer = L_WALL_LGSF

    for side, wx0, wx1 in [("L", 1.000, 2.000), ("R", 6.000, 7.000)]:
        gs = box((wx0, FW_Y0, Z_WSILL_B), (wx1 - wx0, STUD_D, TRACK_H), name=f"Wall_Front_Win{side}_SillTrack", color=c_stud)
        gs.layer = L_WALL_LGSF
        cx = (wx0 + wx1) / 2.0
        gc = box((cx - STUD_W/2, FW_Y0, Z_BTR_T), (STUD_W, STUD_D, Z_WSILL_B - Z_BTR_T), name=f"Wall_Front_Win{side}_Cripple", color=c_stud)
        gc.layer = L_WALL_LGSF

    for name, hx0, hx1 in [
        ("Wall_Front_BoxedHeader_Transom_L", 0.650, 2.650),
        ("Wall_Front_BoxedHeader_Transom_C", 3.000, 5.000),
        ("Wall_Front_BoxedHeader_Transom_R", 5.350, 7.350),
    ]:
        gh = box((hx0, FW_Y0, Z_LHEAD), (hx1 - hx0, STUD_D, STUD_D), name=name, color=c_boxed)
        gh.layer = L_WALL_LGSF

    fw_rw_y0, fw_rw_y1 = FW_Y0 + 0.003, FW_Y1 - 0.003
    zf_rw0, zf_rw1 = z_joist_bot(fw_rw_y0), z_joist_bot(fw_rw_y1)
    for idx, (rx0, rx1) in enumerate([(0.251, 0.550), (2.750, 2.900), (5.100, 5.250), (7.450, 7.749)], start=1):
        raked_x(rx0, rx1, fw_rw_y0, fw_rw_y1, Z_BTR_T, Z_BTR_T, zf_rw0, zf_rw1,
                f"Wall_Front_Rockwool_Pier_{idx}", c_rw, L_WALL_RW)
    for idx, (rx0, rx1) in enumerate([
        (0.650, 0.900), (2.100, 2.325), (2.375, 2.650),
        (5.350, 5.625), (5.675, 5.900), (7.100, 7.350),
    ], start=1):
        g = box((rx0, fw_rw_y0, Z_BTR_T), (rx1 - rx0, 0.100, Z_LHEAD - Z_BTR_T),
                name=f"Wall_Front_Rockwool_Panel_{idx}", color=c_rw)
        g.layer = L_WALL_RW
    for idx, (rx0, rx1) in enumerate([
        (1.000, 1.475), (1.525, 2.000), (6.000, 6.475), (6.525, 7.000),
    ], start=1):
        g = box((rx0, fw_rw_y0, Z_BTR_T), (rx1 - rx0, 0.100, Z_WSILL_B - Z_BTR_T),
                name=f"Wall_Front_Rockwool_Sill_{idx}", color=c_rw)
        g.layer = L_WALL_RW

    # Rear wall (@ 600mm c/c inline with roof joists)
    zr_b0, zr_b1 = z_joist_bot(RW_Y0), z_joist_bot(RW_Y1)
    zr_tr0, zr_tr1 = zr_b0 - TRACK_H, zr_b1 - TRACK_H
    g = box((LW_X0, RW_Y0, Z_FFL), (RT_X1 - LW_X0, STUD_D, TRACK_H), name="Wall_Rear_BotTrack", color=c_stud)
    g.layer = L_WALL_LGSF
    raked_x(LW_X0, RT_X1, RW_Y0, RW_Y1, zr_tr0, zr_tr1, zr_b0, zr_b1, "Wall_Rear_TopTrack", c_stud, L_WALL_LGSF)

    rear_stud_centres = [round(4.000 + 0.600 * m, 4) for m in range(-6, 7)]
    rear_stud_intervals = (
        [(0.145, 0.195), (0.201, 0.251)]
        + [(xc - STUD_W/2, xc + STUD_W/2) for xc in rear_stud_centres]
        + [(7.749, 7.799), (7.805, 7.855)]
    )
    for idx, (sx0, sx1) in enumerate(rear_stud_intervals, start=1):
        raked_x(sx0, sx1, RW_Y0, RW_Y1, Z_BTR_T, Z_BTR_T, zr_tr0, zr_tr1,
                f"Wall_Rear_Stud_{idx:02d}", c_stud, L_WALL_LGSF)

    rw_rw_y0, rw_rw_y1 = RW_Y0 + 0.003, RW_Y1 - 0.003
    zr_rw0, zr_rw1 = z_joist_bot(rw_rw_y0) - TRACK_H, z_joist_bot(rw_rw_y1) - TRACK_H
    for i in range(len(rear_stud_intervals) - 1):
        bx0, bx1 = rear_stud_intervals[i][1], rear_stud_intervals[i+1][0]
        if bx1 - bx0 > 0.020:
            raked_x(bx0, bx1, rw_rw_y0, rw_rw_y1, Z_BTR_T, Z_BTR_T, zr_rw0, zr_rw1,
                    f"Wall_Rear_Rockwool_{i+1:02d}", c_rw, L_WALL_RW)

    # Left & Right raked walls (@ 600mm c/c)
    side_stud_centres = [0.800, 1.400, 2.000, 2.600, 3.200]
    side_stud_intervals = (
        [(FW_Y1, FW_Y1 + STUD_W)]
        + [(yc - STUD_W/2, yc + STUD_W/2) for yc in side_stud_centres]
        + [(RW_Y0 - STUD_W, RW_Y0)]
    )
    for side_name, wx0, wx1 in [("Left", LW_X0, LW_X1), ("Right", RT_X0, RT_X1)]:
        gb = box((wx0, FW_Y1, Z_FFL), (STUD_D, RW_Y0 - FW_Y1, TRACK_H),
                 name=f"Wall_{side_name}_BotTrack", color=c_stud)
        gb.layer = L_WALL_LGSF
        zt0, zt1 = z_joist_bot(FW_Y1), z_joist_bot(RW_Y0)
        raked_x(wx0, wx1, FW_Y1, RW_Y0, zt0 - TRACK_H, zt1 - TRACK_H, zt0, zt1,
                f"Wall_{side_name}_TopTrack_Raked", c_stud, L_WALL_LGSF)
        for idx, (sy0, sy1) in enumerate(side_stud_intervals, start=1):
            raked_x(wx0, wx1, sy0, sy1, Z_BTR_T, Z_BTR_T,
                    z_joist_bot(sy0) - TRACK_H, z_joist_bot(sy1) - TRACK_H,
                    f"Wall_{side_name}_Stud_{idx:02d}", c_stud, L_WALL_LGSF)
        rwx0, rwx1 = wx0 + 0.003, wx1 - 0.003
        for i in range(len(side_stud_intervals) - 1):
            by0, by1 = side_stud_intervals[i][1], side_stud_intervals[i+1][0]
            raked_x(rwx0, rwx1, by0, by1, Z_BTR_T, Z_BTR_T,
                    z_joist_bot(by0) - TRACK_H, z_joist_bot(by1) - TRACK_H,
                    f"Wall_{side_name}_Rockwool_{i+1:02d}", c_rw, L_WALL_RW)

    # Sloped roof joists @ 600mm c/c + boxed front roof ring-header + rear rim joist + 100mm Rockwool
    raked_x(LW_X0, RT_X1, FW_Y0, FW_Y1,
            z_joist_bot(FW_Y0), z_joist_bot(FW_Y1),
            z_joist_top(FW_Y0), z_joist_top(FW_Y1),
            "Roof_BoxedHeader_Front_ClerestorySpan", c_boxed, L_ROOF_LGSF)

    R_RIM_Y0, R_RIM_Y1 = RW_Y1 - STUD_W, RW_Y1
    raked_x(LW_X0, RT_X1, R_RIM_Y0, R_RIM_Y1,
            z_joist_bot(R_RIM_Y0), z_joist_bot(R_RIM_Y1),
            z_joist_top(R_RIM_Y0), z_joist_top(R_RIM_Y1),
            "Roof_RimJoist_Rear", c_stud, L_ROOF_LGSF)

    roof_joist_intervals = (
        [(LW_X0, LW_X0 + STUD_W)]
        + [(xc - STUD_W/2, xc + STUD_W/2) for xc in rear_stud_centres]
        + [(RT_X1 - STUD_W, RT_X1)]
    )
    rj_y0, rj_y1 = FW_Y1, R_RIM_Y0
    zb_r0, zb_r1 = z_joist_bot(rj_y0), z_joist_bot(rj_y1)
    zt_r0, zt_r1 = z_joist_top(rj_y0), z_joist_top(rj_y1)
    for idx, (jx0, jx1) in enumerate(roof_joist_intervals, start=1):
        raked_x(jx0, jx1, rj_y0, rj_y1, zb_r0, zb_r1, zt_r0, zt_r1,
                f"Roof_Joist_{idx:02d}_X{int(round((jx0+jx1)*500))}", c_stud, L_ROOF_LGSF)
    for i in range(len(roof_joist_intervals) - 1):
        bx0, bx1 = roof_joist_intervals[i][1], roof_joist_intervals[i+1][0]
        raked_x(bx0, bx1, rj_y0, rj_y1, zb_r0 + 0.003, zb_r1 + 0.003,
                zt_r0 - 0.003, zt_r1 - 0.003, f"Roof_Rockwool_Bay_{i+1:02d}", c_rw_r, L_ROOF_RW)

    # ==========================================================================
    # PHASE 3: FRONT ELEVATION DOORS & WINDOWS (MAIN + CLERESTORY)
    # ==========================================================================
    c_anth  = (0.169, 0.180, 0.200, 1.0)
    c_vent  = (0.120, 0.128, 0.142, 1.0)
    c_steel = (0.80, 0.82, 0.85, 1.0)
    c_glass_rgb = (0.52, 0.68, 0.78)

    def add_glass(pos, size, name):
        g = box(pos, size, name=name, color=(c_glass_rgb[0], c_glass_rgb[1], c_glass_rgb[2], 1.0))
        g.material = {"color": c_glass_rgb, "opacity": 0.35}
        g.layer = L_GLAZ
        return g

    def add_glaz_part(pos, size, name, color=c_anth):
        g = box(pos, size, name=name, color=color)
        g.layer = L_GLAZ
        return g

    FR_Y0, FR_D = 0.070, 0.070
    GL_Y0, GL_D = 0.094, 0.028

    def add_reveal_liner(x0, x1, z0, z1, prefix, include_bottom=False):
        t = 0.004
        add_glaz_part((x0, 0.000, z0), (t, FR_Y0, z1 - z0), f"{prefix}_Reveal_L")
        add_glaz_part((x1 - t, 0.000, z0), (t, FR_Y0, z1 - z0), f"{prefix}_Reveal_R")
        add_glaz_part((x0, 0.000, z1 - t), (x1 - x0, FR_Y0, t), f"{prefix}_Reveal_Head")
        if include_bottom:
            add_glaz_part((x0 - 0.015, -0.020, z0 - 0.018), ((x1 - x0) + 0.030, 0.165, 0.018), f"{prefix}_DripCill")

    # Central Entrance Door (2000 x 2100mm)
    DX0, DX1, DZ0, DZ1 = 3.000, 5.000, 0.231, 2.331
    fw, th = 0.055, 0.022
    add_glaz_part((DX0, FR_Y0, DZ0), (DX1 - DX0, 0.095, th), "Door_Threshold", (0.55, 0.58, 0.62, 1.0))
    add_glaz_part((DX0, FR_Y0, DZ0 + th), (fw, FR_D, (DZ1 - DZ0) - th), "Door_Frame_L")
    add_glaz_part((DX1 - fw, FR_Y0, DZ0 + th), (fw, FR_D, (DZ1 - DZ0) - th), "Door_Frame_R")
    add_glaz_part((DX0 + fw, FR_Y0, DZ1 - fw), (DX1 - DX0 - 2*fw, FR_D, fw), "Door_Frame_Head")
    add_reveal_liner(DX0, DX1, DZ0, DZ1, "Door", include_bottom=False)
    add_glaz_part((3.200, FR_Y0 - 0.014, DZ1 - 0.044), (0.600, 0.014, 0.026), "Door_TrickleVent_L", c_vent)
    add_glaz_part((4.200, FR_Y0 - 0.014, DZ1 - 0.044), (0.600, 0.014, 0.026), "Door_TrickleVent_R", c_vent)

    leaf_z0, leaf_z1 = DZ0 + th + 0.004, DZ1 - fw - 0.004
    leaf_h, st_w, br_h = leaf_z1 - leaf_z0, 0.070, 0.110
    sash_y0, sash_d = FR_Y0 + 0.006, FR_D - 0.012
    for side, lx0, lx1 in [("L", DX0 + fw + 0.003, 3.997), ("R", 4.003, DX1 - fw - 0.003)]:
        lw = lx1 - lx0
        add_glaz_part((lx0, sash_y0, leaf_z0), (st_w, sash_d, leaf_h), f"Door_Leaf{side}_StileL")
        add_glaz_part((lx1 - st_w, sash_y0, leaf_z0), (st_w, sash_d, leaf_h), f"Door_Leaf{side}_StileR")
        add_glaz_part((lx0 + st_w, sash_y0, leaf_z0), (lw - 2*st_w, sash_d, br_h), f"Door_Leaf{side}_BotRail")
        add_glaz_part((lx0 + st_w, sash_y0, leaf_z1 - st_w), (lw - 2*st_w, sash_d, st_w), f"Door_Leaf{side}_TopRail")
        add_glass((lx0 + st_w, GL_Y0, leaf_z0 + br_h), (lw - 2*st_w, GL_D, leaf_h - br_h - st_w), f"Door_Leaf{side}_Glass")

    add_glaz_part((4.022, sash_y0 - 0.008, 1.130), (0.032, 0.008, 0.180), "Door_Handle_Backplate_Ext", c_steel)
    add_glaz_part((4.032, sash_y0 - 0.055, 1.210), (0.016, 0.047, 0.016), "Door_Handle_Spindle_Ext", c_steel)
    add_glaz_part((4.032, sash_y0 - 0.058, 1.210), (0.125, 0.014, 0.018), "Door_Handle_Lever_Ext", c_steel)
    add_glaz_part((4.022, sash_y0 + sash_d, 1.130), (0.032, 0.008, 0.180), "Door_Handle_Backplate_Int", c_steel)
    add_glaz_part((4.032, sash_y0 + sash_d + 0.008, 1.210), (0.016, 0.047, 0.016), "Door_Handle_Spindle_Int", c_steel)
    add_glaz_part((4.032, sash_y0 + sash_d + 0.044, 1.210), (0.125, 0.014, 0.018), "Door_Handle_Lever_Int", c_steel)

    # Two Symmetrical Front Windows (1000 x 1905mm, Z=426..2331)
    WZ0, WZ1, w_fw, w_sw = 0.426, 2.331, 0.052, 0.045
    for side, wx0, wx1 in [("Left", 1.000, 2.000), ("Right", 6.000, 7.000)]:
        ww, wh = wx1 - wx0, WZ1 - WZ0
        add_glaz_part((wx0, FR_Y0, WZ0), (w_fw, FR_D, wh), f"Win_{side}_Frame_L")
        add_glaz_part((wx1 - w_fw, FR_Y0, WZ0), (w_fw, FR_D, wh), f"Win_{side}_Frame_R")
        add_glaz_part((wx0 + w_fw, FR_Y0, WZ0), (ww - 2*w_fw, FR_D, w_fw), f"Win_{side}_Frame_Bot")
        add_glaz_part((wx0 + w_fw, FR_Y0, WZ1 - w_fw), (ww - 2*w_fw, FR_D, w_fw), f"Win_{side}_Frame_Top")
        sx0, sx1 = wx0 + w_fw + 0.003, wx1 - w_fw - 0.003
        sz0, sz1 = WZ0 + w_fw + 0.003, WZ1 - w_fw - 0.003
        add_glaz_part((sx0, sash_y0, sz0), (w_sw, sash_d, sz1 - sz0), f"Win_{side}_Sash_L")
        add_glaz_part((sx1 - w_sw, sash_y0, sz0), (w_sw, sash_d, sz1 - sz0), f"Win_{side}_Sash_R")
        add_glaz_part((sx0 + w_sw, sash_y0, sz0), (sx1 - sx0 - 2*w_sw, sash_d, w_sw), f"Win_{side}_Sash_Bot")
        add_glaz_part((sx0 + w_sw, sash_y0, sz1 - w_sw), (sx1 - sx0 - 2*w_sw, sash_d, w_sw), f"Win_{side}_Sash_Top")
        add_glass((sx0 + w_sw, GL_Y0, sz0 + w_sw), (sx1 - sx0 - 2*w_sw, GL_D, sz1 - sz0 - 2*w_sw), f"Win_{side}_Glass_PartK")
        add_glaz_part(((wx0 + wx1)/2 - 0.250, FR_Y0 - 0.014, WZ1 - 0.042), (0.500, 0.014, 0.024), f"Win_{side}_TrickleVent", c_vent)
        add_reveal_liner(wx0, wx1, WZ0, WZ1, f"Win_{side}", include_bottom=True)

    # Three Clerestory Windows (2000 x 300mm, Z=2439..2739)
    CZ0, CZ1, CL_Y0, CL_D, CL_GL_Y0, cl_fw = 2.439, 2.739, 0.070, 0.062, 0.088, 0.045
    for cname, cx0, cx1 in [("Left", 0.650, 2.650), ("Centre", 3.000, 5.000), ("Right", 5.350, 7.350)]:
        cw, ch = cx1 - cx0, CZ1 - CZ0
        add_glaz_part((cx0, CL_Y0, CZ0), (cl_fw, CL_D, ch), f"Cler_{cname}_Frame_L")
        add_glaz_part((cx1 - cl_fw, CL_Y0, CZ0), (cl_fw, CL_D, ch), f"Cler_{cname}_Frame_R")
        add_glaz_part((cx0 + cl_fw, CL_Y0, CZ0), (cw - 2*cl_fw, CL_D, cl_fw), f"Cler_{cname}_Frame_Bot")
        add_glaz_part((cx0 + cl_fw, CL_Y0, CZ1 - cl_fw), (cw - 2*cl_fw, CL_D, cl_fw), f"Cler_{cname}_Frame_Top")
        add_glass((cx0 + cl_fw, CL_GL_Y0, CZ0 + cl_fw), (cw - 2*cl_fw, GL_D, ch - 2*cl_fw), f"Cler_{cname}_Glass")
        add_glaz_part(((cx0 + cx1)/2 - 0.300, CL_Y0 - 0.014, CZ1 - 0.036), (0.600, 0.014, 0.022), f"Cler_{cname}_TrickleVent", c_vent)
        add_glaz_part((cx0 - 0.010, -0.015, CZ0 - 0.014), (cw + 0.020, 0.150, 0.014), f"Cler_{cname}_DripCill")
        add_reveal_liner(cx0, cx1, CZ0, CZ1, f"Cler_{cname}", include_bottom=False)

    # ==========================================================================
    # PHASE 4: EXTERNAL OSB3, 50mm PIR, 2x25mm COUNTER-BATTENS & CLADDING
    # ==========================================================================
    FRONT_OPENINGS = [
        (1.000, 2.000, 0.426, 2.331),
        (3.000, 5.000, 0.231, 2.331),
        (6.000, 7.000, 0.426, 2.331),
        (0.650, 2.650, 2.439, 2.739),
        (3.000, 5.000, 2.439, 2.739),
        (5.350, 7.350, 2.439, 2.739),
    ]
    Z_EXT_BOT = Z_PEST_T
    c_osb_ext = (0.76, 0.62, 0.40, 1.0)
    c_pir_ext = (0.93, 0.87, 0.60, 1.0)
    c_batten  = (0.80, 0.67, 0.46, 1.0)
    c_cedar_base = (0.651, 0.431, 0.220)

    def build_front_layer(x0, x1, y0, y1, z_bot, prefix, color, layer):
        z_top = z_joist_top((y0 + y1) / 2.0)
        for i, (px0, px1, pz0, pz1) in enumerate(subtract_holes_2d([(x0, x1, z_bot, z_top)], FRONT_OPENINGS), start=1):
            g = box((px0, y0, pz0), (px1 - px0, y1 - y0, pz1 - pz0), name=f"{prefix}_{i:02d}", color=color)
            g.layer = layer

    # 12mm External OSB3
    build_front_layer(0.133, 7.867, 0.120, 0.132, Z_EXT_BOT, "ExtOSB_Front", c_osb_ext, L_EXT_OSB)
    raked_x(0.133, 7.867, 3.855, 3.867, Z_EXT_BOT, Z_EXT_BOT, z_joist_top(3.855), z_joist_top(3.867), "ExtOSB_Rear", c_osb_ext, L_EXT_OSB)
    raked_x(0.133, 0.145, 0.132, 3.855, Z_EXT_BOT, Z_EXT_BOT, z_joist_top(0.132), z_joist_top(3.855), "ExtOSB_Left", c_osb_ext, L_EXT_OSB)
    raked_x(7.855, 7.867, 0.132, 3.855, Z_EXT_BOT, Z_EXT_BOT, z_joist_top(0.132), z_joist_top(3.855), "ExtOSB_Right", c_osb_ext, L_EXT_OSB)

    # 50mm Continuous PIR
    build_front_layer(0.083, 7.917, 0.070, 0.120, Z_EXT_BOT, "ExtPIR_Front", c_pir_ext, L_EXT_PIR)
    raked_x(0.083, 7.917, 3.867, 3.917, Z_EXT_BOT, Z_EXT_BOT, z_joist_top(3.867), z_joist_top(3.917), "ExtPIR_Rear", c_pir_ext, L_EXT_PIR)
    raked_x(0.083, 0.133, 0.120, 3.867, Z_EXT_BOT, Z_EXT_BOT, z_joist_top(0.120), z_joist_top(3.867), "ExtPIR_Left", c_pir_ext, L_EXT_PIR)
    raked_x(7.867, 7.917, 0.120, 3.867, Z_EXT_BOT, Z_EXT_BOT, z_joist_top(0.120), z_joist_top(3.867), "ExtPIR_Right", c_pir_ext, L_EXT_PIR)

    # 2x 25x50mm Counter-Directional Timber Battens
    bw_b, bt_b = 0.050, 0.025
    front_vb_xs = sorted([0.110, 0.625, 0.975, 1.500, 2.025, 2.675, 2.975, 4.000,
                          5.025, 5.325, 5.975, 6.500, 7.025, 7.375, 7.890])
    z_fvb_top = z_joist_top(0.0575)
    for idx, xc in enumerate(front_vb_xs, start=1):
        for si, (px0, px1, pz0, pz1) in enumerate(subtract_holes_2d([(xc - bw_b/2, xc + bw_b/2, Z_EXT_BOT, z_fvb_top)], FRONT_OPENINGS), start=1):
            g = box((px0, 0.045, pz0), (px1 - px0, bt_b, pz1 - pz0), name=f"BattenV_Front_{idx:02d}_{si}", color=c_batten)
            g.layer = L_BATTENS

    z_rvb_top = z_joist_top(3.930)
    for idx, xc in enumerate([0.108] + rear_stud_centres + [7.892], start=1):
        g = box((xc - bw_b/2, 3.917, Z_EXT_BOT), (bw_b, bt_b, z_rvb_top - Z_EXT_BOT), name=f"BattenV_Rear_{idx:02d}", color=c_batten)
        g.layer = L_BATTENS

    for sname, bx0 in [("Left", 0.058), ("Right", 7.917)]:
        for idx, yc in enumerate([0.100, 0.800, 1.400, 2.000, 2.600, 3.200, 3.880], start=1):
            y0, y1 = yc - bw_b/2, yc + bw_b/2
            raked_x(bx0, bx0 + bt_b, y0, y1, Z_EXT_BOT, Z_EXT_BOT, z_joist_top(y0), z_joist_top(y1),
                    f"BattenV_{sname}_{idx:02d}", c_batten, L_BATTENS)

    for idx, zc in enumerate([0.078, 0.400, 1.000, 1.600, 2.200, 2.385, 2.785], start=1):
        for si, (px0, px1, pz0, pz1) in enumerate(subtract_holes_2d([(0.033, 7.967, zc - bw_b/2, zc + bw_b/2)], FRONT_OPENINGS), start=1):
            g = box((px0, 0.020, pz0), (px1 - px0, bt_b, pz1 - pz0), name=f"BattenH_Front_{idx}_{si}", color=c_batten)
            g.layer = L_BATTENS

    for idx, zc in enumerate([0.078, 0.600, 1.200, 1.800, 2.400, 2.535], start=1):
        g = box((0.033, 3.942, zc - bw_b/2), (7.934, bt_b, bw_b), name=f"BattenH_Rear_{idx}", color=c_batten)
        g.layer = L_BATTENS

    for sname, bx0 in [("Left", 0.033), ("Right", 7.942)]:
        for idx, zc in enumerate([0.078, 0.600, 1.200, 1.800, 2.400], start=1):
            g = box((bx0, 0.045, zc - bw_b/2), (bt_b, 3.897, bw_b), name=f"BattenH_{sname}_{idx}", color=c_batten)
            g.layer = L_BATTENS
        raked_x(bx0, bx0 + bt_b, 0.045, 3.942,
                z_joist_top(0.045) - bw_b, z_joist_top(3.942) - bw_b,
                z_joist_top(0.045), z_joist_top(3.942),
                f"BattenH_{sname}_TopRaked", c_batten, L_BATTENS)

    # Front Cladding: 20mm Vertical Western Red Cedar (#A66E38)
    board_w = 0.125
    z_cedar_top = z_joist_top(0.010)
    tone_offsets = [-0.030, 0.015, -0.010, 0.025, 0.000, -0.020, 0.010]
    for bi in range(64):
        bx0, bx1 = round(bi * board_w, 4), round(min((bi + 1) * board_w, 8.000), 4)
        dt = tone_offsets[bi % len(tone_offsets)]
        col = (max(0.0, min(1.0, c_cedar_base[0] + dt)),
               max(0.0, min(1.0, c_cedar_base[1] + dt * 0.7)),
               max(0.0, min(1.0, c_cedar_base[2] + dt * 0.4)), 1.0)
        for si, (px0, px1, pz0, pz1) in enumerate(subtract_holes_2d([(bx0, bx1, Z_EXT_BOT, z_cedar_top)], FRONT_OPENINGS), start=1):
            g = box((px0, 0.000, pz0), (px1 - px0, 0.020, pz1 - pz0), name=f"Cedar_Board_{bi+1:02d}_{si}", color=col)
            g.layer = L_CLAD_CEDAR

    # Left, Right & Rear Cladding: 33mm Anthracite Grey Trapezoidal Steel (#2B2E33)
    raked_x(0.018, 0.033, 0.020, 4.000, Z_EXT_BOT, Z_EXT_BOT, z_joist_top(0.020), z_joist_top(4.000), "SteelClad_Left_Pan", c_anth, L_CLAD_STEEL)
    raked_x(7.967, 7.982, 0.020, 4.000, Z_EXT_BOT, Z_EXT_BOT, z_joist_top(0.020), z_joist_top(4.000), "SteelClad_Right_Pan", c_anth, L_CLAD_STEEL)
    rib_pitch, rib_w = 0.200, 0.075
    y_rib, r_idx = 0.120, 1
    while y_rib < 3.960:
        ry0, ry1 = y_rib - rib_w/2, y_rib + rib_w/2
        raked_x(0.000, 0.018, ry0, ry1, Z_EXT_BOT, Z_EXT_BOT, z_joist_top(ry0), z_joist_top(ry1), f"SteelClad_Left_Rib_{r_idx:02d}", c_anth, L_CLAD_STEEL)
        raked_x(7.982, 8.000, ry0, ry1, Z_EXT_BOT, Z_EXT_BOT, z_joist_top(ry0), z_joist_top(ry1), f"SteelClad_Right_Rib_{r_idx:02d}", c_anth, L_CLAD_STEEL)
        y_rib += rib_pitch
        r_idx += 1

    z_rclad_top = z_joist_top(3.983)
    g = box((0.033, 3.967, Z_EXT_BOT), (7.934, 0.015, z_rclad_top - Z_EXT_BOT), name="SteelClad_Rear_Pan", color=c_anth)
    g.layer = L_CLAD_STEEL
    x_rib, r_idx = 0.133, 1
    while x_rib < 7.930:
        g = box((x_rib - rib_w/2, 3.982, Z_EXT_BOT), (rib_w, 0.018, z_rclad_top - Z_EXT_BOT), name=f"SteelClad_Rear_Rib_{r_idx:02d}", color=c_anth)
        g.layer = L_CLAD_STEEL
        x_rib += rib_pitch
        r_idx += 1
    for name, cx0 in [("SteelClad_CornerFlashing_RearL", 0.000), ("SteelClad_CornerFlashing_RearR", 7.967)]:
        g = box((cx0, 3.967, Z_EXT_BOT), (0.033, 0.033, z_rclad_top - Z_EXT_BOT), name=name, color=c_anth)
        g.layer = L_CLAD_STEEL

    # ==========================================================================
    # PHASE 5: KINGSPAN KS1000RW ROOF PANELS, 220mm FASCIA/VERGE & 110mm GUTTER
    # ==========================================================================
    c_ks_liner = (0.92, 0.92, 0.90, 1.0)
    c_trim     = (0.145, 0.155, 0.172, 1.0)
    c_gutter   = (0.10, 0.10, 0.11, 1.0)
    Y_ROOF_0, Y_ROOF_1 = 0.000, 4.045

    for pi in range(8):
        px0, px1 = float(pi), float(pi + 1)
        raked_x(px0, px1, Y_ROOF_0, Y_ROOF_1,
                z_joist_top(Y_ROOF_0), z_joist_top(Y_ROOF_1),
                z_joist_top(Y_ROOF_0) + 0.003, z_joist_top(Y_ROOF_1) + 0.003,
                f"Kingspan_KS1000RW_Liner_{pi+1:02d}", c_ks_liner, L_ROOF_PAN)
        raked_x(px0, px1, Y_ROOF_0, Y_ROOF_1,
                z_joist_top(Y_ROOF_0) + 0.003, z_joist_top(Y_ROOF_1) + 0.003,
                z_joist_top(Y_ROOF_0) + 0.120, z_joist_top(Y_ROOF_1) + 0.120,
                f"Kingspan_KS1000RW_Core_{pi+1:02d}", c_anth, L_ROOF_PAN)
        for ci, offset in enumerate([0.167, 0.500, 0.833], start=1):
            cx = px0 + offset
            dy = Y_ROOF_1 - Y_ROOF_0
            dz = ROOF_SLOPE * dy
            z0_b, z0_t = z_joist_top(Y_ROOF_0) + 0.120, z_roof_top(Y_ROOF_0)
            trap_pts = [(cx - 0.036, Y_ROOF_0, z0_b), (cx + 0.036, Y_ROOF_0, z0_b),
                        (cx + 0.018, Y_ROOF_0, z0_t), (cx - 0.018, Y_ROOF_0, z0_t)]
            gc = prism(trap_pts, (0.0, dy, dz), name=f"Kingspan_Crown_P{pi+1:02d}_R{ci}", color=c_anth)
            gc.layer = L_ROOF_PAN

    FASCIA_D, TRIM_T, CAP_W, CAP_T = 0.220, 0.012, 0.065, 0.004
    g = box((-TRIM_T, -TRIM_T, 3.000 - FASCIA_D), (8.000 + 2*TRIM_T, TRIM_T, FASCIA_D),
            name="Roof_Fascia_Front_220mm", color=c_trim)
    g.layer = L_ROOF_TRIM
    raked_x(-TRIM_T, 8.000 + TRIM_T, -TRIM_T, CAP_W,
            z_roof_top(0.0) - CAP_T, z_roof_top(CAP_W) - CAP_T,
            z_roof_top(0.0), z_roof_top(CAP_W), "Roof_Fascia_Front_TopCap", c_trim, L_ROOF_TRIM)

    for sname, vx0, vx1, cap_x0, cap_x1 in [
        ("Left", -TRIM_T, 0.000, 0.000, CAP_W),
        ("Right", 8.000, 8.000 + TRIM_T, 8.000 - CAP_W, 8.000),
    ]:
        raked_x(vx0, vx1, Y_ROOF_0, Y_ROOF_1,
                z_roof_top(Y_ROOF_0) - FASCIA_D, z_roof_top(Y_ROOF_1) - FASCIA_D,
                z_roof_top(Y_ROOF_0), z_roof_top(Y_ROOF_1), f"Roof_Verge_{sname}_220mm", c_trim, L_ROOF_TRIM)
        raked_x(cap_x0, cap_x1, Y_ROOF_0, Y_ROOF_1,
                z_roof_top(Y_ROOF_0) - CAP_T, z_roof_top(Y_ROOF_1) - CAP_T,
                z_roof_top(Y_ROOF_0), z_roof_top(Y_ROOF_1), f"Roof_Verge_{sname}_TopCap", c_trim, L_ROOF_TRIM)

    z_eaves_u = z_joist_top(Y_ROOF_1)
    g = box((0.000, 4.000, z_eaves_u - 0.045), (8.000, 0.006, 0.045), name="Roof_Rear_EavesClosure", color=c_trim)
    g.layer = L_ROOF_TRIM

    GUT_Y0, GUT_Y1, GUT_T = 4.000, 4.110, 0.004
    GUT_Z1 = z_eaves_u - 0.008
    GUT_Z0 = GUT_Z1 - 0.075
    for name, pos, sz in [
        ("Gutter_Rear_Base",      (0.000, GUT_Y0, GUT_Z0), (8.000, GUT_Y1 - GUT_Y0, GUT_T)),
        ("Gutter_Rear_InnerWall", (0.000, GUT_Y0, GUT_Z0 + GUT_T), (8.000, GUT_T, GUT_Z1 - GUT_Z0 - GUT_T)),
        ("Gutter_Rear_OuterWall", (0.000, GUT_Y1 - GUT_T, GUT_Z0 + GUT_T), (8.000, GUT_T, GUT_Z1 - GUT_Z0 - GUT_T)),
        ("Gutter_Rear_StopEnd_L", (0.000, GUT_Y0, GUT_Z0), (GUT_T, GUT_Y1 - GUT_Y0, GUT_Z1 - GUT_Z0)),
        ("Gutter_Rear_StopEnd_R", (8.000 - GUT_T, GUT_Y0, GUT_Z0), (GUT_T, GUT_Y1 - GUT_Y0, GUT_Z1 - GUT_Z0)),
        ("Gutter_Downpipe_RearLeft", (0.120, 4.020, 0.050), (0.068, 0.068, GUT_Z0 - 0.050)),
    ]:
        g = box(pos, sz, name=name, color=c_gutter)
        g.layer = L_GUTTER
    for bi in range(11):
        bx = min(0.050 + bi * 0.790, 7.950)
        g = box((bx - 0.012, GUT_Y0, GUT_Z0 - 0.008), (0.024, GUT_Y1 - GUT_Y0, 0.008),
                name=f"Gutter_Bracket_{bi+1:02d}", color=c_gutter)
        g.layer = L_GUTTER

    # ==========================================================================
    # PHASE 6: VCL, VERTICAL 18mm INTERNAL OSB3 SHEETS, SKIRTING & UNLINED CEILING
    # ==========================================================================
    c_vcl_rgb = (0.50, 0.78, 0.90)
    c_osb_int = (0.784, 0.635, 0.431, 1.0)
    c_osb_rev = (0.745, 0.595, 0.395, 1.0)
    c_skirt   = (0.85, 0.76, 0.59, 1.0)

    def add_vcl(pos, size, name):
        g = box(pos, size, name=name, color=(c_vcl_rgb[0], c_vcl_rgb[1], c_vcl_rgb[2], 1.0))
        g.material = {"color": c_vcl_rgb, "opacity": 0.45}
        g.layer = L_VCL

    vcl_t = 0.0005
    for i, (px0, px1, pz0, pz1) in enumerate(subtract_holes_2d([(0.251, 7.749, Z_FFL, z_joist_bot(0.238))], FRONT_OPENINGS), start=1):
        add_vcl((px0, 0.2375, pz0), (px1 - px0, vcl_t, pz1 - pz0), f"VCL_Front_{i:02d}")
    add_vcl((0.251, 3.7490, Z_FFL), (7.498, vcl_t, z_joist_bot(3.749) - Z_FFL), "VCL_Rear")
    for sname, vx0 in [("Left", 0.2505), ("Right", 7.7490)]:
        g = raked_x(vx0, vx0 + vcl_t, 0.238, 3.749, Z_FFL, Z_FFL, z_joist_bot(0.238), z_joist_bot(3.749),
                    f"VCL_{sname}", (c_vcl_rgb[0], c_vcl_rgb[1], c_vcl_rgb[2], 1.0), L_VCL)
        g.material = {"color": c_vcl_rgb, "opacity": 0.45}

    z_fosb_top = z_joist_bot(0.247)
    for si, (sx0, sx1) in enumerate(vertical_sheet_spans(0.251, 7.749), start=1):
        for pi, (px0, px1, pz0, pz1) in enumerate(subtract_holes_2d([(sx0, sx1, Z_FFL, z_fosb_top)], FRONT_OPENINGS), start=1):
            g = box((px0, 0.238, pz0), (px1 - px0, OSB_T, pz1 - pz0), name=f"IntOSB_Front_S{si:02d}_P{pi}", color=c_osb_int)
            g.layer = L_INT_OSB

    z_rosb_top = z_joist_bot(3.740)
    for si, (sx0, sx1) in enumerate(vertical_sheet_spans(0.251, 7.749), start=1):
        g = box((sx0, 3.731, Z_FFL), (sx1 - sx0, OSB_T, z_rosb_top - Z_FFL), name=f"IntOSB_Rear_S{si:02d}", color=c_osb_int)
        g.layer = L_INT_OSB

    for sname, wx0 in [("Left", 0.251), ("Right", 7.731)]:
        for si, (sy0, sy1) in enumerate(vertical_sheet_spans(INT_Y0, INT_Y1), start=1):
            raked_x(wx0, wx0 + OSB_T, sy0, sy1, Z_FFL, Z_FFL, z_joist_bot(sy0), z_joist_bot(sy1),
                    f"IntOSB_{sname}_S{si:02d}", c_osb_int, L_INT_OSB)

    rev_t = 0.015
    for idx, (ox0, ox1, oz0, oz1) in enumerate(FRONT_OPENINGS, start=1):
        oz_top = min(oz1, z_fosb_top)
        ry0 = 0.132 if oz0 > 2.400 else 0.140
        rd = INT_Y0 - ry0
        for sfx, pos, sz in [
            ("JambL", (ox0, ry0, oz0), (rev_t, rd, oz_top - oz0)),
            ("JambR", (ox1 - rev_t, ry0, oz0), (rev_t, rd, oz_top - oz0)),
        ]:
            g = box(pos, sz, name=f"IntOSB_Reveal_{idx}_{sfx}", color=c_osb_rev)
            g.layer = L_INT_OSB
        if oz1 < z_fosb_top:
            g = box((ox0 + rev_t, ry0, oz1 - rev_t), (ox1 - ox0 - 2*rev_t, rd, rev_t), name=f"IntOSB_Reveal_{idx}_Head", color=c_osb_rev)
            g.layer = L_INT_OSB
        if oz0 > Z_FFL + 0.010:
            g = box((ox0 + rev_t, ry0, oz0), (ox1 - ox0 - 2*rev_t, rd + 0.015, rev_t), name=f"IntOSB_Reveal_{idx}_SillBoard", color=c_osb_rev)
            g.layer = L_INT_OSB

    SK_T, SK_H = 0.018, 0.145
    SK_Z0 = Z_FFL
    for sname, spos, ssize in [
        ("Skirting_Front_Left",    (INT_X0, INT_Y0, SK_Z0), (3.000 - INT_X0, SK_T, SK_H)),
        ("Skirting_Front_Right",   (5.000,  INT_Y0, SK_Z0), (INT_X1 - 5.000, SK_T, SK_H)),
        ("Skirting_Rear_Bathroom", (INT_X0, INT_Y1 - SK_T, SK_Z0), (2.369 - INT_X0, SK_T, SK_H)),
        ("Skirting_Rear_MainRoom", (2.511,  INT_Y1 - SK_T, SK_Z0), (INT_X1 - 2.511, SK_T, SK_H)),
        ("Skirting_Left_MainRoom", (INT_X0, INT_Y0 + SK_T, SK_Z0), (SK_T, 2.389 - (INT_Y0 + SK_T), SK_H)),
        ("Skirting_Left_Bathroom", (INT_X0, 2.531,         SK_Z0), (SK_T, (INT_Y1 - SK_T) - 2.531, SK_H)),
        ("Skirting_Right_Full",    (INT_X1 - SK_T, INT_Y0 + SK_T, SK_Z0), (SK_T, (INT_Y1 - SK_T) - (INT_Y0 + SK_T), SK_H)),
    ]:
        g = box(spos, ssize, name=sname, color=c_skirt)
        g.layer = L_SKIRT

    # ==========================================================================
    # PHASE 7: BACK-LEFT BATHROOM PARTITION (2100mm X x 1200mm Y) & POCKET DOOR
    # Long side (2100mm) against rear wall; pocket door in 2100mm front partition wall
    # ==========================================================================
    BATH_X0, BATH_X1 = INT_X0, 2.369
    BATH_Y0, BATH_Y1 = 2.531, INT_Y1
    FP_OSB_OUT0, FP_OSB_OUT1 = 2.389, 2.407
    FP_STUD0,    FP_STUD1    = 2.407, 2.513
    FP_OSB_IN0,  FP_OSB_IN1  = 2.513, 2.531
    RP_OSB_IN0,  RP_OSB_IN1  = 2.369, 2.387
    RP_STUD0,    RP_STUD1    = 2.387, 2.493
    RP_OSB_OUT0, RP_OSB_OUT1 = 2.493, 2.511

    SRV_X1, PD_X0, PD_X1 = 0.794, 1.607, 2.369   # 525mm service + 813mm pocket + 762mm door = 2100mm
    PD_Z0, PD_Z1, TRK_Z1 = Z_FFL, Z_FFL + 1.981, Z_FFL + 1.981 + 0.080

    c_p_stud   = (0.72, 0.76, 0.81, 1.0)
    c_cassette = (0.50, 0.55, 0.60, 1.0)
    c_door_lf  = (0.82, 0.72, 0.56, 1.0)
    c_jamb_tr  = (0.75, 0.64, 0.48, 1.0)
    c_pull     = (0.78, 0.80, 0.83, 1.0)

    # Right short return partition wall (1200mm clear inside)
    g = box((RP_STUD0, FP_STUD0, Z_FFL), (STUD_D, BATH_Y1 - FP_STUD0, TRACK_H), name="PartRight_BotTrack", color=c_p_stud)
    g.layer = L_PART_LGSF
    raked_x(RP_STUD0, RP_STUD1, FP_STUD0, BATH_Y1,
            z_joist_bot(FP_STUD0) - TRACK_H, z_joist_bot(BATH_Y1) - TRACK_H,
            z_joist_bot(FP_STUD0), z_joist_bot(BATH_Y1), "PartRight_TopTrack_Raked", c_p_stud, L_PART_LGSF)
    for idx, (sy0, sy1) in enumerate([
        (FP_STUD0, FP_STUD0 + STUD_W), (FP_STUD1 - STUD_W, FP_STUD1),
        (2.888, 2.938), (3.288, 3.338), (BATH_Y1 - STUD_W, BATH_Y1),
    ], start=1):
        raked_x(RP_STUD0, RP_STUD1, sy0, sy1, Z_BTR_T, Z_BTR_T,
                z_joist_bot(sy0) - TRACK_H, z_joist_bot(sy1) - TRACK_H, f"PartRight_Stud_{idx:02d}", c_p_stud, L_PART_LGSF)

    # Front long partition wall (2100mm clear inside: 525mm service + 813mm pocket + 762mm doorway)
    z_fp_b0, z_fp_b1 = z_joist_bot(FP_STUD0), z_joist_bot(FP_STUD1)
    z_fp_t0, z_fp_t1 = z_fp_b0 - TRACK_H, z_fp_b1 - TRACK_H
    g = box((BATH_X0, FP_STUD0, Z_FFL), (SRV_X1 - BATH_X0, STUD_D, TRACK_H), name="PartFront_BotTrack_ServiceWall", color=c_p_stud)
    g.layer = L_PART_LGSF
    raked_x(BATH_X0, RP_STUD0, FP_STUD0, FP_STUD1, z_fp_t0, z_fp_t1, z_fp_b0, z_fp_b1, "PartFront_TopTrack", c_p_stud, L_PART_LGSF)
    for idx, (sx0, sx1) in enumerate([(BATH_X0, BATH_X0 + STUD_W), (0.507, 0.557), (SRV_X1 - STUD_W, SRV_X1)], start=1):
        raked_x(sx0, sx1, FP_STUD0, FP_STUD1, Z_BTR_T, Z_BTR_T, z_fp_t0, z_fp_t1, f"PartFront_ServiceStud_{idx:02d}", c_p_stud, L_PART_LGSF)
    for idx, xc in enumerate([0.994, 1.394, 1.794, 2.194], start=1):
        raked_x(xc - STUD_W/2, xc + STUD_W/2, FP_STUD0, FP_STUD1, TRK_Z1, TRK_Z1, z_fp_t0, z_fp_t1, f"PartFront_HeaderCripple_{idx:02d}", c_p_stud, L_PART_LGSF)

    # Pocket sliding door cassette & flush leaf (slid 50% left into pocket)
    g = box((SRV_X1, FP_STUD0, PD_Z1), (RP_STUD0 - SRV_X1, STUD_D, TRK_Z1 - PD_Z1), name="PocketDoor_TrackHeader", color=c_cassette)
    g.layer = L_POCKET
    rail_t = 0.028
    for side_lbl, ry0 in [("MainSide", FP_STUD0), ("BathSide", FP_STUD1 - rail_t)]:
        for pi, px0 in enumerate([SRV_X1, SRV_X1 + 0.386, PD_X0 - 0.040], start=1):
            g = box((px0, ry0, Z_FFL), (0.040, rail_t, PD_Z1 - Z_FFL), name=f"PocketCassette_{side_lbl}_Post_{pi}", color=c_cassette)
            g.layer = L_POCKET
        for hi, hz in enumerate([0.350, 0.900, 1.450, 2.000], start=1):
            g = box((SRV_X1 + 0.040, ry0, hz), ((PD_X0 - 0.040) - (SRV_X1 + 0.040), rail_t, 0.040),
                    name=f"PocketCassette_{side_lbl}_Rail_{hi}", color=c_cassette)
            g.layer = L_POCKET

    g = box((RP_OSB_IN0, FP_OSB_OUT0, PD_Z0), (0.018, 0.142, PD_Z1 - PD_Z0), name="PocketDoor_ClosingJamb", color=c_jamb_tr)
    g.layer = L_POCKET
    g = box((PD_X0, FP_OSB_OUT0, PD_Z1 - 0.018), (PD_X1 - PD_X0, 0.142, 0.018), name="PocketDoor_HeadLining", color=c_jamb_tr)
    g.layer = L_POCKET

    door_t = 0.040
    door_y0 = (FP_STUD0 + FP_STUD1 - door_t) / 2.0
    door_x0 = PD_X0 - 0.381
    lead_x = door_x0 + 0.762
    for name, pos, sz, col in [
        ("PocketDoor_Leaf_762x1981", (door_x0, door_y0, PD_Z0 + 0.008), (0.762, door_t, 1.981 - 0.012), c_door_lf),
        ("PocketDoor_FlushPull_Main", (lead_x - 0.100, door_y0 - 0.002, 1.150), (0.045, 0.004, 0.120), c_pull),
        ("PocketDoor_FlushPull_Bath", (lead_x - 0.100, door_y0 + door_t - 0.002, 1.150), (0.045, 0.004, 0.120), c_pull),
        ("PocketDoor_EdgePull", (lead_x - 0.002, door_y0 + 0.012, 1.175), (0.004, 0.016, 0.070), c_pull),
    ]:
        g = box(pos, sz, name=name, color=col)
        g.layer = L_POCKET

    # Vertical 18mm OSB3 sheets on both sides of both partitions
    pd_hole_x = [(PD_X0, PD_X1, PD_Z0, PD_Z1)]
    for side_lbl, oy0, x_end in [("Main", FP_OSB_OUT0, RP_OSB_OUT1), ("Bath", FP_OSB_IN0, BATH_X1)]:
        zt0, zt1 = z_joist_bot(oy0), z_joist_bot(oy0 + OSB_T)
        for si, (sx0, sx1) in enumerate(vertical_sheet_spans(BATH_X0, x_end), start=1):
            for pi, (px0, px1, pz0, pz1) in enumerate(subtract_holes_2d([(sx0, sx1, Z_FFL, max(zt0, zt1))], pd_hole_x), start=1):
                raked_x(px0, px1, oy0, oy0 + OSB_T, pz0, pz0, min(pz1, zt0), min(pz1, zt1),
                        f"PartFront_OSB_{side_lbl}_S{si:02d}_P{pi}", c_osb_int, L_PART_OSB)

    for si, (sy0, sy1) in enumerate(vertical_sheet_spans(FP_OSB_OUT1, BATH_Y1), start=1):
        raked_x(RP_OSB_OUT0, RP_OSB_OUT1, sy0, sy1, Z_FFL, Z_FFL,
                z_joist_bot(sy0), z_joist_bot(sy1), f"PartRight_OSB_Main_S{si:02d}", c_osb_int, L_PART_OSB)
    raked_x(RP_OSB_IN0, RP_OSB_IN1, BATH_Y0, BATH_Y1, Z_FFL, Z_FFL,
            z_joist_bot(BATH_Y0), z_joist_bot(BATH_Y1), "PartRight_OSB_Bath_S01", c_osb_int, L_PART_OSB)

    # Partition skirting on both faces
    for sname, spos, ssize in [
        ("Skirting_PartFront_Main_L", (INT_X0 + SK_T, FP_OSB_OUT0 - SK_T, SK_Z0), (PD_X0 - (INT_X0 + SK_T), SK_T, SK_H)),
        ("Skirting_PartFront_Main_R", (PD_X1, FP_OSB_OUT0 - SK_T, SK_Z0), ((RP_OSB_OUT1 + SK_T) - PD_X1, SK_T, SK_H)),
        ("Skirting_PartFront_Bath_L", (INT_X0 + SK_T, BATH_Y0, SK_Z0), (PD_X0 - (INT_X0 + SK_T), SK_T, SK_H)),
        ("Skirting_PartRight_Main",   (RP_OSB_OUT1, FP_OSB_OUT0, SK_Z0), (SK_T, (INT_Y1 - SK_T) - FP_OSB_OUT0, SK_H)),
        ("Skirting_PartRight_Bath",   (RP_OSB_IN0 - SK_T, BATH_Y0, SK_Z0), (SK_T, (INT_Y1 - SK_T) - BATH_Y0, SK_H)),
    ]:
        g = box(spos, ssize, name=sname, color=c_skirt)
        g.layer = L_SKIRT

    print("UK Garden Outbuilding model built successfully (26 BIM layers, 8000 x 4000 x 3000 mm).")


if __name__ == "__main__":
    build_outbuilding()
