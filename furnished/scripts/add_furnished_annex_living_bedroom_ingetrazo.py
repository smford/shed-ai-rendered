"""
Furnished Phase — Option 1 Granny Annex Fit-Out (Bedroom Partition, 2400 mm Galley Kitchen,
Living/Dining Area & Part B LD2 Fire Detection)
==========================================================================================
Adds layers 31-35 onto the furnished-bathroom IngeTrazo model:
  - 31_Bedroom_Partition_Wall  : 100 mm acoustic partition (X=5.030..5.130) + inward-swinging 838 mm hinged door
  - 32_Kitchen_Galley_2400mm   : 4 x 600 mm rear kitchen modules back-to-back with bathroom + 30 L/s Part F ducted hood
  - 33_Bedroom_Furniture       : UK Double bed (1450x2000), 2x bedside tables, 1200x550 wardrobe (9.04 m2 bedroom)
  - 34_Living_Dining_Furniture : 1800x860 sofa, coffee table, 43in TV + media unit, 900x750 2-seat dining table
  - 35_PartB_Fire_Detection_LD2: 3x interlinked mains LD2 alarms (Kitchen heat + Living & Bedroom optical smoke)
"""

import math


def add_furnished_annex_living_bedroom():
    def ensure_layer(name):
        if not any(l.name == name for l in layers):
            layers.append(Layer(name))
        return name

    L_BED_PART = ensure_layer("31_Bedroom_Partition_Wall")
    L_KITCHEN  = ensure_layer("32_Kitchen_Galley_2400mm")
    L_BED_FURN = ensure_layer("33_Bedroom_Furniture")
    L_LIV_FURN = ensure_layer("34_Living_Dining_Furniture")
    L_FIRE_LD2 = ensure_layer("35_PartB_Fire_Detection_LD2")
    L_SKIRT    = ensure_layer("23_Int_Skirting")

    Z_FFL = 0.231
    INT_X0, INT_X1 = 0.269, 7.731
    INT_Y0, INT_Y1 = 0.256, 3.731
    ROOF_SLOPE = -0.280 / 4.000
    def z_joist_bot(y): return 2.739 + ROOF_SLOPE * y
    SK_T, SK_H, OSB_T = 0.018, 0.145, 0.018

    BP_X0, BP_X1 = 5.030, 5.130
    BP_S0, BP_S1 = 5.048, 5.112
    BD_Y0, BD_Y1 = 0.360, 1.198
    BD_Z0, BD_Z1 = Z_FFL, Z_FFL + 1.981

    def raked_x(x0, x1, y0, y1, z_b0, z_b1, z_t0, z_t1, name, color, layer):
        g = prism([(x0, y0, z_b0), (x0, y1, z_b1), (x0, y1, z_t1), (x0, y0, z_t0)],
                  (x1 - x0, 0.0, 0.0), name=name, color=color)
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

    def vertical_sheet_spans(a0, a1, width=1.220):
        spans, cur = [], a0
        while cur < a1 - 1e-6:
            nxt = min(round(cur + width, 4), a1)
            spans.append((cur, nxt))
            cur = nxt
        return spans

    def add_box(pos, size, name, color, layer):
        g = box(pos, size, name=name, color=color)
        g.layer = layer
        return g

    def move_group(g, dx, dy, dz):
        dv = QVector3D(dx, dy, dz)
        for v in list(g.mesh.vertices):
            g.mesh.move_vertex(v, dv)
        return g

    c_osb_int  = (0.784, 0.635, 0.431, 1.0)
    c_stud     = (0.72, 0.76, 0.81, 1.0)
    c_rw       = (0.71, 0.64, 0.43, 1.0)
    c_skirt    = (0.85, 0.76, 0.59, 1.0)
    c_door_lf  = (0.82, 0.72, 0.56, 1.0)
    c_jamb     = (0.74, 0.63, 0.47, 1.0)
    c_chrome   = (0.82, 0.85, 0.88, 1.0)
    c_cab      = (0.24, 0.26, 0.29, 1.0)
    c_cab_door = (0.28, 0.30, 0.34, 1.0)
    c_oak      = (0.74, 0.57, 0.37, 1.0)
    c_oak_dk   = (0.58, 0.43, 0.27, 1.0)
    c_black    = (0.12, 0.12, 0.13, 1.0)
    c_fridge   = (0.34, 0.36, 0.39, 1.0)
    c_tile     = (0.91, 0.91, 0.89, 1.0)
    c_fabric   = (0.34, 0.43, 0.40, 1.0)
    c_fabric2  = (0.38, 0.47, 0.44, 1.0)
    c_mattress = (0.95, 0.94, 0.91, 1.0)
    c_duvet    = (0.45, 0.52, 0.58, 1.0)
    c_headbd   = (0.42, 0.44, 0.46, 1.0)
    c_ward     = (0.90, 0.89, 0.86, 1.0)
    c_alarm    = (0.96, 0.96, 0.95, 1.0)

    # Split external skirting around bedroom partition & kitchen
    groups[:] = [g for g in groups if g.name not in {"Skirting_Front_Right", "Skirting_Rear_MainRoom"}]
    add_box((5.000, INT_Y0, Z_FFL), (BP_X0 - 5.000, SK_T, SK_H), "Skirting_Front_DoorNib", c_skirt, L_SKIRT)
    add_box((BP_X1, INT_Y0, Z_FFL), (INT_X1 - BP_X1, SK_T, SK_H), "Skirting_Front_Bedroom", c_skirt, L_SKIRT)
    add_box((BP_X1, INT_Y1 - SK_T, Z_FFL), (INT_X1 - BP_X1, SK_T, SK_H), "Skirting_Rear_Bedroom", c_skirt, L_SKIRT)

    # 1. Bedroom Acoustic Partition Wall & Inward-Swinging 838mm Hinged Door
    add_box((BP_S0, INT_Y0, Z_FFL), (0.064, BD_Y0 - INT_Y0, 0.050), "BedPart_BotTrack_Front", c_stud, L_BED_PART)
    add_box((BP_S0, BD_Y1, Z_FFL),  (0.064, INT_Y1 - BD_Y1, 0.050), "BedPart_BotTrack_Rear", c_stud, L_BED_PART)
    raked_x(BP_S0, BP_S1, INT_Y0, INT_Y1, z_joist_bot(INT_Y0) - 0.050, z_joist_bot(INT_Y1) - 0.050,
            z_joist_bot(INT_Y0), z_joist_bot(INT_Y1), "BedPart_TopTrack_Raked", c_stud, L_BED_PART)
    add_box((BP_S0, BD_Y0, BD_Z1), (0.064, BD_Y1 - BD_Y0, 0.060), "BedPart_DoorHeader", c_stud, L_BED_PART)

    for idx, (sy0, sy1) in enumerate([
        (INT_Y0, INT_Y0 + 0.050), (BD_Y0 - 0.050, BD_Y0), (BD_Y1, BD_Y1 + 0.050),
        (1.600, 1.650), (2.000, 2.050), (2.400, 2.450), (2.800, 2.850), (3.200, 3.250), (INT_Y1 - 0.050, INT_Y1)
    ], start=1):
        raked_x(BP_S0, BP_S1, sy0, sy1, Z_FFL + 0.050, Z_FFL + 0.050,
                z_joist_bot(sy0) - 0.050, z_joist_bot(sy1) - 0.050, f"BedPart_Stud_{idx:02d}", c_stud, L_BED_PART)
    raked_x(BP_S0 + 0.004, BP_S1 - 0.004, BD_Y1 + 0.050, INT_Y1 - 0.050, Z_FFL + 0.050, Z_FFL + 0.050,
            z_joist_bot(BD_Y1 + 0.050) - 0.050, z_joist_bot(INT_Y1 - 0.050) - 0.050, "BedPart_Acoustic_Rockwool", c_rw, L_BED_PART)

    bd_hole = [(BD_Y0, BD_Y1, BD_Z0, BD_Z1)]
    for side_lbl, ox0 in [("Living", BP_X0), ("Bedroom", BP_S1)]:
        for si, (sy0, sy1) in enumerate(vertical_sheet_spans(INT_Y0, INT_Y1), start=1):
            for pi, (py0, py1, pz0, pz1) in enumerate(subtract_holes_2d([(sy0, sy1, Z_FFL, z_joist_bot(sy0))], bd_hole), start=1):
                raked_x(ox0, ox0 + OSB_T, py0, py1, pz0, pz0, min(pz1, z_joist_bot(py0)), min(pz1, z_joist_bot(py1)),
                        f"BedPart_OSB_{side_lbl}_S{si:02d}_P{pi}", c_osb_int, L_BED_PART)

    add_box((BP_X0 - SK_T, INT_Y0 + SK_T, Z_FFL), (SK_T, BD_Y0 - (INT_Y0 + SK_T), SK_H), "Skirting_BedPart_Living_Front", c_skirt, L_SKIRT)
    add_box((BP_X0 - SK_T, BD_Y1, Z_FFL),         (SK_T, 3.131 - BD_Y1, SK_H),           "Skirting_BedPart_Living_Mid", c_skirt, L_SKIRT)
    add_box((BP_X1, INT_Y0 + SK_T, Z_FFL),        (SK_T, BD_Y0 - (INT_Y0 + SK_T), SK_H), "Skirting_BedPart_Bed_Front", c_skirt, L_SKIRT)
    add_box((BP_X1, BD_Y1, Z_FFL),                (SK_T, (INT_Y1 - SK_T) - BD_Y1, SK_H), "Skirting_BedPart_Bed_Rear", c_skirt, L_SKIRT)

    add_box((BP_X0 - 0.004, BD_Y0, BD_Z0), (0.108, 0.024, BD_Z1 - BD_Z0), "BedDoor_Frame_HingeJamb", c_jamb, L_BED_PART)
    add_box((BP_X0 - 0.004, BD_Y1 - 0.024, BD_Z0), (0.108, 0.024, BD_Z1 - BD_Z0), "BedDoor_Frame_StrikeJamb", c_jamb, L_BED_PART)
    add_box((BP_X0 - 0.004, BD_Y0 + 0.024, BD_Z1 - 0.024), (0.108, (BD_Y1 - BD_Y0) - 0.048, 0.024), "BedDoor_Frame_Head", c_jamb, L_BED_PART)

    ang, px, py, dw, dt = math.radians(35.0), BP_X1, BD_Y0 + 0.024, 0.810, 0.044
    dx_l, dy_l = dw * math.sin(ang), dw * math.cos(ang)
    nx, ny = -dt * math.cos(ang), dt * math.sin(ang)
    g_bdoor = extrude([(px, py), (px + dx_l, py + dy_l), (px + dx_l + nx, py + dy_l + ny), (px + nx, py + ny)],
                      BD_Z0 + 0.010, BD_Z1 - 0.026, name="BedDoor_Leaf_838_InwardSwing", color=c_door_lf)
    g_bdoor.layer = L_BED_PART
    hx, hy = px + (dw - 0.070) * math.sin(ang), py + (dw - 0.070) * math.cos(ang)
    add_box((hx - 0.030, hy - 0.030, 1.155), (0.060, 0.060, 0.050), "BedDoor_Handle_Set", c_chrome, L_BED_PART)

    # 2. 2400 mm Rear Galley Kitchen
    K_Y0, K_Y1, K_X0 = 3.131, INT_Y1, 2.530
    K_Z_TOE, K_Z_CAB, K_Z_TOP = Z_FFL + 0.120, Z_FFL + 0.860, Z_FFL + 0.900
    add_box((2.511, K_Y0, Z_FFL), (0.019, 0.600, 0.900), "Kitchen_EndPanel_Left", c_cab, L_KITCHEN)
    add_box((4.930, K_Y0, Z_FFL), (BP_X0 - 4.930, 0.600, 1.980), "Kitchen_FillerPanel_Right", c_cab, L_KITCHEN)
    add_box((K_X0, K_Y0 + 0.050, Z_FFL), (1.800, 0.550, 0.120), "Kitchen_Base_Plinth", c_black, L_KITCHEN)
    add_box((K_X0, K_Y0, K_Z_CAB), (1.800, 0.600, 0.040), "Kitchen_Worktop_Oak_1800", c_oak, L_KITCHEN)
    add_box((K_X0, INT_Y1 - 0.012, K_Z_TOP), (1.800, 0.012, 0.500), "Kitchen_Splashback_Tile", c_tile, L_KITCHEN)

    add_box((2.530, K_Y0 + 0.020, K_Z_TOE), (0.598, 0.580, 0.740), "Kitchen_M1_SinkCabinet", c_cab, L_KITCHEN)
    add_box((2.534, K_Y0, K_Z_TOE + 0.004), (0.590, 0.020, 0.732), "Kitchen_M1_Door", c_cab_door, L_KITCHEN)
    add_box((2.760, K_Y0 - 0.018, K_Z_CAB - 0.055), (0.140, 0.018, 0.014), "Kitchen_M1_Handle", c_chrome, L_KITCHEN)
    add_box((2.575, K_Y0 + 0.080, K_Z_TOP), (0.510, 0.440, 0.008), "Kitchen_Sink_StainlessRim", c_chrome, L_KITCHEN)
    add_box((2.605, K_Y0 + 0.115, K_Z_TOP + 0.004), (0.340, 0.370, 0.006), "Kitchen_Sink_Bowl", (0.68, 0.71, 0.74, 1.0), L_KITCHEN)
    g_ktap = revolve([(0.018, 0.0), (0.014, 0.240)], name="Kitchen_Sink_MixerTap", color=c_chrome, segments=16)
    move_group(g_ktap, 2.775, K_Y1 - 0.065, K_Z_TOP + 0.008)
    g_ktap.layer = L_KITCHEN
    add_box((2.765, K_Y1 - 0.195, K_Z_TOP + 0.228), (0.020, 0.135, 0.018), "Kitchen_Sink_TapSpout", c_chrome, L_KITCHEN)

    add_box((3.130, K_Y0 + 0.020, K_Z_TOE), (0.598, 0.580, 0.740), "Kitchen_M2_PrepCabinet", c_cab, L_KITCHEN)
    for di, (dz0, dh) in enumerate([(0.004, 0.280), (0.290, 0.270), (0.566, 0.168)], start=1):
        add_box((3.134, K_Y0, K_Z_TOE + dz0), (0.590, 0.020, dh), f"Kitchen_M2_Drawer_{di}", c_cab_door, L_KITCHEN)
        add_box((3.360, K_Y0 - 0.018, K_Z_TOE + dz0 + dh - 0.045), (0.140, 0.018, 0.014), f"Kitchen_M2_Handle_{di}", c_chrome, L_KITCHEN)

    add_box((3.730, K_Y0 + 0.020, K_Z_TOE), (0.598, 0.580, 0.740), "Kitchen_M3_OvenHousing", c_cab, L_KITCHEN)
    add_box((3.736, K_Y0 - 0.005, K_Z_TOE + 0.130), (0.588, 0.025, 0.595), "Kitchen_M3_OvenDoor_BlackGlass", c_black, L_KITCHEN)
    add_box((3.780, K_Y0 - 0.032, K_Z_TOE + 0.580), (0.500, 0.027, 0.016), "Kitchen_M3_OvenHandle", c_chrome, L_KITCHEN)
    add_box((3.735, K_Y0 + 0.040, K_Z_TOP), (0.590, 0.520, 0.008), "Kitchen_M3_InductionHob", c_black, L_KITCHEN)
    add_box((3.730, K_Y0 + 0.100, K_Z_TOP + 0.700), (0.600, 0.500, 0.065), "Kitchen_PartF_CookerHood_30Ls", c_chrome, L_KITCHEN)
    add_box((3.880, K_Y1 - 0.280, K_Z_TOP + 0.765), (0.300, 0.280, 0.520), "Kitchen_PartF_HoodChimney", c_chrome, L_KITCHEN)
    add_box((3.965, INT_Y1, K_Z_TOP + 1.110), (0.130, 0.269, 0.130), "Kitchen_PartF_HoodDuct_125mm", c_chrome, L_KITCHEN)
    add_box((3.950, 4.000, K_Z_TOP + 1.100), (0.160, 0.042, 0.160), "Kitchen_PartF_HoodCowl_Ext", (0.169, 0.180, 0.200, 1.0), L_KITCHEN)

    add_box((4.335, K_Y0 + 0.010, Z_FFL), (0.590, 0.590, 1.980), "Kitchen_M4_FridgeFreezer_Body", c_fridge, L_KITCHEN)
    add_box((4.340, K_Y0 - 0.006, Z_FFL + 0.020), (0.580, 0.016, 0.740), "Kitchen_M4_FreezerDoor", (0.38, 0.40, 0.43, 1.0), L_KITCHEN)
    add_box((4.340, K_Y0 - 0.006, Z_FFL + 0.775), (0.580, 0.016, 1.195), "Kitchen_M4_FridgeDoor", (0.38, 0.40, 0.43, 1.0), L_KITCHEN)
    add_box((4.365, K_Y0 - 0.024, Z_FFL + 0.840), (0.016, 0.018, 0.260), "Kitchen_M4_FridgeHandle", c_chrome, L_KITCHEN)
    add_box((4.365, K_Y0 - 0.024, Z_FFL + 0.500), (0.016, 0.018, 0.200), "Kitchen_M4_FreezerHandle", c_chrome, L_KITCHEN)

    for wi, wx0 in enumerate([2.530, 3.130], start=1):
        add_box((wx0, INT_Y1 - 0.320, K_Z_TOP + 0.500), (0.598, 0.320, 0.720), f"Kitchen_WallCab_{wi}", c_cab, L_KITCHEN)
        add_box((wx0 + 0.004, INT_Y1 - 0.340, K_Z_TOP + 0.504), (0.590, 0.020, 0.712), f"Kitchen_WallCab_Door_{wi}", c_cab_door, L_KITCHEN)

    # 3. Double Bedroom Furniture
    BED_XC = 6.430
    BED_X0, BED_X1, BED_Y0, BED_Y1 = BED_XC - 0.725, BED_XC + 0.725, INT_Y1 - 2.000, INT_Y1
    for li, (lx, ly) in enumerate([(BED_X0, BED_Y0), (BED_X1 - 0.060, BED_Y0), (BED_X0, BED_Y1 - 0.060), (BED_X1 - 0.060, BED_Y1 - 0.060)], start=1):
        add_box((lx, ly, Z_FFL), (0.060, 0.060, 0.160), f"Bed_Leg_{li}", c_oak_dk, L_BED_FURN)
    add_box((BED_X0, BED_Y0, Z_FFL + 0.160), (1.450, 2.000, 0.140), "Bed_Frame_Oak", c_oak, L_BED_FURN)
    add_box((BED_X0 - 0.020, BED_Y1 - 0.090, Z_FFL + 0.200), (1.490, 0.090, 0.960), "Bed_Headboard", c_headbd, L_BED_FURN)
    add_box((BED_XC - 0.675, BED_Y0 + 0.030, Z_FFL + 0.280), (1.350, 1.880, 0.220), "Bed_Mattress_UKDouble", c_mattress, L_BED_FURN)
    add_box((BED_XC - 0.700, BED_Y0 + 0.015, Z_FFL + 0.450), (1.400, 1.420, 0.085), "Bed_Duvet", c_duvet, L_BED_FURN)
    add_box((BED_XC - 0.620, BED_Y1 - 0.520, Z_FFL + 0.500), (0.580, 0.360, 0.110), "Bed_Pillow_L", c_mattress, L_BED_FURN)
    add_box((BED_XC + 0.040, BED_Y1 - 0.520, Z_FFL + 0.500), (0.580, 0.360, 0.110), "Bed_Pillow_R", c_mattress, L_BED_FURN)
    for side, bx0 in [("L", 5.195), ("R", 7.215)]:
        add_box((bx0, INT_Y1 - 0.420, Z_FFL), (0.450, 0.400, 0.520), f"Bedside_Table_{side}", c_oak, L_BED_FURN)
        add_box((bx0 + 0.020, INT_Y1 - 0.432, Z_FFL + 0.280), (0.410, 0.012, 0.200), f"Bedside_Drawer_{side}", c_oak_dk, L_BED_FURN)
    add_box((INT_X1 - 0.550, 0.320, Z_FFL), (0.550, 1.200, 2.100), "Bedroom_Wardrobe_Carcass", c_oak, L_BED_FURN)
    add_box((INT_X1 - 0.568, 0.324, Z_FFL + 0.060), (0.018, 0.594, 2.020), "Bedroom_Wardrobe_Door_L", c_ward, L_BED_FURN)
    add_box((INT_X1 - 0.568, 0.922, Z_FFL + 0.060), (0.018, 0.594, 2.020), "Bedroom_Wardrobe_Door_R", c_ward, L_BED_FURN)
    add_box((INT_X1 - 0.586, 0.885, Z_FFL + 0.960), (0.018, 0.014, 0.220), "Bedroom_Wardrobe_Handle_L", c_chrome, L_BED_FURN)
    add_box((INT_X1 - 0.586, 0.942, Z_FFL + 0.960), (0.018, 0.014, 0.220), "Bedroom_Wardrobe_Handle_R", c_chrome, L_BED_FURN)

    # 4. Open-Plan Living & Dining Furniture
    SX0, SY0 = INT_X0 + 0.020, 0.460
    add_box((SX0, SY0, Z_FFL + 0.120), (0.840, 1.800, 0.160), "Sofa_Base", c_fabric, L_LIV_FURN)
    add_box((SX0, SY0, Z_FFL + 0.280), (0.200, 1.800, 0.520), "Sofa_BackFrame", c_fabric, L_LIV_FURN)
    add_box((SX0, SY0, Z_FFL + 0.280), (0.840, 0.160, 0.340), "Sofa_Arm_Front", c_fabric, L_LIV_FURN)
    add_box((SX0, SY0 + 1.640, Z_FFL + 0.280), (0.840, 0.160, 0.340), "Sofa_Arm_Rear", c_fabric, L_LIV_FURN)
    add_box((SX0 + 0.180, SY0 + 0.165, Z_FFL + 0.280), (0.650, 0.730, 0.150), "Sofa_SeatCushion_1", c_fabric2, L_LIV_FURN)
    add_box((SX0 + 0.180, SY0 + 0.905, Z_FFL + 0.280), (0.650, 0.730, 0.150), "Sofa_SeatCushion_2", c_fabric2, L_LIV_FURN)
    add_box((SX0 + 0.195, SY0 + 0.175, Z_FFL + 0.430), (0.160, 0.710, 0.380), "Sofa_BackCushion_1", c_fabric2, L_LIV_FURN)
    add_box((SX0 + 0.195, SY0 + 0.915, Z_FFL + 0.430), (0.160, 0.710, 0.380), "Sofa_BackCushion_2", c_fabric2, L_LIV_FURN)
    for li, (lx, ly) in enumerate([(SX0 + 0.06, SY0 + 0.06), (SX0 + 0.74, SY0 + 0.06), (SX0 + 0.06, SY0 + 1.70), (SX0 + 0.74, SY0 + 1.70)], start=1):
        add_box((lx, ly, Z_FFL), (0.045, 0.045, 0.120), f"Sofa_Leg_{li}", c_oak_dk, L_LIV_FURN)

    add_box((1.480, 0.910, Z_FFL + 0.390), (0.500, 0.900, 0.030), "CoffeeTable_Top", c_oak, L_LIV_FURN)
    for li, (lx, ly) in enumerate([(1.500, 0.930), (1.940, 0.930), (1.500, 1.770), (1.940, 1.770)], start=1):
        add_box((lx, ly, Z_FFL), (0.035, 0.035, 0.390), f"CoffeeTable_Leg_{li}", c_oak_dk, L_LIV_FURN)

    add_box((BP_X0 - 0.300, 1.450, Z_FFL + 0.420), (0.300, 1.200, 0.240), "Living_FloatingMediaUnit", c_oak, L_LIV_FURN)
    add_box((BP_X0 - 0.055, 1.570, Z_FFL + 0.920), (0.038, 0.960, 0.550), "Living_TV_43in", c_black, L_LIV_FURN)
    add_box((BP_X0 - 0.020, 1.920, Z_FFL + 1.120), (0.020, 0.260, 0.160), "Living_TV_WallBracket", c_cab, L_LIV_FURN)

    DT_X0, DT_Y0 = 3.250, 1.650
    add_box((DT_X0, DT_Y0, Z_FFL + 0.710), (0.900, 0.750, 0.030), "DiningTable_Top", c_oak, L_LIV_FURN)
    for li, (lx, ly) in enumerate([(DT_X0 + 0.04, DT_Y0 + 0.04), (DT_X0 + 0.82, DT_Y0 + 0.04), (DT_X0 + 0.04, DT_Y0 + 0.67), (DT_X0 + 0.82, DT_Y0 + 0.67)], start=1):
        add_box((lx, ly, Z_FFL), (0.040, 0.040, 0.710), f"DiningTable_Leg_{li}", c_oak_dk, L_LIV_FURN)
    for side, cx0, back_x0 in [("L", 2.860, 2.860), ("R", 4.120, 4.500)]:
        cy0 = DT_Y0 + 0.165
        add_box((cx0, cy0, Z_FFL + 0.440), (0.420, 0.420, 0.030), f"DiningChair_{side}_Seat", c_oak_dk, L_LIV_FURN)
        add_box((back_x0, cy0, Z_FFL + 0.470), (0.040, 0.420, 0.360), f"DiningChair_{side}_Back", c_oak_dk, L_LIV_FURN)
        for li, (lx, ly) in enumerate([(cx0 + 0.02, cy0 + 0.02), (cx0 + 0.36, cy0 + 0.02), (cx0 + 0.02, cy0 + 0.36), (cx0 + 0.36, cy0 + 0.36)], start=1):
            add_box((lx, ly, Z_FFL), (0.032, 0.032, 0.440), f"DiningChair_{side}_Leg_{li}", c_oak_dk, L_LIV_FURN)

    # 5. Part B LD2 Interlinked Mains Fire Detection
    for nm, ax, ay in [
        ("PartB_LD2_HeatAlarm_Kitchen",  3.400, 2.950),
        ("PartB_LD2_SmokeAlarm_Living",  2.800, 1.450),
        ("PartB_LD2_SmokeAlarm_Bedroom", 6.400, 1.450),
    ]:
        g_al = revolve([(0.058, 0.000), (0.058, 0.036), (0.052, 0.042)], name=nm, color=c_alarm, segments=20)
        move_group(g_al, ax, ay, z_joist_bot(ay) - 0.042)
        g_al.layer = L_FIRE_LD2

    print("Option 1 Granny Annex living, kitchen, bedroom & LD2 alarms added successfully.")


if __name__ == "__main__":
    add_furnished_annex_living_bedroom()
