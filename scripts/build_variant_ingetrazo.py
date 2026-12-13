"""
Parametric UK Garden Outbuilding 3D BIM/CAD Builder for IngeTrazo (3.0m / 3.5m / 4.0m)
======================================================================================
Builds either the Unfurnished Shell (26 BIM layers, with upgraded 838mm bathroom pocket door)
or the Complete Furnished Granny Annex (36 BIM layers) at any of the three verified heights:
  - "3.0m": Max H = 3.000 m, Transom = 108 mm, Clerestory = 2000 x 300 mm (Z = 2439..2739)
  - "3.5m": Max H = 3.500 m, Transom = 220 mm, Clerestory = 2000 x 600 mm (Z = 2551..3151)
  - "4.0m": Max H = 4.000 m, Transom = 280 mm, Clerestory = 2000 x 950 mm (Z = 2611..3561)

Usage inside IngeTrazo MCP `run_python`:
    exec(open('/Users/asc/git/shed-ai-rendered/scripts/build_variant_ingetrazo.py').read())
    build_variant('3.5m', furnished=False)
"""

import math

VARIANT_SPECS = {
    "3.0m":        {"ext_d": 4.000, "max_h": 3.000, "transom_h": 0.108, "cler_h": 0.300, "roof_joist_d": 0.106, "roof_joist_cc": 0.600, "screw_ys": [0.150, 2.000, 3.850]},
    "3.5m":        {"ext_d": 4.000, "max_h": 3.500, "transom_h": 0.220, "cler_h": 0.600, "roof_joist_d": 0.106, "roof_joist_cc": 0.600, "screw_ys": [0.150, 2.000, 3.850]},
    "4.0m":        {"ext_d": 4.000, "max_h": 4.000, "transom_h": 0.280, "cler_h": 0.950, "roof_joist_d": 0.106, "roof_joist_cc": 0.600, "screw_ys": [0.150, 2.000, 3.850]},
    "8x4.5x3.5m":  {"ext_d": 4.500, "max_h": 3.500, "transom_h": 0.220, "cler_h": 0.600, "roof_joist_d": 0.150, "roof_joist_cc": 0.600, "screw_ys": [0.150, 1.550, 2.950, 4.350]},
    "8x5x3.5m":    {"ext_d": 5.000, "max_h": 3.500, "transom_h": 0.220, "cler_h": 0.600, "roof_joist_d": 0.150, "roof_joist_cc": 0.400, "screw_ys": [0.150, 1.717, 3.283, 4.850]},
}


def build_variant(tag="3.0m", furnished=False):
    spec = VARIANT_SPECS[tag]
    EXT_D = spec["ext_d"]
    DY = round(EXT_D - 4.000, 4)
    MAX_H = spec["max_h"]
    TRANSOM_H = spec["transom_h"]
    CLER_H = spec["cler_h"]
    ROOF_JOIST_D = spec["roof_joist_d"]
    ROOF_JOIST_CC = spec["roof_joist_cc"]
    screw_ys = spec["screw_ys"]

    # Clear previous model geometry while preserving the Engineer scale figure
    groups[:] = [g for g in groups if g.name in ("Engineer", "Ingeniero")]
    keep_layers = {"Default", "Layer0"}
    layers[:] = [l for l in layers if l.name in keep_layers]

    def ensure_layer(name):
        if not any(l.name == name for l in layers):
            layers.append(Layer(name))
        return name

    def add_box(pos, size, name, color, layer):
        g = box(pos, size, name=name, color=color)
        g.layer = layer
        return g

    def move_group(g, dx, dy, dz):
        dv = QVector3D(dx, dy, dz)
        for v in list(g.mesh.vertices):
            g.mesh.move_vertex(v, dv)
        return g

    EXT_X0, EXT_X1 = 0.000, 8.000
    EXT_Y0, EXT_Y1 = 0.000, EXT_D
    BOUND_REAR_Y = round(EXT_D + 1.000, 4)
    STR_X0, STR_X1 = 0.145, 7.855
    STR_Y0, STR_Y1 = 0.132, round(EXT_D - 0.145, 4)

    Z_SCREW_T, Z_PEST_T, Z_JOIST_T, Z_PIR_T, Z_FFL = 0.050, 0.053, 0.159, 0.209, 0.231
    STUD_D, STUD_W, TRACK_H, OSB_T, SHEET_W = 0.106, 0.050, 0.050, 0.018, 1.220
    FW_Y0, FW_Y1 = 0.132, 0.238
    RW_Y0, RW_Y1 = round(EXT_D - 0.251, 4), round(EXT_D - 0.145, 4)
    LW_X0, LW_X1 = 0.145, 0.251
    RT_X0, RT_X1 = 7.749, 7.855
    INT_X0, INT_X1 = 0.269, 7.731
    INT_Y0, INT_Y1 = 0.256, round(EXT_D - 0.269, 4)

    ROOF_SLOPE = -0.280 / 4.000
    Z_LHEAD = 2.331
    Z_WSILL = 0.426
    Z_CLER_B = round(Z_LHEAD + TRANSOM_H, 4)
    Z_CLER_T = round(Z_CLER_B + CLER_H, 4)

    def z_roof_top(y): return MAX_H + ROOF_SLOPE * y
    def z_joist_top(y): return (MAX_H - 0.155) + ROOF_SLOPE * y
    def z_joist_bot(y): return (MAX_H - 0.155 - ROOF_JOIST_D) + ROOF_SLOPE * y

    def raked_x(x0, x1, y0, y1, z_b0, z_b1, z_t0, z_t1, name, color, layer):
        pts = [(x0, y0, z_b0), (x0, y1, z_b1), (x0, y1, z_t1), (x0, y0, z_t0)]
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
                if rx0 < hx0 - 1e-6: nxt.append((rx0, hx0, rz0, rz1))
                if rx1 > hx1 + 1e-6: nxt.append((hx1, rx1, rz0, rz1))
                mx0, mx1 = max(rx0, hx0), min(rx1, hx1)
                if mx1 - mx0 > 1e-6:
                    if rz0 < hz0 - 1e-6: nxt.append((mx0, mx1, rz0, hz0))
                    if rz1 > hz1 + 1e-6: nxt.append((mx0, mx1, hz1, rz1))
            res = nxt
        return res

    def vertical_sheet_spans(a0, a1, width=SHEET_W):
        spans, cur = [], a0
        while cur < a1 - 1e-6:
            nxt = min(round(cur + width, 4), a1)
            spans.append((cur, nxt))
            cur = nxt
        return spans

    # Layers 01-26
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

    # PHASE 1: BOUNDARIES, GROUND SCREWS & FLOOR
    c_bound = (0.88, 0.20, 0.18, 1.0)
    bw, bh = 0.020, 0.003
    for name, pos, sz in [
        ("Boundary_Left_X-1000", (-1.000 - bw/2, 0.000, 0.000), (bw, BOUND_REAR_Y + bw/2, bh)),
        ("Boundary_Right_X9000", (9.000 - bw/2, 0.000, 0.000), (bw, BOUND_REAR_Y + bw/2, bh)),
        (f"Boundary_Rear_Y{int(BOUND_REAR_Y*1000)}", (-1.000 - bw/2, BOUND_REAR_Y - bw/2, 0.000), (10.000 + bw, bw, bh)),
    ]:
        add_box(pos, sz, name, c_bound, L_BOUND)

    screw_xs = [0.150, 2.075, 4.000, 5.925, 7.850]
    c_screw = (0.64, 0.67, 0.71, 1.0)
    screw_profile = [(0.038, 0.000), (0.038, 0.040), (0.070, 0.040), (0.070, 0.050)]
    for ix, sx in enumerate(screw_xs, start=1):
        for iy, sy in enumerate(screw_ys, start=1):
            gs = revolve(screw_profile, name=f"GroundScrew_X{ix}_Y{iy}", color=c_screw, segments=20)
            move_group(gs, sx, sy, 0.0)
            gs.layer = L_SCREW

    add_box((EXT_X0, EXT_Y0, Z_SCREW_T), (EXT_X1 - EXT_X0, EXT_Y1 - EXT_Y0, Z_PEST_T - Z_SCREW_T),
            "Pest_Barrier_Sheet_3mm", (0.11, 0.11, 0.12, 1.0), L_PEST)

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
        add_box(pos, sz, name, c_lgsf, L_LGSF)

    joist_centres = [round(4.000 + 0.400 * m, 4) for m in range(-9, 10)]
    for idx, xc in enumerate(joist_centres, start=1):
        add_box((xc - jw/2, inner_y0, Z_PEST_T), (jw, inner_len_y, jh), f"Floor_Joist_{idx:02d}", c_lgsf, L_LGSF)

    # Mid-span bridging rows aligned over interior ground screw Y-lines
    bridging_ys = screw_ys[1:-1]
    member_x_edges = [(STR_X0, STR_X0 + jw)] + [(xc - jw/2, xc + jw/2) for xc in joist_centres] + [(STR_X1 - jw, STR_X1)]
    bays_x = [(member_x_edges[i][1], member_x_edges[i+1][0]) for i in range(len(member_x_edges) - 1)]
    c_rw = (0.71, 0.64, 0.43, 1.0)
    y_spans = []
    cur_y = inner_y0
    for by in bridging_ys:
        y_spans.append((cur_y, by - jw/2))
        cur_y = by + jw/2
    y_spans.append((cur_y, inner_y1))
    for b_idx, (bx0, bx1) in enumerate(bays_x, start=1):
        for ri, by in enumerate(bridging_ys, start=1):
            add_box((bx0, by - jw/2, Z_PEST_T), (bx1 - bx0, jw, jh), f"Floor_MidBridging_R{ri}_{b_idx:02d}", c_lgsf, L_LGSF)
        for si, (sy0, sy1) in enumerate(y_spans, start=1):
            add_box((bx0, sy0, Z_PEST_T), (bx1 - bx0, sy1 - sy0, 0.100), f"Floor_Rockwool_S{si}_{b_idx:02d}", c_rw, L_RW)

    def lay_staggered_boards(z0, dz, bw_s, bd_s, prefix, color, layer):
        row, y_cur = 0, STR_Y0
        while y_cur < STR_Y1 - 1e-6:
            y_next = min(y_cur + bd_s, STR_Y1)
            x_offset = (bw_s / 2.0) if (row % 2 == 1) else 0.0
            x_cur, col = STR_X0, 0
            while x_cur < STR_X1 - 1e-6:
                step = (bw_s - x_offset) if (col == 0 and x_offset > 0) else bw_s
                x_next = min(x_cur + step, STR_X1)
                add_box((x_cur, y_cur, z0), (x_next - x_cur, y_next - y_cur, dz), f"{prefix}_R{row+1}_C{col+1}", color, layer)
                x_cur = x_next
                col += 1
            y_cur = y_next
            row += 1

    lay_staggered_boards(Z_JOIST_T, 0.050, 2.400, 1.200, "Floor_PIR", (0.92, 0.85, 0.58, 1.0), L_PIR)
    lay_staggered_boards(Z_PIR_T,   0.022, 2.400, 0.600, "Subfloor_EggerProtect", (0.66, 0.74, 0.64, 1.0), L_SUB)

    # PHASE 2: EXTERNAL LGSF WALLS & ROOF JOISTS
    c_stud, c_boxed, c_rw_r = (0.74, 0.78, 0.82, 1.0), (0.56, 0.62, 0.68, 1.0), (0.68, 0.61, 0.40, 1.0)
    Z_BTR_T, Z_WSILL_B = Z_FFL + TRACK_H, Z_WSILL - TRACK_H

    for name, x0, x1 in [("Wall_Front_BotTrack_L", LW_X0, 3.000), ("Wall_Front_BotTrack_R", 5.000, RT_X1)]:
        add_box((x0, FW_Y0, Z_FFL), (x1 - x0, STUD_D, TRACK_H), name, c_stud, L_WALL_LGSF)

    zf_b0, zf_b1 = z_joist_bot(FW_Y0), z_joist_bot(FW_Y1)
    for x0, x1, name, is_king in [
        (0.145, 0.195, "Wall_Front_CornerStud_L1", False), (0.201, 0.251, "Wall_Front_CornerStud_L2", False),
        (0.550, 0.650, "Wall_Front_KingPost_ClerL_L", True), (2.650, 2.750, "Wall_Front_KingPost_ClerL_R", True),
        (2.900, 3.000, "Wall_Front_KingPost_Door_L", True), (5.000, 5.100, "Wall_Front_KingPost_Door_R", True),
        (5.250, 5.350, "Wall_Front_KingPost_ClerR_L", True), (7.350, 7.450, "Wall_Front_KingPost_ClerR_R", True),
        (7.749, 7.799, "Wall_Front_CornerStud_R1", False), (7.805, 7.855, "Wall_Front_CornerStud_R2", False),
    ]:
        raked_x(x0, x1, FW_Y0, FW_Y1, Z_BTR_T, Z_BTR_T, zf_b0, zf_b1, name, c_boxed if is_king else c_stud, L_WALL_LGSF)

    for x0, x1, name, is_king in [
        (0.900, 1.000, "Wall_Front_KingPost_WinL_L", True), (2.000, 2.100, "Wall_Front_KingPost_WinL_R", True),
        (2.325, 2.375, "Wall_Front_Stud_WinL_Infill", False), (5.625, 5.675, "Wall_Front_Stud_WinR_Infill", False),
        (5.900, 6.000, "Wall_Front_KingPost_WinR_L", True), (7.000, 7.100, "Wall_Front_KingPost_WinR_R", True),
    ]:
        add_box((x0, FW_Y0, Z_BTR_T), (x1 - x0, STUD_D, Z_LHEAD - Z_BTR_T), name, c_boxed if is_king else c_stud, L_WALL_LGSF)

    for side, wx0, wx1 in [("L", 1.000, 2.000), ("R", 6.000, 7.000)]:
        add_box((wx0, FW_Y0, Z_WSILL_B), (wx1 - wx0, STUD_D, TRACK_H), f"Wall_Front_Win{side}_SillTrack", c_stud, L_WALL_LGSF)
        cx = (wx0 + wx1) / 2.0
        add_box((cx - STUD_W/2, FW_Y0, Z_BTR_T), (STUD_W, STUD_D, Z_WSILL_B - Z_BTR_T), f"Wall_Front_Win{side}_Cripple", c_stud, L_WALL_LGSF)

    for name, hx0, hx1 in [
        ("Wall_Front_BoxedHeader_Transom_L", 0.650, 2.650),
        ("Wall_Front_BoxedHeader_Transom_C", 3.000, 5.000),
        ("Wall_Front_BoxedHeader_Transom_R", 5.350, 7.350),
    ]:
        add_box((hx0, FW_Y0, Z_LHEAD), (hx1 - hx0, STUD_D, STUD_D), name, c_boxed, L_WALL_LGSF)
        if Z_CLER_B > Z_LHEAD + STUD_D + 0.020:
            add_box((hx0, FW_Y0, Z_CLER_B - TRACK_H), (hx1 - hx0, STUD_D, TRACK_H), name + "_ClerSillTrack", c_stud, L_WALL_LGSF)
            add_box((hx0, FW_Y0 + 0.003, Z_LHEAD + STUD_D), (hx1 - hx0, 0.100, Z_CLER_B - (Z_LHEAD + STUD_D)), name + "_TransomRW", c_rw, L_WALL_RW)
        if zf_b1 > Z_CLER_T + 0.025:
            add_box((hx0, FW_Y0, Z_CLER_T), (hx1 - hx0, STUD_D, min(TRACK_H, zf_b1 - Z_CLER_T)), name + "_ClerHeadTrack", c_stud, L_WALL_LGSF)
            if zf_b1 > Z_CLER_T + TRACK_H + 0.015:
                raked_x(hx0, hx1, FW_Y0 + 0.003, FW_Y1 - 0.003, Z_CLER_T + TRACK_H, Z_CLER_T + TRACK_H, zf_b0, zf_b1, name + "_UpperFriezeRW", c_rw, L_WALL_RW)

    fw_rw_y0, fw_rw_y1 = FW_Y0 + 0.003, FW_Y1 - 0.003
    zf_rw0, zf_rw1 = z_joist_bot(fw_rw_y0), z_joist_bot(fw_rw_y1)
    for idx, (rx0, rx1) in enumerate([(0.251, 0.550), (2.750, 2.900), (5.100, 5.250), (7.450, 7.749)], start=1):
        raked_x(rx0, rx1, fw_rw_y0, fw_rw_y1, Z_BTR_T, Z_BTR_T, zf_rw0, zf_rw1, f"Wall_Front_Rockwool_Pier_{idx}", c_rw, L_WALL_RW)
    for idx, (rx0, rx1) in enumerate([(0.650, 0.900), (2.100, 2.325), (2.375, 2.650), (5.350, 5.625), (5.675, 5.900), (7.100, 7.350)], start=1):
        add_box((rx0, fw_rw_y0, Z_BTR_T), (rx1 - rx0, 0.100, Z_LHEAD - Z_BTR_T), f"Wall_Front_Rockwool_Panel_{idx}", c_rw, L_WALL_RW)
    for idx, (rx0, rx1) in enumerate([(1.000, 1.475), (1.525, 2.000), (6.000, 6.475), (6.525, 7.000)], start=1):
        add_box((rx0, fw_rw_y0, Z_BTR_T), (rx1 - rx0, 0.100, Z_WSILL_B - Z_BTR_T), f"Wall_Front_Rockwool_Sill_{idx}", c_rw, L_WALL_RW)

    # Rear wall
    zr_b0, zr_b1 = z_joist_bot(RW_Y0), z_joist_bot(RW_Y1)
    zr_tr0, zr_tr1 = zr_b0 - TRACK_H, zr_b1 - TRACK_H
    add_box((LW_X0, RW_Y0, Z_FFL), (RT_X1 - LW_X0, STUD_D, TRACK_H), "Wall_Rear_BotTrack", c_stud, L_WALL_LGSF)
    raked_x(LW_X0, RT_X1, RW_Y0, RW_Y1, zr_tr0, zr_tr1, zr_b0, zr_b1, "Wall_Rear_TopTrack", c_stud, L_WALL_LGSF)

    rear_stud_centres = [round(4.000 + 0.600 * m, 4) for m in range(-6, 7)]
    rear_stud_intervals = [(0.145, 0.195), (0.201, 0.251)] + [(xc - STUD_W/2, xc + STUD_W/2) for xc in rear_stud_centres] + [(7.749, 7.799), (7.805, 7.855)]
    for idx, (sx0, sx1) in enumerate(rear_stud_intervals, start=1):
        raked_x(sx0, sx1, RW_Y0, RW_Y1, Z_BTR_T, Z_BTR_T, zr_tr0, zr_tr1, f"Wall_Rear_Stud_{idx:02d}", c_stud, L_WALL_LGSF)
    rw_rw_y0, rw_rw_y1 = RW_Y0 + 0.003, RW_Y1 - 0.003
    zr_rw0, zr_rw1 = z_joist_bot(rw_rw_y0) - TRACK_H, z_joist_bot(rw_rw_y1) - TRACK_H
    for i in range(len(rear_stud_intervals) - 1):
        bx0, bx1 = rear_stud_intervals[i][1], rear_stud_intervals[i+1][0]
        if bx1 - bx0 > 0.020:
            raked_x(bx0, bx1, rw_rw_y0, rw_rw_y1, Z_BTR_T, Z_BTR_T, zr_rw0, zr_rw1, f"Wall_Rear_Rockwool_{i+1:02d}", c_rw, L_WALL_RW)

    # Left & Right raked walls (studs @ 600mm c/c dynamically to RW_Y0)
    side_stud_centres = []
    yc_cur = 0.800
    while yc_cur < RW_Y0 - 0.300:
        side_stud_centres.append(round(yc_cur, 4))
        yc_cur += 0.600
    side_stud_intervals = [(FW_Y1, FW_Y1 + STUD_W)] + [(yc - STUD_W/2, yc + STUD_W/2) for yc in side_stud_centres] + [(RW_Y0 - STUD_W, RW_Y0)]
    for side_name, wx0, wx1 in [("Left", LW_X0, LW_X1), ("Right", RT_X0, RT_X1)]:
        add_box((wx0, FW_Y1, Z_FFL), (STUD_D, RW_Y0 - FW_Y1, TRACK_H), f"Wall_{side_name}_BotTrack", c_stud, L_WALL_LGSF)
        zt0, zt1 = z_joist_bot(FW_Y1), z_joist_bot(RW_Y0)
        raked_x(wx0, wx1, FW_Y1, RW_Y0, zt0 - TRACK_H, zt1 - TRACK_H, zt0, zt1, f"Wall_{side_name}_TopTrack_Raked", c_stud, L_WALL_LGSF)
        for idx, (sy0, sy1) in enumerate(side_stud_intervals, start=1):
            raked_x(wx0, wx1, sy0, sy1, Z_BTR_T, Z_BTR_T, z_joist_bot(sy0) - TRACK_H, z_joist_bot(sy1) - TRACK_H, f"Wall_{side_name}_Stud_{idx:02d}", c_stud, L_WALL_LGSF)
        rwx0, rwx1 = wx0 + 0.003, wx1 - 0.003
        for i in range(len(side_stud_intervals) - 1):
            by0, by1 = side_stud_intervals[i][1], side_stud_intervals[i+1][0]
            raked_x(rwx0, rwx1, by0, by1, Z_BTR_T, Z_BTR_T, z_joist_bot(by0) - TRACK_H, z_joist_bot(by1) - TRACK_H, f"Wall_{side_name}_Rockwool_{i+1:02d}", c_rw, L_WALL_RW)

    # Roof joists & Rockwool (600mm c/c on 4.0/4.5m; 400mm c/c on 5.0m heavy-duty span)
    raked_x(LW_X0, RT_X1, FW_Y0, FW_Y1, z_joist_bot(FW_Y0), z_joist_bot(FW_Y1), z_joist_top(FW_Y0), z_joist_top(FW_Y1), "Roof_BoxedHeader_Front_ClerestorySpan", c_boxed, L_ROOF_LGSF)
    R_RIM_Y0, R_RIM_Y1 = RW_Y1 - STUD_W, RW_Y1
    raked_x(LW_X0, RT_X1, R_RIM_Y0, R_RIM_Y1, z_joist_bot(R_RIM_Y0), z_joist_bot(R_RIM_Y1), z_joist_top(R_RIM_Y0), z_joist_top(R_RIM_Y1), "Roof_RimJoist_Rear", c_stud, L_ROOF_LGSF)
    rj_centres = joist_centres if ROOF_JOIST_CC <= 0.450 else rear_stud_centres
    roof_joist_intervals = [(LW_X0, LW_X0 + STUD_W)] + [(xc - STUD_W/2, xc + STUD_W/2) for xc in rj_centres] + [(RT_X1 - STUD_W, RT_X1)]
    rj_y0, rj_y1 = FW_Y1, R_RIM_Y0
    zb_r0, zb_r1, zt_r0, zt_r1 = z_joist_bot(rj_y0), z_joist_bot(rj_y1), z_joist_top(rj_y0), z_joist_top(rj_y1)
    for idx, (jx0, jx1) in enumerate(roof_joist_intervals, start=1):
        raked_x(jx0, jx1, rj_y0, rj_y1, zb_r0, zb_r1, zt_r0, zt_r1, f"Roof_Joist_{idx:02d}", c_stud, L_ROOF_LGSF)
    for i in range(len(roof_joist_intervals) - 1):
        bx0, bx1 = roof_joist_intervals[i][1], roof_joist_intervals[i+1][0]
        raked_x(bx0, bx1, rj_y0, rj_y1, zb_r0 + 0.003, zb_r1 + 0.003, zt_r0 - 0.003, zt_r1 - 0.003, f"Roof_Rockwool_Bay_{i+1:02d}", c_rw_r, L_ROOF_RW)

    # PHASE 3: DOORS & WINDOWS (MAIN + PROPORTIONED CLERESTORIES)
    c_anth, c_vent, c_steel = (0.169, 0.180, 0.200, 1.0), (0.120, 0.128, 0.142, 1.0), (0.80, 0.82, 0.85, 1.0)
    c_glass_rgb = (0.52, 0.68, 0.78)
    def add_glass(pos, size, name):
        g = box(pos, size, name=name, color=(c_glass_rgb[0], c_glass_rgb[1], c_glass_rgb[2], 1.0))
        g.material = {"color": c_glass_rgb, "opacity": 0.35}
        g.layer = L_GLAZ
        return g
    def add_glaz_part(pos, size, name, color=c_anth):
        return add_box(pos, size, name, color, L_GLAZ)

    FR_Y0, FR_D, GL_Y0, GL_D = 0.070, 0.070, 0.094, 0.028
    def add_reveal_liner(x0, x1, z0, z1, prefix, include_bottom=False):
        t = 0.004
        add_glaz_part((x0, 0.000, z0), (t, FR_Y0, z1 - z0), f"{prefix}_Reveal_L")
        add_glaz_part((x1 - t, 0.000, z0), (t, FR_Y0, z1 - z0), f"{prefix}_Reveal_R")
        add_glaz_part((x0, 0.000, z1 - t), (x1 - x0, FR_Y0, t), f"{prefix}_Reveal_Head")
        if include_bottom:
            add_glaz_part((x0 - 0.015, -0.020, z0 - 0.018), ((x1 - x0) + 0.030, 0.165, 0.018), f"{prefix}_DripCill")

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
    add_glaz_part((4.032, sash_y0 - 0.058, 1.210), (0.125, 0.014, 0.018), "Door_Handle_Lever_Ext", c_steel)
    add_glaz_part((4.022, sash_y0 + sash_d, 1.130), (0.032, 0.008, 0.180), "Door_Handle_Backplate_Int", c_steel)
    add_glaz_part((4.032, sash_y0 + sash_d + 0.044, 1.210), (0.125, 0.014, 0.018), "Door_Handle_Lever_Int", c_steel)

    WZ0, WZ1, w_fw, w_sw = 0.426, 2.331, 0.052, 0.045
    for side, wx0, wx1 in [("Left", 1.000, 2.000), ("Right", 6.000, 7.000)]:
        ww, wh = wx1 - wx0, WZ1 - WZ0
        add_glaz_part((wx0, FR_Y0, WZ0), (w_fw, FR_D, wh), f"Win_{side}_Frame_L")
        add_glaz_part((wx1 - w_fw, FR_Y0, WZ0), (w_fw, FR_D, wh), f"Win_{side}_Frame_R")
        add_glaz_part((wx0 + w_fw, FR_Y0, WZ0), (ww - 2*w_fw, FR_D, w_fw), f"Win_{side}_Frame_Bot")
        add_glaz_part((wx0 + w_fw, FR_Y0, WZ1 - w_fw), (ww - 2*w_fw, FR_D, w_fw), f"Win_{side}_Frame_Top")
        sx0, sx1, sz0, sz1 = wx0 + w_fw + 0.003, wx1 - w_fw - 0.003, WZ0 + w_fw + 0.003, WZ1 - w_fw - 0.003
        add_glaz_part((sx0, sash_y0, sz0), (w_sw, sash_d, sz1 - sz0), f"Win_{side}_Sash_L")
        add_glaz_part((sx1 - w_sw, sash_y0, sz0), (w_sw, sash_d, sz1 - sz0), f"Win_{side}_Sash_R")
        add_glaz_part((sx0 + w_sw, sash_y0, sz0), (sx1 - sx0 - 2*w_sw, sash_d, w_sw), f"Win_{side}_Sash_Bot")
        add_glaz_part((sx0 + w_sw, sash_y0, sz1 - w_sw), (sx1 - sx0 - 2*w_sw, sash_d, w_sw), f"Win_{side}_Sash_Top")
        add_glass((sx0 + w_sw, GL_Y0, sz0 + w_sw), (sx1 - sx0 - 2*w_sw, GL_D, sz1 - sz0 - 2*w_sw), f"Win_{side}_Glass_PartK")
        add_glaz_part(((wx0 + wx1)/2 - 0.250, FR_Y0 - 0.014, WZ1 - 0.042), (0.500, 0.014, 0.024), f"Win_{side}_TrickleVent", c_vent)
        add_reveal_liner(wx0, wx1, WZ0, WZ1, f"Win_{side}", include_bottom=True)

    CZ0, CZ1, CL_Y0, CL_D, CL_GL_Y0, cl_fw = Z_CLER_B, Z_CLER_T, 0.070, 0.062, 0.088, 0.045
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

    # PHASE 4: EXT OSB3, 50mm PIR, BATTENS & CLADDING
    FRONT_OPENINGS = [
        (1.000, 2.000, 0.426, 2.331), (3.000, 5.000, 0.231, 2.331), (6.000, 7.000, 0.426, 2.331),
        (0.650, 2.650, Z_CLER_B, Z_CLER_T), (3.000, 5.000, Z_CLER_B, Z_CLER_T), (5.350, 7.350, Z_CLER_B, Z_CLER_T),
    ]
    Z_EXT_BOT = Z_PEST_T
    c_osb_ext, c_pir_ext, c_batten = (0.76, 0.62, 0.40, 1.0), (0.93, 0.87, 0.60, 1.0), (0.80, 0.67, 0.46, 1.0)
    c_cedar_base = (0.651, 0.431, 0.220)

    def build_front_layer(x0, x1, y0, y1, z_bot, prefix, color, layer):
        z_top = z_joist_top((y0 + y1) / 2.0)
        for i, (px0, px1, pz0, pz1) in enumerate(subtract_holes_2d([(x0, x1, z_bot, z_top)], FRONT_OPENINGS), start=1):
            add_box((px0, y0, pz0), (px1 - px0, y1 - y0, pz1 - pz0), f"{prefix}_{i:02d}", color, layer)

    Y_EXT_OSB_R0, Y_EXT_OSB_R1 = STR_Y1, round(STR_Y1 + 0.012, 4)
    Y_EXT_PIR_R0, Y_EXT_PIR_R1 = Y_EXT_OSB_R1, round(Y_EXT_OSB_R1 + 0.050, 4)
    Y_EXT_VB_R0,  Y_EXT_VB_R1  = Y_EXT_PIR_R1, round(Y_EXT_PIR_R1 + 0.025, 4)
    Y_EXT_HB_R0,  Y_EXT_HB_R1  = Y_EXT_VB_R1,  round(Y_EXT_VB_R1 + 0.025, 4)
    Y_EXT_STL_R0, Y_EXT_STL_R1 = round(EXT_D - 0.033, 4), round(EXT_D - 0.018, 4)

    build_front_layer(0.133, 7.867, 0.120, 0.132, Z_EXT_BOT, "ExtOSB_Front", c_osb_ext, L_EXT_OSB)
    raked_x(0.133, 7.867, Y_EXT_OSB_R0, Y_EXT_OSB_R1, Z_EXT_BOT, Z_EXT_BOT, z_joist_top(Y_EXT_OSB_R0), z_joist_top(Y_EXT_OSB_R1), "ExtOSB_Rear", c_osb_ext, L_EXT_OSB)
    raked_x(0.133, 0.145, 0.132, STR_Y1, Z_EXT_BOT, Z_EXT_BOT, z_joist_top(0.132), z_joist_top(STR_Y1), "ExtOSB_Left", c_osb_ext, L_EXT_OSB)
    raked_x(7.855, 7.867, 0.132, STR_Y1, Z_EXT_BOT, Z_EXT_BOT, z_joist_top(0.132), z_joist_top(STR_Y1), "ExtOSB_Right", c_osb_ext, L_EXT_OSB)

    build_front_layer(0.083, 7.917, 0.070, 0.120, Z_EXT_BOT, "ExtPIR_Front", c_pir_ext, L_EXT_PIR)
    raked_x(0.083, 7.917, Y_EXT_PIR_R0, Y_EXT_PIR_R1, Z_EXT_BOT, Z_EXT_BOT, z_joist_top(Y_EXT_PIR_R0), z_joist_top(Y_EXT_PIR_R1), "ExtPIR_Rear", c_pir_ext, L_EXT_PIR)
    raked_x(0.083, 0.133, 0.120, Y_EXT_OSB_R1, Z_EXT_BOT, Z_EXT_BOT, z_joist_top(0.120), z_joist_top(Y_EXT_OSB_R1), "ExtPIR_Left", c_pir_ext, L_EXT_PIR)
    raked_x(7.867, 7.917, 0.120, Y_EXT_OSB_R1, Z_EXT_BOT, Z_EXT_BOT, z_joist_top(0.120), z_joist_top(Y_EXT_OSB_R1), "ExtPIR_Right", c_pir_ext, L_EXT_PIR)

    bw_b, bt_b = 0.050, 0.025
    front_vb_xs = sorted([0.110, 0.625, 0.975, 1.500, 2.025, 2.675, 2.975, 4.000, 5.025, 5.325, 5.975, 6.500, 7.025, 7.375, 7.890])
    z_fvb_top = z_joist_top(0.0575)
    for idx, xc in enumerate(front_vb_xs, start=1):
        for si, (px0, px1, pz0, pz1) in enumerate(subtract_holes_2d([(xc - bw_b/2, xc + bw_b/2, Z_EXT_BOT, z_fvb_top)], FRONT_OPENINGS), start=1):
            add_box((px0, 0.045, pz0), (px1 - px0, bt_b, pz1 - pz0), f"BattenV_Front_{idx:02d}_{si}", c_batten, L_BATTENS)
    z_rvb_top = z_joist_top(Y_EXT_VB_R0 + 0.013)
    for idx, xc in enumerate([0.108] + rear_stud_centres + [7.892], start=1):
        add_box((xc - bw_b/2, Y_EXT_VB_R0, Z_EXT_BOT), (bw_b, bt_b, z_rvb_top - Z_EXT_BOT), f"BattenV_Rear_{idx:02d}", c_batten, L_BATTENS)
    side_vb_ys = [0.100] + side_stud_centres + [round(EXT_D - 0.120, 4)]
    for sname, bx0 in [("Left", 0.058), ("Right", 7.917)]:
        for idx, yc in enumerate(side_vb_ys, start=1):
            y0, y1 = yc - bw_b/2, yc + bw_b/2
            raked_x(bx0, bx0 + bt_b, y0, y1, Z_EXT_BOT, Z_EXT_BOT, z_joist_top(y0), z_joist_top(y1), f"BattenV_{sname}_{idx:02d}", c_batten, L_BATTENS)

    hb_front_zs = [0.078, 0.400, 1.000, 1.600, 2.200, (Z_LHEAD + Z_CLER_B)/2.0, z_joist_top(0.032) - 0.050]
    for idx, zc in enumerate(hb_front_zs, start=1):
        for si, (px0, px1, pz0, pz1) in enumerate(subtract_holes_2d([(0.033, 7.967, zc - bw_b/2, zc + bw_b/2)], FRONT_OPENINGS), start=1):
            add_box((px0, 0.020, pz0), (px1 - px0, bt_b, pz1 - pz0), f"BattenH_Front_{idx}_{si}", c_batten, L_BATTENS)
    hb_rear_zs = [0.078] + [round(0.600 * k, 3) for k in range(1, int((z_rvb_top - 0.15) // 0.600) + 1)] + [round(z_rvb_top - 0.035, 3)]
    for idx, zc in enumerate(hb_rear_zs, start=1):
        add_box((0.033, Y_EXT_HB_R0, zc - bw_b/2), (7.934, bt_b, bw_b), f"BattenH_Rear_{idx}", c_batten, L_BATTENS)
    for sname, bx0 in [("Left", 0.033), ("Right", 7.942)]:
        for idx, zc in enumerate(hb_rear_zs[:-1], start=1):
            add_box((bx0, 0.045, zc - bw_b/2), (bt_b, Y_EXT_HB_R0 - 0.045, bw_b), f"BattenH_{sname}_{idx}", c_batten, L_BATTENS)
        raked_x(bx0, bx0 + bt_b, 0.045, Y_EXT_HB_R0, z_joist_top(0.045) - bw_b, z_joist_top(Y_EXT_HB_R0) - bw_b, z_joist_top(0.045), z_joist_top(Y_EXT_HB_R0), f"BattenH_{sname}_TopRaked", c_batten, L_BATTENS)

    # Front Western Red Cedar
    board_w, z_cedar_top = 0.125, z_joist_top(0.010)
    tone_offsets = [-0.030, 0.015, -0.010, 0.025, 0.000, -0.020, 0.010]
    for bi in range(64):
        bx0, bx1 = round(bi * board_w, 4), round(min((bi + 1) * board_w, 8.000), 4)
        dt = tone_offsets[bi % len(tone_offsets)]
        col = (max(0.0, min(1.0, c_cedar_base[0] + dt)), max(0.0, min(1.0, c_cedar_base[1] + dt * 0.7)), max(0.0, min(1.0, c_cedar_base[2] + dt * 0.4)), 1.0)
        for si, (px0, px1, pz0, pz1) in enumerate(subtract_holes_2d([(bx0, bx1, Z_EXT_BOT, z_cedar_top)], FRONT_OPENINGS), start=1):
            add_box((px0, 0.000, pz0), (px1 - px0, 0.020, pz1 - pz0), f"Cedar_Board_{bi+1:02d}_{si}", col, L_CLAD_CEDAR)

    # Left, Right & Rear Steel Cladding
    raked_x(0.018, 0.033, 0.020, EXT_D, Z_EXT_BOT, Z_EXT_BOT, z_joist_top(0.020), z_joist_top(EXT_D), "SteelClad_Left_Pan", c_anth, L_CLAD_STEEL)
    raked_x(7.967, 7.982, 0.020, EXT_D, Z_EXT_BOT, Z_EXT_BOT, z_joist_top(0.020), z_joist_top(EXT_D), "SteelClad_Right_Pan", c_anth, L_CLAD_STEEL)
    rib_pitch, rib_w, y_rib, r_idx = 0.200, 0.075, 0.120, 1
    while y_rib < EXT_D - 0.040:
        ry0, ry1 = y_rib - rib_w/2, y_rib + rib_w/2
        raked_x(0.000, 0.018, ry0, ry1, Z_EXT_BOT, Z_EXT_BOT, z_joist_top(ry0), z_joist_top(ry1), f"SteelClad_Left_Rib_{r_idx:02d}", c_anth, L_CLAD_STEEL)
        raked_x(7.982, 8.000, ry0, ry1, Z_EXT_BOT, Z_EXT_BOT, z_joist_top(ry0), z_joist_top(ry1), f"SteelClad_Right_Rib_{r_idx:02d}", c_anth, L_CLAD_STEEL)
        y_rib += rib_pitch; r_idx += 1
    z_rclad_top = z_joist_top(EXT_D - 0.017)
    add_box((0.033, Y_EXT_STL_R0, Z_EXT_BOT), (7.934, 0.015, z_rclad_top - Z_EXT_BOT), "SteelClad_Rear_Pan", c_anth, L_CLAD_STEEL)
    x_rib, r_idx = 0.133, 1
    while x_rib < 7.930:
        add_box((x_rib - rib_w/2, Y_EXT_STL_R1, Z_EXT_BOT), (rib_w, 0.018, z_rclad_top - Z_EXT_BOT), f"SteelClad_Rear_Rib_{r_idx:02d}", c_anth, L_CLAD_STEEL)
        x_rib += rib_pitch; r_idx += 1
    for name, cx0 in [("SteelClad_CornerFlashing_RearL", 0.000), ("SteelClad_CornerFlashing_RearR", 7.967)]:
        add_box((cx0, Y_EXT_STL_R0, Z_EXT_BOT), (0.033, 0.033, z_rclad_top - Z_EXT_BOT), name, c_anth, L_CLAD_STEEL)

    # PHASE 5: KINGSPAN ROOF PANELS, 220mm FASCIA/VERGE & 110mm REAR GUTTER
    c_ks_liner, c_trim, c_gutter = (0.92, 0.92, 0.90, 1.0), (0.145, 0.155, 0.172, 1.0), (0.10, 0.10, 0.11, 1.0)
    Y_ROOF_0, Y_ROOF_1 = 0.000, round(EXT_D + 0.045, 4)
    for pi in range(8):
        px0, px1 = float(pi), float(pi + 1)
        raked_x(px0, px1, Y_ROOF_0, Y_ROOF_1, z_joist_top(Y_ROOF_0), z_joist_top(Y_ROOF_1), z_joist_top(Y_ROOF_0) + 0.003, z_joist_top(Y_ROOF_1) + 0.003, f"Kingspan_KS1000RW_Liner_{pi+1:02d}", c_ks_liner, L_ROOF_PAN)
        raked_x(px0, px1, Y_ROOF_0, Y_ROOF_1, z_joist_top(Y_ROOF_0) + 0.003, z_joist_top(Y_ROOF_1) + 0.003, z_joist_top(Y_ROOF_0) + 0.120, z_joist_top(Y_ROOF_1) + 0.120, f"Kingspan_KS1000RW_Core_{pi+1:02d}", c_anth, L_ROOF_PAN)
        for ci, offset in enumerate([0.167, 0.500, 0.833], start=1):
            cx, dy = px0 + offset, Y_ROOF_1 - Y_ROOF_0
            dz = ROOF_SLOPE * dy
            z0_b, z0_t = z_joist_top(Y_ROOF_0) + 0.120, z_roof_top(Y_ROOF_0)
            gc = prism([(cx - 0.036, Y_ROOF_0, z0_b), (cx + 0.036, Y_ROOF_0, z0_b), (cx + 0.018, Y_ROOF_0, z0_t), (cx - 0.018, Y_ROOF_0, z0_t)], (0.0, dy, dz), name=f"Kingspan_Crown_P{pi+1:02d}_R{ci}", color=c_anth)
            gc.layer = L_ROOF_PAN

    FASCIA_D, TRIM_T, CAP_W, CAP_T = 0.220, 0.012, 0.065, 0.004
    add_box((-TRIM_T, -TRIM_T, MAX_H - FASCIA_D), (8.000 + 2*TRIM_T, TRIM_T, FASCIA_D), "Roof_Fascia_Front_220mm", c_trim, L_ROOF_TRIM)
    raked_x(-TRIM_T, 8.000 + TRIM_T, -TRIM_T, CAP_W, z_roof_top(0.0) - CAP_T, z_roof_top(CAP_W) - CAP_T, z_roof_top(0.0), z_roof_top(CAP_W), "Roof_Fascia_Front_TopCap", c_trim, L_ROOF_TRIM)
    for sname, vx0, vx1, cap_x0, cap_x1 in [("Left", -TRIM_T, 0.000, 0.000, CAP_W), ("Right", 8.000, 8.000 + TRIM_T, 8.000 - CAP_W, 8.000)]:
        raked_x(vx0, vx1, Y_ROOF_0, Y_ROOF_1, z_roof_top(Y_ROOF_0) - FASCIA_D, z_roof_top(Y_ROOF_1) - FASCIA_D, z_roof_top(Y_ROOF_0), z_roof_top(Y_ROOF_1), f"Roof_Verge_{sname}_220mm", c_trim, L_ROOF_TRIM)
        raked_x(cap_x0, cap_x1, Y_ROOF_0, Y_ROOF_1, z_roof_top(Y_ROOF_0) - CAP_T, z_roof_top(Y_ROOF_1) - CAP_T, z_roof_top(Y_ROOF_0), z_roof_top(Y_ROOF_1), f"Roof_Verge_{sname}_TopCap", c_trim, L_ROOF_TRIM)
    z_eaves_u = z_joist_top(Y_ROOF_1)
    add_box((0.000, EXT_D, z_eaves_u - 0.045), (8.000, 0.006, 0.045), "Roof_Rear_EavesClosure", c_trim, L_ROOF_TRIM)

    GUT_Y0, GUT_Y1, GUT_T = EXT_D, round(EXT_D + 0.110, 4), 0.004
    GUT_Z1 = z_eaves_u - 0.008
    GUT_Z0 = GUT_Z1 - 0.075
    for name, pos, sz in [
        ("Gutter_Rear_Base", (0.000, GUT_Y0, GUT_Z0), (8.000, GUT_Y1 - GUT_Y0, GUT_T)),
        ("Gutter_Rear_InnerWall", (0.000, GUT_Y0, GUT_Z0 + GUT_T), (8.000, GUT_T, GUT_Z1 - GUT_Z0 - GUT_T)),
        ("Gutter_Rear_OuterWall", (0.000, GUT_Y1 - GUT_T, GUT_Z0 + GUT_T), (8.000, GUT_T, GUT_Z1 - GUT_Z0 - GUT_T)),
        ("Gutter_Rear_StopEnd_L", (0.000, GUT_Y0, GUT_Z0), (GUT_T, GUT_Y1 - GUT_Y0, GUT_Z1 - GUT_Z0)),
        ("Gutter_Rear_StopEnd_R", (8.000 - GUT_T, GUT_Y0, GUT_Z0), (GUT_T, GUT_Y1 - GUT_Y0, GUT_Z1 - GUT_Z0)),
        ("Gutter_Downpipe_RearLeft", (0.120, EXT_D + 0.020, 0.050), (0.068, 0.068, GUT_Z0 - 0.050)),
    ]:
        add_box(pos, sz, name, c_gutter, L_GUTTER)
    for bi in range(11):
        bx = min(0.050 + bi * 0.790, 7.950)
        add_box((bx - 0.012, GUT_Y0, GUT_Z0 - 0.008), (0.024, GUT_Y1 - GUT_Y0, 0.008), f"Gutter_Bracket_{bi+1:02d}", c_gutter, L_GUTTER)

    # PHASE 6: VCL, VERTICAL 18mm INTERNAL OSB3 SHEETS (2-TIER ABOVE 2.44m), SKIRTING
    c_vcl_rgb = (0.50, 0.78, 0.90)
    c_osb_int, c_osb_rev, c_skirt = (0.784, 0.635, 0.431, 1.0), (0.745, 0.595, 0.395, 1.0), (0.85, 0.76, 0.59, 1.0)
    def add_vcl(pos, size, name):
        g = box(pos, size, name=name, color=(c_vcl_rgb[0], c_vcl_rgb[1], c_vcl_rgb[2], 1.0))
        g.material = {"color": c_vcl_rgb, "opacity": 0.45}
        g.layer = L_VCL
    vcl_t = 0.0005
    for i, (px0, px1, pz0, pz1) in enumerate(subtract_holes_2d([(0.251, 7.749, Z_FFL, z_joist_bot(0.238))], FRONT_OPENINGS), start=1):
        add_vcl((px0, 0.2375, pz0), (px1 - px0, vcl_t, pz1 - pz0), f"VCL_Front_{i:02d}")
    add_vcl((0.251, RW_Y0, Z_FFL), (7.498, vcl_t, z_joist_bot(RW_Y0) - Z_FFL), "VCL_Rear")
    for sname, vx0 in [("Left", 0.2505), ("Right", 7.7490)]:
        g = raked_x(vx0, vx0 + vcl_t, 0.238, RW_Y0, Z_FFL, Z_FFL, z_joist_bot(0.238), z_joist_bot(RW_Y0), f"VCL_{sname}", (c_vcl_rgb[0], c_vcl_rgb[1], c_vcl_rgb[2], 1.0), L_VCL)
        g.material = {"color": c_vcl_rgb, "opacity": 0.45}

    Z_TIER = Z_FFL + 2.440  # 2.671 m standard 8x4 sheet seam
    z_fosb_top = z_joist_bot(0.247)
    for si, (sx0, sx1) in enumerate(vertical_sheet_spans(0.251, 7.749), start=1):
        z_bands = [(Z_FFL, min(Z_TIER, z_fosb_top))] + ([(Z_TIER, z_fosb_top)] if z_fosb_top > Z_TIER + 0.05 else [])
        for ti, (zb, zt) in enumerate(z_bands, start=1):
            for pi, (px0, px1, pz0, pz1) in enumerate(subtract_holes_2d([(sx0, sx1, zb, zt)], FRONT_OPENINGS), start=1):
                add_box((px0, 0.238, pz0), (px1 - px0, OSB_T, pz1 - pz0), f"IntOSB_Front_S{si:02d}_T{ti}_P{pi}", c_osb_int, L_INT_OSB)
    z_rosb_top = z_joist_bot(INT_Y1 + 0.009)
    for si, (sx0, sx1) in enumerate(vertical_sheet_spans(0.251, 7.749), start=1):
        z_bands = [(Z_FFL, min(Z_TIER, z_rosb_top))] + ([(Z_TIER, z_rosb_top)] if z_rosb_top > Z_TIER + 0.05 else [])
        for ti, (zb, zt) in enumerate(z_bands, start=1):
            add_box((sx0, INT_Y1, zb), (sx1 - sx0, OSB_T, zt - zb), f"IntOSB_Rear_S{si:02d}_T{ti}", c_osb_int, L_INT_OSB)
    for sname, wx0 in [("Left", 0.251), ("Right", 7.731)]:
        for si, (sy0, sy1) in enumerate(vertical_sheet_spans(INT_Y0, INT_Y1), start=1):
            zt0, zt1 = z_joist_bot(sy0), z_joist_bot(sy1)
            if max(zt0, zt1) > Z_TIER + 0.05:
                raked_x(wx0, wx0 + OSB_T, sy0, sy1, Z_FFL, Z_FFL, min(Z_TIER, zt0), min(Z_TIER, zt1), f"IntOSB_{sname}_S{si:02d}_T1", c_osb_int, L_INT_OSB)
                raked_x(wx0, wx0 + OSB_T, sy0, sy1, min(Z_TIER, zt0), min(Z_TIER, zt1), zt0, zt1, f"IntOSB_{sname}_S{si:02d}_T2", c_osb_int, L_INT_OSB)
            else:
                raked_x(wx0, wx0 + OSB_T, sy0, sy1, Z_FFL, Z_FFL, zt0, zt1, f"IntOSB_{sname}_S{si:02d}", c_osb_int, L_INT_OSB)

    rev_t = 0.015
    for idx, (ox0, ox1, oz0, oz1) in enumerate(FRONT_OPENINGS, start=1):
        oz_top = min(oz1, z_fosb_top)
        ry0 = 0.132 if oz0 > 2.400 else 0.140
        rd = INT_Y0 - ry0
        add_box((ox0, ry0, oz0), (rev_t, rd, oz_top - oz0), f"IntOSB_Reveal_{idx}_JambL", c_osb_rev, L_INT_OSB)
        add_box((ox1 - rev_t, ry0, oz0), (rev_t, rd, oz_top - oz0), f"IntOSB_Reveal_{idx}_JambR", c_osb_rev, L_INT_OSB)
        if oz1 < z_fosb_top:
            add_box((ox0 + rev_t, ry0, oz1 - rev_t), (ox1 - ox0 - 2*rev_t, rd, rev_t), f"IntOSB_Reveal_{idx}_Head", c_osb_rev, L_INT_OSB)
        if oz0 > Z_FFL + 0.010:
            add_box((ox0 + rev_t, ry0, oz0), (ox1 - ox0 - 2*rev_t, rd + 0.015, rev_t), f"IntOSB_Reveal_{idx}_SillBoard", c_osb_rev, L_INT_OSB)

    # PHASE 7: FULL-HEIGHT BACK-LEFT BATHROOM PARTITION & UPGRADED 838mm POCKET DOOR
    BATH_X0, BATH_X1 = INT_X0, 2.369
    BATH_Y0, BATH_Y1 = round(INT_Y1 - 1.200, 4), INT_Y1
    FP_OSB_OUT0, FP_OSB_OUT1 = round(BATH_Y0 - 0.142, 4), round(BATH_Y0 - 0.124, 4)
    FP_STUD0,    FP_STUD1    = FP_OSB_OUT1, round(BATH_Y0 - 0.018, 4)
    FP_OSB_IN0,  FP_OSB_IN1  = FP_STUD1, BATH_Y0
    RP_OSB_IN0,  RP_OSB_IN1  = 2.369, 2.387
    RP_STUD0,    RP_STUD1    = 2.387, 2.493
    RP_OSB_OUT0, RP_OSB_OUT1 = 2.493, 2.511

    SK_T, SK_H, SK_Z0 = 0.018, 0.145, Z_FFL
    for sname, spos, ssize in [
        ("Skirting_Front_Left",    (INT_X0, INT_Y0, SK_Z0), (3.000 - INT_X0, SK_T, SK_H)),
        ("Skirting_Front_Right",   (5.000,  INT_Y0, SK_Z0), (INT_X1 - 5.000, SK_T, SK_H)),
        ("Skirting_Rear_Bathroom", (INT_X0, INT_Y1 - SK_T, SK_Z0), (2.369 - INT_X0, SK_T, SK_H)),
        ("Skirting_Rear_MainRoom", (2.511,  INT_Y1 - SK_T, SK_Z0), (INT_X1 - 2.511, SK_T, SK_H)),
        ("Skirting_Left_MainRoom", (INT_X0, INT_Y0 + SK_T, SK_Z0), (SK_T, FP_OSB_OUT0 - (INT_Y0 + SK_T), SK_H)),
        ("Skirting_Left_Bathroom", (INT_X0, BATH_Y0,       SK_Z0), (SK_T, (INT_Y1 - SK_T) - BATH_Y0, SK_H)),
        ("Skirting_Right_Full",    (INT_X1 - SK_T, INT_Y0 + SK_T, SK_Z0), (SK_T, (INT_Y1 - SK_T) - (INT_Y0 + SK_T), SK_H)),
    ]:
        add_box(spos, ssize, sname, c_skirt, L_SKIRT)

    # 838 mm (2'9") Part M4(1) Pocket Door EVERYWHERE: 373mm svc + 889mm cassette + 838mm doorway = 2100mm
    SRV_X1, PD_X0, PD_X1 = 0.642, 1.531, 2.369
    PD_Z0, PD_Z1, TRK_Z1 = Z_FFL, Z_FFL + 1.981, Z_FFL + 1.981 + 0.080
    c_p_stud, c_cassette, c_door_lf, c_jamb_tr, c_pull = (0.72, 0.76, 0.81, 1.0), (0.50, 0.55, 0.60, 1.0), (0.82, 0.72, 0.56, 1.0), (0.75, 0.64, 0.48, 1.0), (0.78, 0.80, 0.83, 1.0)

    add_box((RP_STUD0, FP_STUD0, Z_FFL), (STUD_D, BATH_Y1 - FP_STUD0, TRACK_H), "PartRight_BotTrack", c_p_stud, L_PART_LGSF)
    raked_x(RP_STUD0, RP_STUD1, FP_STUD0, BATH_Y1, z_joist_bot(FP_STUD0) - TRACK_H, z_joist_bot(BATH_Y1) - TRACK_H, z_joist_bot(FP_STUD0), z_joist_bot(BATH_Y1), "PartRight_TopTrack_Raked", c_p_stud, L_PART_LGSF)
    for idx, (sy0, sy1) in enumerate([(FP_STUD0, FP_STUD0 + STUD_W), (FP_STUD1 - STUD_W, FP_STUD1), (BATH_Y0 + 0.416, BATH_Y0 + 0.466), (BATH_Y0 + 0.971, BATH_Y0 + 1.021), (BATH_Y1 - STUD_W, BATH_Y1)], start=1):
        raked_x(RP_STUD0, RP_STUD1, sy0, sy1, Z_BTR_T, Z_BTR_T, z_joist_bot(sy0) - TRACK_H, z_joist_bot(sy1) - TRACK_H, f"PartRight_Stud_{idx:02d}", c_p_stud, L_PART_LGSF)

    z_fp_b0, z_fp_b1 = z_joist_bot(FP_STUD0), z_joist_bot(FP_STUD1)
    z_fp_t0, z_fp_t1 = z_fp_b0 - TRACK_H, z_fp_b1 - TRACK_H
    add_box((BATH_X0, FP_STUD0, Z_FFL), (SRV_X1 - BATH_X0, STUD_D, TRACK_H), "PartFront_BotTrack_ServiceWall", c_p_stud, L_PART_LGSF)
    raked_x(BATH_X0, RP_STUD0, FP_STUD0, FP_STUD1, z_fp_t0, z_fp_t1, z_fp_b0, z_fp_b1, "PartFront_TopTrack", c_p_stud, L_PART_LGSF)
    for idx, (sx0, sx1) in enumerate([(BATH_X0, BATH_X0 + STUD_W), (SRV_X1 - STUD_W, SRV_X1)], start=1):
        raked_x(sx0, sx1, FP_STUD0, FP_STUD1, Z_BTR_T, Z_BTR_T, z_fp_t0, z_fp_t1, f"PartFront_ServiceStud_{idx:02d}", c_p_stud, L_PART_LGSF)
    for idx, xc in enumerate([0.892, 1.292, 1.692, 2.092], start=1):
        raked_x(xc - STUD_W/2, xc + STUD_W/2, FP_STUD0, FP_STUD1, TRK_Z1, TRK_Z1, z_fp_t0, z_fp_t1, f"PartFront_HeaderCripple_{idx:02d}", c_p_stud, L_PART_LGSF)

    add_box((SRV_X1, FP_STUD0, PD_Z1), (RP_STUD0 - SRV_X1, STUD_D, TRK_Z1 - PD_Z1), "PocketDoor_TrackHeader", c_cassette, L_POCKET)
    rail_t = 0.028
    for side_lbl, ry0 in [("MainSide", FP_STUD0), ("BathSide", FP_STUD1 - rail_t)]:
        for pi, px0 in enumerate([SRV_X1, SRV_X1 + 0.424, PD_X0 - 0.040], start=1):
            add_box((px0, ry0, Z_FFL), (0.040, rail_t, PD_Z1 - Z_FFL), f"PocketCassette_{side_lbl}_Post_{pi}", c_cassette, L_POCKET)
        for hi, hz in enumerate([0.350, 0.900, 1.450, 2.000], start=1):
            add_box((SRV_X1 + 0.040, ry0, hz), ((PD_X0 - 0.040) - (SRV_X1 + 0.040), rail_t, 0.040), f"PocketCassette_{side_lbl}_Rail_{hi}", c_cassette, L_POCKET)

    add_box((RP_OSB_IN0, FP_OSB_OUT0, PD_Z0), (0.018, 0.142, PD_Z1 - PD_Z0), "PocketDoor_ClosingJamb", c_jamb_tr, L_POCKET)
    add_box((PD_X0, FP_OSB_OUT0, PD_Z1 - 0.018), (PD_X1 - PD_X0, 0.142, 0.018), "PocketDoor_HeadLining", c_jamb_tr, L_POCKET)

    door_t = 0.040
    door_y0 = (FP_STUD0 + FP_STUD1 - door_t) / 2.0
    door_x0 = PD_X0 - 0.419
    lead_x = door_x0 + 0.838
    for name, pos, sz, col in [
        ("PocketDoor_Leaf_838x1981", (door_x0, door_y0, PD_Z0 + 0.010), (0.838, door_t, 1.981 - 0.014), c_door_lf),
        ("PocketDoor_FlushPull_Main", (lead_x - 0.100, door_y0 - 0.002, 1.150), (0.045, 0.004, 0.120), c_pull),
        ("PocketDoor_FlushPull_Bath", (lead_x - 0.100, door_y0 + door_t - 0.002, 1.150), (0.045, 0.004, 0.120), c_pull),
        ("PocketDoor_EdgePull", (lead_x - 0.002, door_y0 + 0.012, 1.175), (0.004, 0.016, 0.070), c_pull),
    ]:
        add_box(pos, sz, name, col, L_POCKET)

    pd_hole_x = [(PD_X0, PD_X1, PD_Z0, PD_Z1)]
    for side_lbl, oy0, x_end in [("Main", FP_OSB_OUT0, RP_OSB_OUT1), ("Bath", FP_OSB_IN0, BATH_X1)]:
        zt0, zt1 = z_joist_bot(oy0), z_joist_bot(oy0 + OSB_T)
        for si, (sx0, sx1) in enumerate(vertical_sheet_spans(BATH_X0, x_end), start=1):
            for pi, (px0, px1, pz0, pz1) in enumerate(subtract_holes_2d([(sx0, sx1, Z_FFL, max(zt0, zt1))], pd_hole_x), start=1):
                raked_x(px0, px1, oy0, oy0 + OSB_T, pz0, pz0, min(pz1, zt0), min(pz1, zt1), f"PartFront_OSB_{side_lbl}_S{si:02d}_P{pi}", c_osb_int, L_PART_OSB)
    for si, (sy0, sy1) in enumerate(vertical_sheet_spans(FP_OSB_OUT1, BATH_Y1), start=1):
        raked_x(RP_OSB_OUT0, RP_OSB_OUT1, sy0, sy1, Z_FFL, Z_FFL, z_joist_bot(sy0), z_joist_bot(sy1), f"PartRight_OSB_Main_S{si:02d}", c_osb_int, L_PART_OSB)
    raked_x(RP_OSB_IN0, RP_OSB_IN1, BATH_Y0, BATH_Y1, Z_FFL, Z_FFL, z_joist_bot(BATH_Y0), z_joist_bot(BATH_Y1), "PartRight_OSB_Bath_S01", c_osb_int, L_PART_OSB)

    for sname, spos, ssize in [
        ("Skirting_PartFront_Main_L", (INT_X0 + SK_T, FP_OSB_OUT0 - SK_T, SK_Z0), (PD_X0 - (INT_X0 + SK_T), SK_T, SK_H)),
        ("Skirting_PartFront_Main_R", (PD_X1, FP_OSB_OUT0 - SK_T, SK_Z0), ((RP_OSB_OUT1 + SK_T) - PD_X1, SK_T, SK_H)),
        ("Skirting_PartFront_Bath_L", (INT_X0 + SK_T, BATH_Y0, SK_Z0), (PD_X0 - (INT_X0 + SK_T), SK_T, SK_H)),
        ("Skirting_PartRight_Main",   (RP_OSB_OUT1, FP_OSB_OUT0, SK_Z0), (SK_T, (INT_Y1 - SK_T) - FP_OSB_OUT0, SK_H)),
        ("Skirting_PartRight_Bath",   (RP_OSB_IN0 - SK_T, BATH_Y0, SK_Z0), (SK_T, (INT_Y1 - SK_T) - BATH_Y0, SK_H)),
    ]:
        add_box(spos, ssize, sname, c_skirt, L_SKIRT)

    # ==========================================================================
    # INTERNAL ARCHITECTURAL SCALE FIGURE: AVERAGE UK ADULT MALE (1755 mm / 5'9")
    # Standing on Finished Floor Level (Z = 0.231 m -> Crown Z = 1.986 m)
    # Placed in clear central circulation (X=2.55, Y=1.25) — zero clashes in both Shell & Furnished
    # ==========================================================================
    L_PERSON = ensure_layer("37_Scale_Figure_UK_Male_1755mm")

    def add_scale_person(cx=2.550, cy=1.250, z0=Z_FFL, yaw_deg=-125.0):
        rad = math.radians(yaw_deg)
        cos_a, sin_a = math.cos(rad), math.sin(rad)

        def wxy(lx, ly):
            return (cx + lx * cos_a - ly * sin_a, cy + lx * sin_a + ly * cos_a)

        def oval_pts(lx0, ly0, rx, ry, segs=20, extra_rot=0.0):
            pts = []
            ce, se = math.cos(extra_rot), math.sin(extra_rot)
            for i in range(segs):
                a = 2.0 * math.pi * i / segs
                px, py = rx * math.cos(a), ry * math.sin(a)
                pts.append(wxy(lx0 + px * ce - py * se, ly0 + px * se + py * ce))
            return pts

        c_shoe = (0.17, 0.18, 0.20, 1.0)
        c_pant = (0.21, 0.26, 0.34, 1.0)
        c_belt = (0.26, 0.17, 0.11, 1.0)
        c_shrt = (0.26, 0.43, 0.56, 1.0)
        c_skin = (0.85, 0.71, 0.59, 1.0)
        c_hair = (0.22, 0.18, 0.15, 1.0)

        # Shoes (0.000 .. 0.072 m) with natural slight toe-out
        for side, sgn in [("L", -1.0), ("R", 1.0)]:
            g = extrude(oval_pts(sgn * 0.105, 0.038, 0.049, 0.135, segs=18, extra_rot=sgn * math.radians(-8.0)),
                        z0, z0 + 0.068, name=f"ScalePerson_Shoe_{side}", color=c_shoe)
            g.layer = L_PERSON

        # Tapered Legs (0.065 .. 0.835 m)
        leg_prof = [
            (0.044, 0.065), (0.045, 0.140), (0.056, 0.310),
            (0.053, 0.480), (0.072, 0.660), (0.082, 0.835),
        ]
        for side, sgn in [("L", -1.0), ("R", 1.0)]:
            wx, wy = wxy(sgn * 0.100, 0.000)
            g = revolve(leg_prof, name=f"ScalePerson_Leg_{side}", color=c_pant, segments=18)
            move_group(g, wx, wy, z0)
            g.layer = L_PERSON

        # Smooth lofted elliptical mesh helper (for natural anatomical torso & shoulders)
        def add_loft(sections, name, color, segs=22):
            # sections: list of (z_off, lx0, ly0, rx, ry)
            m = Mesh()
            rings = []
            for z_off, lx0, ly0, rx, ry in sections:
                ring = [QVector3D(px, py, z0 + z_off) for px, py in oval_pts(lx0, ly0, rx, ry, segs=segs)]
                rings.append(ring)
            # Bottom cap
            m.add_face(list(reversed(rings[0])))
            # Side quads
            for ri in range(len(rings) - 1):
                r0, r1 = rings[ri], rings[ri + 1]
                for i in range(segs):
                    j = (i + 1) % segs
                    m.add_face([r0[i], r0[j], r1[j], r1[i]])
            # Top cap
            m.add_face(rings[-1])
            g = Group(m, name=name)
            g.material = {"color": color[:3], "opacity": 1.0}
            g.layer = L_PERSON
            groups.append(g)
            return g

        # Pelvis / Hips (0.800 .. 0.938 m) + Belt (0.935 .. 0.968 m)
        add_loft([
            (0.800, 0.0, 0.0, 0.165, 0.098),
            (0.865, 0.0, 0.0, 0.175, 0.106),
            (0.938, 0.0, 0.0, 0.166, 0.103),
        ], "ScalePerson_Pelvis", c_pant)
        add_loft([
            (0.935, 0.0, 0.0, 0.169, 0.105),
            (0.968, 0.0, 0.0, 0.168, 0.104),
        ], "ScalePerson_Belt", c_belt)

        # Smoothly Sculpted Torso -> Chest -> Sloped Shoulders -> Collar (0.965 .. 1.468 m)
        add_loft([
            (0.965, 0.0, 0.0, 0.165, 0.103),
            (1.090, 0.0, 0.0, 0.162, 0.104),
            (1.240, 0.0, 0.0, 0.188, 0.118),
            (1.375, 0.0, 0.0, 0.214, 0.108),
            (1.422, 0.0, 0.0, 0.178, 0.094),
            (1.452, 0.0, 0.0, 0.095, 0.072),
            (1.468, 0.0, 0.0, 0.068, 0.064),
        ], "ScalePerson_Torso", c_shrt)

        # Arms & Hands hanging naturally with rounded shoulder caps (0.785 .. 1.425 m)
        arm_prof = [
            (0.036, 0.945), (0.041, 1.080), (0.046, 1.240),
            (0.054, 1.365), (0.050, 1.400), (0.034, 1.418), (0.012, 1.425),
        ]
        hand_prof = [
            (0.014, 0.785), (0.032, 0.825), (0.035, 0.895), (0.033, 0.950),
        ]
        for side, sgn in [("L", -1.0), ("R", 1.0)]:
            wx, wy = wxy(sgn * 0.212, 0.004)
            ga = revolve(arm_prof, name=f"ScalePerson_Arm_{side}", color=c_shrt, segments=16)
            move_group(ga, wx, wy, z0)
            ga.layer = L_PERSON
            gh = revolve(hand_prof, name=f"ScalePerson_Hand_{side}", color=c_skin, segments=14)
            move_group(gh, wx, wy, z0)
            gh.layer = L_PERSON

        # Neck (1.435 .. 1.530 m)
        g_nk = revolve([(0.056, 1.435), (0.051, 1.530)], name="ScalePerson_Neck", color=c_skin, segments=16)
        move_group(g_nk, cx, cy, z0)
        g_nk.layer = L_PERSON

        # Head (1.522 .. 1.748 m) + Hair Cap peaking at EXACT 1.755 m (1755 mm UK male average)
        head_prof = [
            (0.025, 1.522), (0.062, 1.545), (0.078, 1.585),
            (0.087, 1.635), (0.085, 1.690), (0.068, 1.730), (0.030, 1.748),
        ]
        g_hd = revolve(head_prof, name="ScalePerson_Head", color=c_skin, segments=20)
        move_group(g_hd, cx, cy, z0)
        g_hd.layer = L_PERSON

        hair_prof = [
            (0.086, 1.675), (0.089, 1.705), (0.078, 1.735), (0.045, 1.752), (0.012, 1.755),
        ]
        hx, hy = wxy(0.0, -0.008)
        g_hr = revolve(hair_prof, name="ScalePerson_Hair", color=c_hair, segments=18)
        move_group(g_hr, hx, hy, z0)
        g_hr.layer = L_PERSON

    add_scale_person(cx=2.550, cy=round(1.250 + DY * 0.40, 4), z0=Z_FFL, yaw_deg=-125.0)

    if not furnished:
        print(f"Built UNFURNISHED {tag} shell ({len(groups)} groups, 838mm bathroom pocket door, 1755mm UK scale figure).")
        return

    # ==========================================================================
    # FURNISHED GRANNY ANNEX FIT-OUT (LAYERS 27-36) — FULL-HEIGHT PARTITIONS
    # ==========================================================================
    L_SHOWER   = ensure_layer("27_Bath_Shower_Enclosure")
    L_WC       = ensure_layer("28_Bath_WC_Suite")
    L_BASIN    = ensure_layer("29_Bath_Hand_Basin")
    L_PARTF    = ensure_layer("30_Bath_Services_PartF")
    L_BED_PART = ensure_layer("31_Bedroom_Partition_Wall")
    L_KITCHEN  = ensure_layer("32_Kitchen_Galley_2400mm")
    L_BED_FURN = ensure_layer("33_Bedroom_Furniture")
    L_LIV_FURN = ensure_layer("34_Living_Dining_Furniture")
    L_FIRE_LD2 = ensure_layer("35_PartB_Fire_Detection_LD2")
    L_DHW      = ensure_layer("36_HotWater_Unvented_80L_G3")

    # Trim skirting around bathroom fixtures, bedroom partition & kitchen
    trim_targets = {
        "Skirting_Left_Bathroom", "Skirting_Rear_Bathroom", "Skirting_PartFront_Bath_L",
        "Skirting_PartRight_Bath", "Skirting_Front_Right", "Skirting_Rear_MainRoom",
    }
    groups[:] = [g for g in groups if g.name not in trim_targets]
    WC_YC = round(BATH_Y1 - 0.480, 4)
    add_box((1.069, BATH_Y1 - SK_T, Z_FFL), (BATH_X1 - 1.069, SK_T, SK_H), "Skirting_Rear_Bathroom", c_skirt, L_SKIRT)
    add_box((1.069, BATH_Y0, Z_FFL), (1.100 - 1.069, SK_T, SK_H), "Skirting_PartFront_Bath_L1", c_skirt, L_SKIRT)
    add_box((1.500, BATH_Y0, Z_FFL), (1.531 - 1.500, SK_T, SK_H), "Skirting_PartFront_Bath_L2", c_skirt, L_SKIRT)
    add_box((BATH_X1 - SK_T, BATH_Y0, Z_FFL), (SK_T, (WC_YC - 0.180) - BATH_Y0, SK_H), "Skirting_PartRight_Bath_Front", c_skirt, L_SKIRT)
    add_box((BATH_X1 - SK_T, WC_YC + 0.180, Z_FFL), (SK_T, (BATH_Y1 - SK_T) - (WC_YC + 0.180), SK_H), "Skirting_PartRight_Bath_Rear", c_skirt, L_SKIRT)

    c_ceramic, c_seat, c_chrome, c_frame, c_vanity = (0.96, 0.96, 0.95, 1.0), (0.93, 0.93, 0.92, 1.0), (0.82, 0.85, 0.88, 1.0), (0.18, 0.19, 0.21, 1.0), (0.28, 0.30, 0.33, 1.0)
    c_cistern, c_tank, c_fan = (0.16, 0.42, 0.68, 1.0), (0.90, 0.92, 0.94, 1.0), (0.94, 0.94, 0.93, 1.0)
    c_sh_glass, c_mirror = (0.72, 0.84, 0.90), (0.76, 0.84, 0.88)

    # Bathroom Shower (1200x800)
    SH_X0, SH_X1, SH_Y0, SH_Y1, TRAY_H, RIM_W = BATH_X0, 1.069, BATH_Y0, BATH_Y1, 0.035, 0.042
    TRAY_Z1 = Z_FFL + TRAY_H
    add_box((SH_X0, SH_Y0, Z_FFL), (SH_X1 - SH_X0, SH_Y1 - SH_Y0, TRAY_H - 0.012), "Shower_Tray_Base", c_ceramic, L_SHOWER)
    add_box((SH_X0, SH_Y0, TRAY_Z1 - 0.012), (SH_X1 - SH_X0, RIM_W, 0.012), "Shower_Tray_Rim_Front", c_ceramic, L_SHOWER)
    add_box((SH_X0, SH_Y1 - RIM_W, TRAY_Z1 - 0.012), (SH_X1 - SH_X0, RIM_W, 0.012), "Shower_Tray_Rim_Rear", c_ceramic, L_SHOWER)
    add_box((SH_X0, SH_Y0 + RIM_W, TRAY_Z1 - 0.012), (RIM_W, (SH_Y1 - SH_Y0) - 2*RIM_W, 0.012), "Shower_Tray_Rim_Left", c_ceramic, L_SHOWER)
    add_box((SH_X1 - RIM_W, SH_Y0 + RIM_W, TRAY_Z1 - 0.012), (RIM_W, (SH_Y1 - SH_Y0) - 2*RIM_W, 0.012), "Shower_Tray_Rim_Right", c_ceramic, L_SHOWER)
    g_waste = revolve([(0.045, 0.000), (0.045, 0.004)], name="Shower_Waste_90mm", color=c_chrome, segments=20)
    move_group(g_waste, SH_X0 + 0.180, (SH_Y0 + SH_Y1)/2.0, TRAY_Z1 - 0.012); g_waste.layer = L_SHOWER

    ENC_H, ENC_Z0, GL_X = 1.950, TRAY_Z1, SH_X1 - 0.022
    ENC_Z1 = ENC_Z0 + ENC_H
    add_box((GL_X - 0.010, SH_Y0, ENC_Z0), (0.028, 0.024, ENC_H), "Shower_WallChannel_Front", c_frame, L_SHOWER)
    add_box((GL_X - 0.010, SH_Y1 - 0.024, ENC_Z0), (0.028, 0.024, ENC_H), "Shower_WallChannel_Rear", c_frame, L_SHOWER)
    add_box((GL_X - 0.010, SH_Y0 + 0.024, ENC_Z0), (0.028, (SH_Y1 - SH_Y0) - 0.048, 0.026), "Shower_Track_Bottom", c_frame, L_SHOWER)
    add_box((GL_X - 0.010, SH_Y0 + 0.024, ENC_Z1 - 0.032), (0.028, (SH_Y1 - SH_Y0) - 0.048, 0.032), "Shower_Track_Top", c_frame, L_SHOWER)
    for nm, gx, gy, gw in [("Shower_Glass_Fixed_8mm_PartK", GL_X - 0.006, SH_Y0 + 0.024, 0.590), ("Shower_Glass_SlidingDoor_8mm_PartK", GL_X + 0.004, SH_Y0 + 0.584, (SH_Y1 - 0.024) - (SH_Y0 + 0.584))]:
        gg = box((gx, gy, ENC_Z0 + 0.026), (0.008, gw, ENC_H - 0.058), name=nm, color=(c_sh_glass[0], c_sh_glass[1], c_sh_glass[2], 1.0))
        gg.material = {"color": c_sh_glass, "opacity": 0.28}; gg.layer = L_SHOWER
    sh_yc, val_z = (SH_Y0 + SH_Y1)/2.0, Z_FFL + 1.050
    add_box((SH_X0 + 0.055, sh_yc - 0.140, val_z - 0.022), (0.044, 0.280, 0.044), "Shower_Thermostatic_BarMixer", c_chrome, L_SHOWER)
    g_riser = revolve([(0.011, 0.0), (0.011, 0.850)], name="Shower_Riser_Rail", color=c_chrome, segments=14)
    move_group(g_riser, SH_X0 + 0.077, sh_yc, val_z + 0.022); g_riser.layer = L_SHOWER
    add_box((SH_X0 + 0.066, sh_yc - 0.011, 2.131), (0.320, 0.022, 0.022), "Shower_Overhead_Arm", c_chrome, L_SHOWER)
    g_head = revolve([(0.110, 0.000), (0.110, 0.012), (0.022, 0.024), (0.022, 0.038)], name="Shower_RainHead_220mm", color=c_chrome, segments=24)
    move_group(g_head, SH_X0 + 0.375, sh_yc, 2.095); g_head.layer = L_SHOWER

    # WC + Concealed Cistern
    WC_PROJ, WC_W, WC_H, CIS_X0, CIS_D = 0.520, 0.360, 0.420, 2.397, 0.080
    WC_X0 = BATH_X1 - WC_PROJ
    add_box((CIS_X0, WC_YC - 0.210, Z_FFL + 0.520), (CIS_D, 0.420, 0.560), "WC_Concealed_Cistern_DualFlush_4L", c_tank, L_WC)
    add_box((BATH_X1 - 0.008, WC_YC - 0.120, Z_FFL + 1.000), (0.008, 0.240, 0.160), "WC_FlushPlate_Bezel", c_chrome, L_WC)
    def d_profile_pts(x_front, x_back, y_c, half_w, segs=14):
        cx = x_front + half_w
        pts = [(x_back, y_c + half_w), (cx, y_c + half_w)]
        for i in range(1, segs):
            ang = (math.pi / 2.0) + math.pi * (i / float(segs))
            pts.append((cx + half_w * math.cos(ang), y_c + half_w * math.sin(ang)))
        pts.extend([(cx, y_c - half_w), (x_back, y_c - half_w)])
        return pts
    g_pb = extrude(d_profile_pts(WC_X0 + 0.055, BATH_X1, WC_YC, WC_W/2.0 - 0.025), Z_FFL, Z_FFL + 0.210, name="WC_Pan_Pedestal", color=c_ceramic); g_pb.layer = L_WC
    g_pt = extrude(d_profile_pts(WC_X0, BATH_X1, WC_YC, WC_W/2.0), Z_FFL + 0.210, Z_FFL + WC_H, name="WC_Pan_Bowl_520x360", color=c_ceramic); g_pt.layer = L_WC
    g_seat = extrude(d_profile_pts(WC_X0 + 0.008, BATH_X1 - 0.045, WC_YC, WC_W/2.0 - 0.006), Z_FFL + WC_H, Z_FFL + WC_H + 0.024, name="WC_SoftClose_SeatLid", color=c_seat); g_seat.layer = L_WC

    # Vanity & Hand Basin (400x260, X=1.100..1.500)
    VB_X0, VB_X1, VB_Y0, VB_Y1, VB_Z_CAB1, VB_Z_RIM = 1.100, 1.500, BATH_Y0, round(BATH_Y0 + 0.260, 4), Z_FFL + 0.760, Z_FFL + 0.820
    add_box((VB_X0 + 0.010, VB_Y0, Z_FFL), (0.380, 0.225, 0.060), "Basin_Vanity_Plinth", c_frame, L_BASIN)
    add_box((VB_X0, VB_Y0, Z_FFL + 0.060), (0.400, 0.242, 0.700), "Basin_Vanity_Carcass", c_vanity, L_BASIN)
    add_box((VB_X0 + 0.004, VB_Y0 + 0.242, Z_FFL + 0.064), (0.392, 0.018, 0.692), "Basin_Vanity_Door", (0.31, 0.33, 0.36, 1.0), L_BASIN)
    add_box((VB_X0, VB_Y0, VB_Z_CAB1), (0.400, 0.260, 0.060), "Basin_Ceramic_Top", c_ceramic, L_BASIN)
    vb_xc = (VB_X0 + VB_X1) / 2.0
    g_tap = revolve([(0.020, 0.0), (0.018, 0.125)], name="Basin_MonoMixer_Body", color=c_chrome, segments=16)
    move_group(g_tap, vb_xc, VB_Y0 + 0.036, VB_Z_RIM); g_tap.layer = L_BASIN
    add_box((vb_xc - 0.010, VB_Y0 + 0.045, VB_Z_RIM + 0.088), (0.020, 0.095, 0.014), "Basin_MonoMixer_Spout", c_chrome, L_BASIN)
    add_box((VB_X0, VB_Y0, Z_FFL + 1.020), (0.400, 0.016, 0.650), "Basin_Mirror_Frame", c_frame, L_BASIN)
    g_mir = box((VB_X0 + 0.012, VB_Y0 + 0.014, Z_FFL + 1.032), (0.376, 0.005, 0.626), name="Basin_Mirror_Glass", color=(c_mirror[0], c_mirror[1], c_mirror[2], 1.0))
    g_mir.material = {"color": c_mirror, "opacity": 0.85}; g_mir.layer = L_BASIN

    # Part F 15 L/s Extract Fan
    FAN_XC, FAN_ZC = 1.700, Z_FFL + 2.100
    add_box((FAN_XC - 0.075, BATH_Y1 - 0.035, FAN_ZC - 0.075), (0.150, 0.035, 0.150), "PartF_ExtractFan_15Ls_Int", c_fan, L_PARTF)
    add_box((FAN_XC - 0.050, BATH_Y1, FAN_ZC - 0.050), (0.100, 0.269, 0.100), "PartF_ExtractDuct_100mm", c_chrome, L_PARTF)
    add_box((FAN_XC - 0.075, EXT_D, FAN_ZC - 0.075), (0.150, 0.040, 0.150), "PartF_ExtractCowl_Ext", c_anth, L_PARTF)

    # Bedroom Partition Wall (Full-Height to Sloped Roof Joists) + Inward 838mm Door
    BP_X0, BP_X1, BP_S0, BP_S1 = 5.030, 5.130, 5.048, 5.112
    BD_Y0, BD_Y1, BD_Z0, BD_Z1 = 0.360, 1.198, Z_FFL, Z_FFL + 1.981
    K_Y0, K_Y1, K_X0 = round(INT_Y1 - 0.600, 4), INT_Y1, 2.530
    add_box((5.000, INT_Y0, Z_FFL), (BP_X0 - 5.000, SK_T, SK_H), "Skirting_Front_DoorNib", c_skirt, L_SKIRT)
    add_box((BP_X1, INT_Y0, Z_FFL), (INT_X1 - BP_X1, SK_T, SK_H), "Skirting_Front_Bedroom", c_skirt, L_SKIRT)
    add_box((BP_X1, INT_Y1 - SK_T, Z_FFL), (INT_X1 - BP_X1, SK_T, SK_H), "Skirting_Rear_Bedroom", c_skirt, L_SKIRT)
    add_box((BP_S0, INT_Y0, Z_FFL), (0.064, BD_Y0 - INT_Y0, 0.050), "BedPart_BotTrack_Front", c_p_stud, L_BED_PART)
    add_box((BP_S0, BD_Y1, Z_FFL), (0.064, INT_Y1 - BD_Y1, 0.050), "BedPart_BotTrack_Rear", c_p_stud, L_BED_PART)
    raked_x(BP_S0, BP_S1, INT_Y0, INT_Y1, z_joist_bot(INT_Y0) - 0.050, z_joist_bot(INT_Y1) - 0.050, z_joist_bot(INT_Y0), z_joist_bot(INT_Y1), "BedPart_TopTrack_Raked", c_p_stud, L_BED_PART)
    add_box((BP_S0, BD_Y0, BD_Z1), (0.064, BD_Y1 - BD_Y0, 0.060), "BedPart_DoorHeader", c_p_stud, L_BED_PART)
    bp_stud_ys = [(INT_Y0, INT_Y0 + 0.050), (BD_Y0 - 0.050, BD_Y0), (BD_Y1, BD_Y1 + 0.050)]
    y_bp = 1.600
    while y_bp < INT_Y1 - 0.300:
        bp_stud_ys.append((round(y_bp, 4), round(y_bp + 0.050, 4)))
        y_bp += 0.400
    bp_stud_ys.append((INT_Y1 - 0.050, INT_Y1))
    for idx, (sy0, sy1) in enumerate(bp_stud_ys, start=1):
        raked_x(BP_S0, BP_S1, sy0, sy1, Z_FFL + 0.050, Z_FFL + 0.050, z_joist_bot(sy0) - 0.050, z_joist_bot(sy1) - 0.050, f"BedPart_Stud_{idx:02d}", c_p_stud, L_BED_PART)
    bd_hole = [(BD_Y0, BD_Y1, BD_Z0, BD_Z1)]
    for side_lbl, ox0 in [("Living", BP_X0), ("Bedroom", BP_S1)]:
        for si, (sy0, sy1) in enumerate(vertical_sheet_spans(INT_Y0, INT_Y1), start=1):
            for pi, (py0, py1, pz0, pz1) in enumerate(subtract_holes_2d([(sy0, sy1, Z_FFL, z_joist_bot(sy0))], bd_hole), start=1):
                raked_x(ox0, ox0 + OSB_T, py0, py1, pz0, pz0, min(pz1, z_joist_bot(py0)), min(pz1, z_joist_bot(py1)), f"BedPart_OSB_{side_lbl}_S{si:02d}_P{pi}", c_osb_int, L_BED_PART)
    add_box((BP_X0 - SK_T, INT_Y0 + SK_T, Z_FFL), (SK_T, BD_Y0 - (INT_Y0 + SK_T), SK_H), "Skirting_BedPart_Living_Front", c_skirt, L_SKIRT)
    add_box((BP_X0 - SK_T, BD_Y1, Z_FFL), (SK_T, K_Y0 - BD_Y1, SK_H), "Skirting_BedPart_Living_Mid", c_skirt, L_SKIRT)
    add_box((BP_X1, INT_Y0 + SK_T, Z_FFL), (SK_T, BD_Y0 - (INT_Y0 + SK_T), SK_H), "Skirting_BedPart_Bed_Front", c_skirt, L_SKIRT)
    add_box((BP_X1, BD_Y1, Z_FFL), (SK_T, (INT_Y1 - SK_T) - BD_Y1, SK_H), "Skirting_BedPart_Bed_Rear", c_skirt, L_SKIRT)
    add_box((BP_X0 - 0.004, BD_Y0, BD_Z0), (0.108, 0.024, BD_Z1 - BD_Z0), "BedDoor_Frame_HingeJamb", c_jamb_tr, L_BED_PART)
    add_box((BP_X0 - 0.004, BD_Y1 - 0.024, BD_Z0), (0.108, 0.024, BD_Z1 - BD_Z0), "BedDoor_Frame_StrikeJamb", c_jamb_tr, L_BED_PART)
    add_box((BP_X0 - 0.004, BD_Y0 + 0.024, BD_Z1 - 0.024), (0.108, (BD_Y1 - BD_Y0) - 0.048, 0.024), "BedDoor_Frame_Head", c_jamb_tr, L_BED_PART)
    ang, px, py, dw, dt = math.radians(35.0), BP_X1, BD_Y0 + 0.024, 0.810, 0.044
    dx_l, dy_l, nx, ny = dw * math.sin(ang), dw * math.cos(ang), -dt * math.cos(ang), dt * math.sin(ang)
    g_bdoor = extrude([(px, py), (px + dx_l, py + dy_l), (px + dx_l + nx, py + dy_l + ny), (px + nx, py + ny)], BD_Z0 + 0.010, BD_Z1 - 0.026, name="BedDoor_Leaf_838_InwardSwing", color=c_door_lf); g_bdoor.layer = L_BED_PART

    # Galley Kitchen + 80L Horizontal G3 Cylinder + Living & Bedroom Furniture
    c_cab, c_cab_door, c_oak, c_oak_dk, c_black = (0.24, 0.26, 0.29, 1.0), (0.28, 0.30, 0.34, 1.0), (0.74, 0.57, 0.37, 1.0), (0.58, 0.43, 0.27, 1.0), (0.12, 0.12, 0.13, 1.0)
    c_fridge, c_tile, c_fabric, c_fabric2 = (0.34, 0.36, 0.39, 1.0), (0.91, 0.91, 0.89, 1.0), (0.34, 0.43, 0.40, 1.0), (0.38, 0.47, 0.44, 1.0)
    c_mattress, c_duvet, c_headbd, c_ward, c_alarm = (0.95, 0.94, 0.91, 1.0), (0.45, 0.52, 0.58, 1.0), (0.42, 0.44, 0.46, 1.0), (0.90, 0.89, 0.86, 1.0), (0.96, 0.96, 0.95, 1.0)

    K_Z_TOE, K_Z_CAB, K_Z_TOP = Z_FFL + 0.120, Z_FFL + 0.860, Z_FFL + 0.900
    add_box((2.511, K_Y0, Z_FFL), (0.019, 0.600, 0.900), "Kitchen_EndPanel_Left", c_cab, L_KITCHEN)
    add_box((4.930, K_Y0, Z_FFL), (BP_X0 - 4.930, 0.600, 1.980), "Kitchen_FillerPanel_Right", c_cab, L_KITCHEN)
    add_box((K_X0, K_Y0 + 0.050, Z_FFL), (1.800, 0.550, 0.120), "Kitchen_Base_Plinth", c_black, L_KITCHEN)
    add_box((K_X0, K_Y0, K_Z_CAB), (1.800, 0.600, 0.040), "Kitchen_Worktop_Oak_1800", c_oak, L_KITCHEN)
    add_box((K_X0, INT_Y1 - 0.012, K_Z_TOP), (1.800, 0.012, 0.500), "Kitchen_Splashback_Tile", c_tile, L_KITCHEN)
    for mi, mx0 in enumerate([2.530, 3.130, 3.730], start=1):
        add_box((mx0, K_Y0 + 0.020, K_Z_TOE), (0.598, 0.580, 0.740), f"Kitchen_M{mi}_Cabinet", c_cab, L_KITCHEN)
        add_box((mx0 + 0.004, K_Y0, K_Z_TOE + 0.004), (0.590, 0.020, 0.732), f"Kitchen_M{mi}_Front", c_black if mi == 3 else c_cab_door, L_KITCHEN)
    add_box((2.575, K_Y0 + 0.080, K_Z_TOP), (0.510, 0.440, 0.008), "Kitchen_Sink_StainlessRim", c_chrome, L_KITCHEN)
    add_box((3.735, K_Y0 + 0.040, K_Z_TOP), (0.590, 0.520, 0.008), "Kitchen_M3_InductionHob", c_black, L_KITCHEN)
    add_box((3.730, K_Y0 + 0.100, K_Z_TOP + 0.700), (0.600, 0.500, 0.065), "Kitchen_PartF_CookerHood_30Ls", c_chrome, L_KITCHEN)
    add_box((3.880, K_Y1 - 0.280, K_Z_TOP + 0.765), (0.300, 0.280, 0.520), "Kitchen_PartF_HoodChimney", c_chrome, L_KITCHEN)
    add_box((3.965, INT_Y1, K_Z_TOP + 1.110), (0.130, 0.269, 0.130), "Kitchen_PartF_HoodDuct_125mm", c_chrome, L_KITCHEN)
    add_box((3.950, EXT_D, K_Z_TOP + 1.100), (0.160, 0.042, 0.160), "Kitchen_PartF_HoodCowl_Ext", c_anth, L_KITCHEN)
    add_box((4.335, K_Y0 + 0.010, Z_FFL), (0.590, 0.590, 1.980), "Kitchen_M4_FridgeFreezer_Body", c_fridge, L_KITCHEN)
    add_box((2.685, INT_Y1 - 0.220, 1.630), (1.015, 0.220, 0.034), "Kitchen_Oak_WallShelf", c_oak, L_KITCHEN)

    # 80L Horizontal G3 Cylinder & Safety Group (Z = 1.880..2.386, rear wall)
    c_cyl, c_copper, c_insul, c_tundish, c_brass = (0.95, 0.96, 0.97, 1.0), (0.76, 0.44, 0.28, 1.0), (0.22, 0.23, 0.25, 1.0), (0.14, 0.14, 0.15, 1.0), (0.78, 0.64, 0.26, 1.0)
    CYL_X0, CYL_W, CYL_D, CYL_H, CYL_Z0 = 2.580, 1.066, 0.275, 0.506, 1.880
    CYL_Y0 = INT_Y1 - CYL_D
    add_box((CYL_X0 + 0.030, CYL_Y0, CYL_Z0), (CYL_W - 0.060, CYL_D, CYL_H), "DHW_Velis80L_MainBody", c_cyl, L_DHW)
    add_box((CYL_X0, CYL_Y0 + 0.008, CYL_Z0 + 0.008), (0.030, CYL_D - 0.016, CYL_H - 0.016), "DHW_Velis80L_EndCap_L", (0.86, 0.88, 0.90, 1.0), L_DHW)
    add_box((CYL_X0 + CYL_W - 0.030, CYL_Y0 + 0.008, CYL_Z0 + 0.008), (0.030, CYL_D - 0.016, CYL_H - 0.016), "DHW_Velis80L_EndCap_R", (0.86, 0.88, 0.90, 1.0), L_DHW)
    add_box((CYL_X0 + 0.085, CYL_Y0 - 0.005, CYL_Z0 + 0.185), (0.145, 0.005, 0.135), "DHW_Velis80L_ControlDisplay", c_black, L_DHW)
    add_box((3.665, INT_Y1 - 0.024, 1.700), (0.086, 0.024, 0.086), "DHW_IsolatorSwitch_16A", c_fan, L_DHW)
    g_tun = revolve([(0.012, 0.000), (0.026, 0.065), (0.026, 0.090)], name="DHW_G3_Visual_Tundish", color=c_tundish, segments=16)
    move_group(g_tun, 2.555, INT_Y1 - 0.085, 1.470); g_tun.layer = L_DHW
    add_box((2.544, INT_Y1 - 0.085, 0.409), (0.022, (EXT_D + 0.035) - (INT_Y1 - 0.085), 0.022), "DHW_G3_D2_WallExit_22mm", c_copper, L_DHW)
    add_box((2.544, EXT_D + 0.013, 0.140), (0.022, 0.022, 0.280), "DHW_G3_D2_ExtDrop_22mm", c_copper, L_DHW)
    g_exp = revolve([(0.098, 0.000), (0.098, 0.280), (0.020, 0.300)], name="DHW_G3_ExpansionVessel_8L", color=c_cyl, segments=20)
    move_group(g_exp, 2.940, INT_Y1 - 0.160, 0.410); g_exp.layer = L_DHW
    add_box((2.640, INT_Y1 - 0.140, 0.600), (0.280, 0.055, 0.055), "DHW_G3_InletControlGroup_PRV", c_brass, L_DHW)

    # Double Bedroom Furniture
    BED_XC = 6.430
    BED_X0, BED_X1, BED_Y0, BED_Y1 = BED_XC - 0.725, BED_XC + 0.725, INT_Y1 - 2.000, INT_Y1
    add_box((BED_X0, BED_Y0, Z_FFL + 0.160), (1.450, 2.000, 0.140), "Bed_Frame_Oak", c_oak, L_BED_FURN)
    add_box((BED_X0 - 0.020, BED_Y1 - 0.090, Z_FFL + 0.200), (1.490, 0.090, 0.960), "Bed_Headboard", c_headbd, L_BED_FURN)
    add_box((BED_XC - 0.675, BED_Y0 + 0.030, Z_FFL + 0.280), (1.350, 1.880, 0.220), "Bed_Mattress_UKDouble", c_mattress, L_BED_FURN)
    add_box((BED_XC - 0.700, BED_Y0 + 0.015, Z_FFL + 0.450), (1.400, 1.420, 0.085), "Bed_Duvet", c_duvet, L_BED_FURN)
    add_box((BED_XC - 0.620, BED_Y1 - 0.520, Z_FFL + 0.500), (0.580, 0.360, 0.110), "Bed_Pillow_L", c_mattress, L_BED_FURN)
    add_box((BED_XC + 0.040, BED_Y1 - 0.520, Z_FFL + 0.500), (0.580, 0.360, 0.110), "Bed_Pillow_R", c_mattress, L_BED_FURN)
    for side, bx0 in [("L", 5.195), ("R", 7.215)]:
        add_box((bx0, INT_Y1 - 0.420, Z_FFL), (0.450, 0.400, 0.520), f"Bedside_Table_{side}", c_oak, L_BED_FURN)
    add_box((INT_X1 - 0.550, 0.320, Z_FFL), (0.550, 1.200, 2.100), "Bedroom_Wardrobe_Carcass", c_oak, L_BED_FURN)
    add_box((INT_X1 - 0.568, 0.324, Z_FFL + 0.060), (0.018, 0.594, 2.020), "Bedroom_Wardrobe_Door_L", c_ward, L_BED_FURN)
    add_box((INT_X1 - 0.568, 0.922, Z_FFL + 0.060), (0.018, 0.594, 2.020), "Bedroom_Wardrobe_Door_R", c_ward, L_BED_FURN)

    # Living & Dining Furniture (scales cleanly into extra depth)
    SX0, SY0 = INT_X0 + 0.020, round(0.460 + DY * 0.35, 4)
    add_box((SX0, SY0, Z_FFL + 0.120), (0.840, 1.800, 0.160), "Sofa_Base", c_fabric, L_LIV_FURN)
    add_box((SX0, SY0, Z_FFL + 0.280), (0.200, 1.800, 0.520), "Sofa_BackFrame", c_fabric, L_LIV_FURN)
    add_box((SX0, SY0, Z_FFL + 0.280), (0.840, 0.160, 0.340), "Sofa_Arm_Front", c_fabric, L_LIV_FURN)
    add_box((SX0, SY0 + 1.640, Z_FFL + 0.280), (0.840, 0.160, 0.340), "Sofa_Arm_Rear", c_fabric, L_LIV_FURN)
    add_box((SX0 + 0.180, SY0 + 0.165, Z_FFL + 0.280), (0.650, 0.730, 0.150), "Sofa_SeatCushion_1", c_fabric2, L_LIV_FURN)
    add_box((SX0 + 0.180, SY0 + 0.905, Z_FFL + 0.280), (0.650, 0.730, 0.150), "Sofa_SeatCushion_2", c_fabric2, L_LIV_FURN)
    ct_y0 = round(0.910 + DY * 0.35, 4)
    add_box((1.480, ct_y0, Z_FFL + 0.390), (0.500, 0.900, 0.030), "CoffeeTable_Top", c_oak, L_LIV_FURN)
    for li, (lx, ly) in enumerate([(1.500, ct_y0 + 0.020), (1.940, ct_y0 + 0.020), (1.500, ct_y0 + 0.860), (1.940, ct_y0 + 0.860)], start=1):
        add_box((lx, ly, Z_FFL), (0.035, 0.035, 0.390), f"CoffeeTable_Leg_{li}", c_oak_dk, L_LIV_FURN)
    tv_y0 = round(1.450 + DY * 0.45, 4)
    add_box((BP_X0 - 0.300, tv_y0, Z_FFL + 0.420), (0.300, 1.200, 0.240), "Living_FloatingMediaUnit", c_oak, L_LIV_FURN)
    add_box((BP_X0 - 0.055, tv_y0 + 0.120, Z_FFL + 0.920), (0.038, 0.960, 0.550), "Living_TV_43in", c_black, L_LIV_FURN)
    DT_X0, DT_Y0 = 3.250, round(1.650 + DY * 0.65, 4)
    add_box((DT_X0, DT_Y0, Z_FFL + 0.710), (0.900, 0.750, 0.030), "DiningTable_Top", c_oak, L_LIV_FURN)
    for li, (lx, ly) in enumerate([(DT_X0 + 0.04, DT_Y0 + 0.04), (DT_X0 + 0.82, DT_Y0 + 0.04), (DT_X0 + 0.04, DT_Y0 + 0.67), (DT_X0 + 0.82, DT_Y0 + 0.67)], start=1):
        add_box((lx, ly, Z_FFL), (0.040, 0.040, 0.710), f"DiningTable_Leg_{li}", c_oak_dk, L_LIV_FURN)
    for side, cx0, back_x0 in [("L", 2.860, 2.860), ("R", 4.120, 4.500)]:
        cy0 = DT_Y0 + 0.165
        add_box((cx0, cy0, Z_FFL + 0.440), (0.420, 0.420, 0.030), f"DiningChair_{side}_Seat", c_oak_dk, L_LIV_FURN)
        add_box((back_x0, cy0, Z_FFL + 0.470), (0.040, 0.420, 0.360), f"DiningChair_{side}_Back", c_oak_dk, L_LIV_FURN)

    # Part B LD2 Interlinked Mains Fire Detection (mounted on raked roof joist soffits)
    for nm, ax, ay in [("PartB_LD2_HeatAlarm_Kitchen", 3.400, round(INT_Y1 - 0.780, 4)), ("PartB_LD2_SmokeAlarm_Living", 2.800, round(1.450 + DY * 0.45, 4)), ("PartB_LD2_SmokeAlarm_Bedroom", 6.400, round(1.450 + DY * 0.45, 4))]:
        g_al = revolve([(0.058, 0.000), (0.058, 0.036), (0.052, 0.042)], name=nm, color=c_alarm, segments=16)
        move_group(g_al, ax, ay, z_joist_bot(ay) - 0.042); g_al.layer = L_FIRE_LD2

    print(f"Built FURNISHED {tag} annex ({len(groups)} groups, full-height partitions, 838mm doors).")
