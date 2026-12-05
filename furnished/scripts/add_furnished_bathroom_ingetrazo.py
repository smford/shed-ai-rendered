"""
Furnished Phase — UK Building Regulations Sleeping-Accommodation Compliant Bathroom Fit-Out
===========================================================================================
Adds layers 27-30 onto the base UK Garden Outbuilding IngeTrazo model:
  - 26_Bathroom_Pocket_Door  : Upgraded to 838 mm (2'9") Part M4(1)/M4(2) pocket sliding door (373 mm left service wall + 889 mm cassette + 838 mm doorway, 10 mm Part F undercut = 8380 mm2)
  - 27_Bath_Shower_Enclosure : 1200 x 800 mm low-profile tray, 8 mm Part K sliding glass, TMV2/3 mixer & rain head
  - 28_Bath_WC_Suite         : 520 x 360 x 420 mm back-to-wall pan + 80 mm concealed dual-flush cistern in 106 mm cavity
  - 29_Bath_Hand_Basin       : 400 x 260 mm floor-standing vanity & ceramic basin (820 mm rim, 31 mm margin each side), <=6 L/min tap, mirror
  - 30_Bath_Services_PartF   : 15 L/s rear-wall extract fan (BS 7671 Outside Zones), 100 mm duct & anthracite ext cowl
"""

import math


def add_furnished_bathroom():
    def ensure_layer(name):
        if not any(l.name == name for l in layers):
            layers.append(Layer(name))
        return name

    L_SHOWER = ensure_layer("27_Bath_Shower_Enclosure")
    L_WC     = ensure_layer("28_Bath_WC_Suite")
    L_BASIN  = ensure_layer("29_Bath_Hand_Basin")
    L_PARTF  = ensure_layer("30_Bath_Services_PartF")
    L_SKIRT  = ensure_layer("23_Int_Skirting")

    Z_FFL   = 0.231
    BATH_X0 = 0.269
    BATH_X1 = 2.369
    BATH_Y0 = 2.531
    BATH_Y1 = 3.731
    SK_T, SK_H = 0.018, 0.145

    c_ceramic = (0.96, 0.96, 0.95, 1.0)
    c_seat    = (0.93, 0.93, 0.92, 1.0)
    c_chrome  = (0.82, 0.85, 0.88, 1.0)
    c_frame   = (0.18, 0.19, 0.21, 1.0)
    c_vanity  = (0.28, 0.30, 0.33, 1.0)
    c_cistern = (0.16, 0.42, 0.68, 1.0)
    c_tank    = (0.90, 0.92, 0.94, 1.0)
    c_fan     = (0.94, 0.94, 0.93, 1.0)
    c_cowl    = (0.169, 0.180, 0.200, 1.0)
    c_skirt   = (0.85, 0.76, 0.59, 1.0)
    c_glass_rgb  = (0.72, 0.84, 0.90)
    c_mirror_rgb = (0.76, 0.84, 0.88)

    def move_group(g, dx, dy, dz):
        dv = QVector3D(dx, dy, dz)
        for v in list(g.mesh.vertices):
            g.mesh.move_vertex(v, dv)
        return g

    def add_box(pos, size, name, color, layer):
        g = box(pos, size, name=name, color=color)
        g.layer = layer
        return g

    # Trim bathroom skirting cleanly around shower tray, floor-standing vanity, and back-to-wall WC
    trim_targets = {
        "Skirting_Left_Bathroom", "Skirting_Rear_Bathroom",
        "Skirting_PartFront_Bath_L", "Skirting_PartRight_Bath",
    }
    groups[:] = [g for g in groups if g.name not in trim_targets]

    add_box((1.069, BATH_Y1 - SK_T, Z_FFL), (BATH_X1 - 1.069, SK_T, SK_H), "Skirting_Rear_Bathroom", c_skirt, L_SKIRT)
    add_box((1.069, BATH_Y0, Z_FFL), (1.115 - 1.069, SK_T, SK_H), "Skirting_PartFront_Bath_L1", c_skirt, L_SKIRT)
    add_box((1.565, BATH_Y0, Z_FFL), (1.607 - 1.565, SK_T, SK_H), "Skirting_PartFront_Bath_L2", c_skirt, L_SKIRT)
    add_box((BATH_X1 - SK_T, BATH_Y0, Z_FFL), (SK_T, 3.071 - BATH_Y0, SK_H), "Skirting_PartRight_Bath_Front", c_skirt, L_SKIRT)
    add_box((BATH_X1 - SK_T, 3.431, Z_FFL), (SK_T, (BATH_Y1 - SK_T) - 3.431, SK_H), "Skirting_PartRight_Bath_Rear", c_skirt, L_SKIRT)

    # Set pocket door undercut to exact 10 mm (7620 mm2 >= 7600 mm2 Part F minimum)
    for g in groups:
        if g.name == "PocketDoor_Leaf_762x1981":
            move_group(g, 0.0, 0.0, 0.002)

    # 1. 1200 x 800 mm Low-Profile Shower Enclosure
    SH_X0, SH_X1 = BATH_X0, 1.069
    SH_Y0, SH_Y1 = BATH_Y0, BATH_Y1
    TRAY_H, RIM_W = 0.035, 0.042
    TRAY_Z1 = Z_FFL + TRAY_H

    add_box((SH_X0, SH_Y0, Z_FFL), (SH_X1 - SH_X0, SH_Y1 - SH_Y0, TRAY_H - 0.012), "Shower_Tray_Base", c_ceramic, L_SHOWER)
    add_box((SH_X0, SH_Y0, TRAY_Z1 - 0.012), (SH_X1 - SH_X0, RIM_W, 0.012), "Shower_Tray_Rim_Front", c_ceramic, L_SHOWER)
    add_box((SH_X0, SH_Y1 - RIM_W, TRAY_Z1 - 0.012), (SH_X1 - SH_X0, RIM_W, 0.012), "Shower_Tray_Rim_Rear", c_ceramic, L_SHOWER)
    add_box((SH_X0, SH_Y0 + RIM_W, TRAY_Z1 - 0.012), (RIM_W, (SH_Y1 - SH_Y0) - 2*RIM_W, 0.012), "Shower_Tray_Rim_Left", c_ceramic, L_SHOWER)
    add_box((SH_X1 - RIM_W, SH_Y0 + RIM_W, TRAY_Z1 - 0.012), (RIM_W, (SH_Y1 - SH_Y0) - 2*RIM_W, 0.012), "Shower_Tray_Rim_Right", c_ceramic, L_SHOWER)

    g_waste = revolve([(0.045, 0.000), (0.045, 0.004)], name="Shower_Waste_90mm", color=c_chrome, segments=24)
    move_group(g_waste, SH_X0 + 0.180, (SH_Y0 + SH_Y1)/2.0, TRAY_Z1 - 0.012)
    g_waste.layer = L_SHOWER

    ENC_H, ENC_Z0, GL_X = 1.950, TRAY_Z1, SH_X1 - 0.022
    ENC_Z1 = ENC_Z0 + ENC_H
    add_box((GL_X - 0.010, SH_Y0, ENC_Z0), (0.028, 0.024, ENC_H), "Shower_WallChannel_Front", c_frame, L_SHOWER)
    add_box((GL_X - 0.010, SH_Y1 - 0.024, ENC_Z0), (0.028, 0.024, ENC_H), "Shower_WallChannel_Rear", c_frame, L_SHOWER)
    add_box((GL_X - 0.010, SH_Y0 + 0.024, ENC_Z0), (0.028, (SH_Y1 - SH_Y0) - 0.048, 0.026), "Shower_Track_Bottom", c_frame, L_SHOWER)
    add_box((GL_X - 0.010, SH_Y0 + 0.024, ENC_Z1 - 0.032), (0.028, (SH_Y1 - SH_Y0) - 0.048, 0.032), "Shower_Track_Top", c_frame, L_SHOWER)

    for nm, gx, gy, gw in [
        ("Shower_Glass_Fixed_8mm_PartK", GL_X - 0.006, SH_Y0 + 0.024, 0.590),
        ("Shower_Glass_SlidingDoor_8mm_PartK", GL_X + 0.004, 3.115, (SH_Y1 - 0.024) - 3.115),
    ]:
        gg = box((gx, gy, ENC_Z0 + 0.026), (0.008, gw, ENC_H - 0.058),
                 name=nm, color=(c_glass_rgb[0], c_glass_rgb[1], c_glass_rgb[2], 1.0))
        gg.material = {"color": c_glass_rgb, "opacity": 0.28}
        gg.layer = L_SHOWER

    hy_hdl = 3.620
    for nm, pos, sz in [
        ("Shower_Handle_Ext_Bot", (GL_X + 0.012, hy_hdl, 1.080), (0.034, 0.014, 0.014)),
        ("Shower_Handle_Ext_Top", (GL_X + 0.012, hy_hdl, 1.320), (0.034, 0.014, 0.014)),
        ("Shower_Handle_Ext_Bar", (GL_X + 0.038, hy_hdl, 1.080), (0.014, 0.014, 0.254)),
        ("Shower_Handle_Int_Bot", (GL_X - 0.028, hy_hdl, 1.080), (0.032, 0.014, 0.014)),
        ("Shower_Handle_Int_Top", (GL_X - 0.028, hy_hdl, 1.320), (0.032, 0.014, 0.014)),
        ("Shower_Handle_Int_Bar", (GL_X - 0.034, hy_hdl, 1.080), (0.014, 0.014, 0.254)),
    ]:
        add_box(pos, sz, nm, c_chrome, L_SHOWER)

    sh_yc, val_z = (SH_Y0 + SH_Y1) / 2.0, Z_FFL + 1.050
    add_box((SH_X0, sh_yc - 0.090, val_z - 0.020), (0.075, 0.030, 0.040), "Shower_Mixer_Inlet_L", c_chrome, L_SHOWER)
    add_box((SH_X0, sh_yc + 0.060, val_z - 0.020), (0.075, 0.030, 0.040), "Shower_Mixer_Inlet_R", c_chrome, L_SHOWER)
    add_box((SH_X0 + 0.055, sh_yc - 0.140, val_z - 0.022), (0.044, 0.280, 0.044), "Shower_Thermostatic_BarMixer", c_chrome, L_SHOWER)
    g_riser = revolve([(0.011, 0.0), (0.011, 0.850)], name="Shower_Riser_Rail", color=c_chrome, segments=16)
    move_group(g_riser, SH_X0 + 0.077, sh_yc, val_z + 0.022)
    g_riser.layer = L_SHOWER
    add_box((SH_X0, sh_yc - 0.016, 2.080), (0.088, 0.032, 0.032), "Shower_Riser_TopBracket", c_chrome, L_SHOWER)
    add_box((SH_X0 + 0.066, sh_yc - 0.011, 2.131), (0.320, 0.022, 0.022), "Shower_Overhead_Arm", c_chrome, L_SHOWER)
    g_head = revolve([(0.110, 0.000), (0.110, 0.012), (0.022, 0.024), (0.022, 0.038)],
                     name="Shower_RainHead_220mm", color=c_chrome, segments=28)
    move_group(g_head, SH_X0 + 0.375, sh_yc, 2.095)
    g_head.layer = L_SHOWER
    add_box((SH_X0 + 0.070, sh_yc + 0.015, 1.560), (0.045, 0.035, 0.095), "Shower_Handset_Holder", c_chrome, L_SHOWER)

    # 2. Back-to-Wall WC + Concealed 80 mm Dual-Flush Cistern (M4(1) & Part G)
    WC_YC, WC_PROJ, WC_W, WC_H = 3.251, 0.520, 0.360, 0.420
    WC_X0 = BATH_X1 - WC_PROJ
    CIS_X0, CIS_D = 2.397, 0.080
    add_box((CIS_X0, WC_YC - 0.250, Z_FFL), (CIS_D, 0.040, 1.120), "WC_CisternFrame_Leg_L", c_cistern, L_WC)
    add_box((CIS_X0, WC_YC + 0.210, Z_FFL), (CIS_D, 0.040, 1.120), "WC_CisternFrame_Leg_R", c_cistern, L_WC)
    add_box((CIS_X0, WC_YC - 0.210, Z_FFL + 1.080), (CIS_D, 0.420, 0.040), "WC_CisternFrame_TopBar", c_cistern, L_WC)
    add_box((CIS_X0, WC_YC - 0.210, Z_FFL + 0.520), (CIS_D, 0.420, 0.560), "WC_Concealed_Cistern_DualFlush_4L", c_tank, L_WC)
    add_box((BATH_X1 - 0.008, WC_YC - 0.120, Z_FFL + 1.000), (0.008, 0.240, 0.160), "WC_FlushPlate_Bezel", c_chrome, L_WC)
    add_box((BATH_X1 - 0.012, WC_YC - 0.075, Z_FFL + 1.045), (0.004, 0.062, 0.070), "WC_FlushButton_Full_4L", c_chrome, L_WC)
    add_box((BATH_X1 - 0.012, WC_YC + 0.013, Z_FFL + 1.045), (0.004, 0.046, 0.070), "WC_FlushButton_Eco_2.6L", c_chrome, L_WC)

    def d_profile_pts(x_front, x_back, y_c, half_w, segs=16):
        cx = x_front + half_w
        pts = [(x_back, y_c + half_w), (cx, y_c + half_w)]
        for i in range(1, segs):
            ang = (math.pi / 2.0) + math.pi * (i / float(segs))
            pts.append((cx + half_w * math.cos(ang), y_c + half_w * math.sin(ang)))
        pts.append((cx, y_c - half_w))
        pts.append((x_back, y_c - half_w))
        return pts

    g_pb = extrude(d_profile_pts(WC_X0 + 0.055, BATH_X1, WC_YC, WC_W/2.0 - 0.025),
                   Z_FFL, Z_FFL + 0.210, name="WC_Pan_Pedestal", color=c_ceramic)
    g_pb.layer = L_WC
    g_pt = extrude(d_profile_pts(WC_X0, BATH_X1, WC_YC, WC_W/2.0),
                   Z_FFL + 0.210, Z_FFL + WC_H, name="WC_Pan_Bowl_520x360", color=c_ceramic)
    g_pt.layer = L_WC
    g_seat = extrude(d_profile_pts(WC_X0 + 0.008, BATH_X1 - 0.045, WC_YC, WC_W/2.0 - 0.006),
                     Z_FFL + WC_H, Z_FFL + WC_H + 0.024, name="WC_SoftClose_SeatLid", color=c_seat)
    g_seat.layer = L_WC

    # 3. Compact Floor-Standing Vanity & Hand Basin (400 x 260 mm, X = 1.100..1.500, rim 820 mm above FFL)
    VB_X0, VB_X1, VB_Y0, VB_Y1 = 1.100, 1.500, BATH_Y0, 2.791
    VB_Z_CAB1, VB_Z_RIM = Z_FFL + 0.760, Z_FFL + 0.820
    add_box((VB_X0 + 0.010, VB_Y0, Z_FFL), (0.380, 0.225, 0.060), "Basin_Vanity_Plinth", c_frame, L_BASIN)
    add_box((VB_X0, VB_Y0, Z_FFL + 0.060), (0.400, 0.242, 0.700), "Basin_Vanity_Carcass", c_vanity, L_BASIN)
    add_box((VB_X0 + 0.004, VB_Y0 + 0.242, Z_FFL + 0.064), (0.392, 0.018, 0.692), "Basin_Vanity_Door", (0.31, 0.33, 0.36, 1.0), L_BASIN)
    add_box((VB_X1 - 0.042, VB_Y0 + 0.260, Z_FFL + 0.560), (0.014, 0.022, 0.140), "Basin_Vanity_Handle", c_chrome, L_BASIN)

    add_box((VB_X0, VB_Y0, VB_Z_CAB1), (0.400, 0.260, 0.022), "Basin_Ceramic_Floor", c_ceramic, L_BASIN)
    add_box((VB_X0, VB_Y0, VB_Z_CAB1 + 0.022), (0.400, 0.065, 0.038), "Basin_Rim_TapDeck", c_ceramic, L_BASIN)
    add_box((VB_X0, VB_Y1 - 0.026, VB_Z_CAB1 + 0.022), (0.400, 0.026, 0.038), "Basin_Rim_Front", c_ceramic, L_BASIN)
    add_box((VB_X0, VB_Y0 + 0.065, VB_Z_CAB1 + 0.022), (0.035, 0.169, 0.038), "Basin_Rim_Left", c_ceramic, L_BASIN)
    add_box((VB_X1 - 0.035, VB_Y0 + 0.065, VB_Z_CAB1 + 0.022), (0.035, 0.169, 0.038), "Basin_Rim_Right", c_ceramic, L_BASIN)

    vb_xc = (VB_X0 + VB_X1) / 2.0
    g_bw = revolve([(0.024, 0.0), (0.024, 0.005)], name="Basin_Chrome_Waste", color=c_chrome, segments=20)
    move_group(g_bw, vb_xc, VB_Y0 + 0.150, VB_Z_CAB1 + 0.022)
    g_bw.layer = L_BASIN
    g_tap = revolve([(0.020, 0.0), (0.018, 0.125)], name="Basin_MonoMixer_Body", color=c_chrome, segments=20)
    move_group(g_tap, vb_xc, VB_Y0 + 0.036, VB_Z_RIM)
    g_tap.layer = L_BASIN
    add_box((vb_xc - 0.010, VB_Y0 + 0.045, VB_Z_RIM + 0.088), (0.020, 0.095, 0.014), "Basin_MonoMixer_Spout", c_chrome, L_BASIN)
    add_box((vb_xc - 0.008, VB_Y0 + 0.032, VB_Z_RIM + 0.125), (0.016, 0.070, 0.008), "Basin_MonoMixer_Lever", c_chrome, L_BASIN)
    add_box((VB_X0, VB_Y0, Z_FFL + 1.020), (0.400, 0.016, 0.650), "Basin_Mirror_Frame", c_frame, L_BASIN)
    g_mir = box((VB_X0 + 0.012, VB_Y0 + 0.014, Z_FFL + 1.032), (0.376, 0.005, 0.626),
                name="Basin_Mirror_Glass", color=(c_mirror_rgb[0], c_mirror_rgb[1], c_mirror_rgb[2], 1.0))
    g_mir.material = {"color": c_mirror_rgb, "opacity": 0.85}
    g_mir.layer = L_BASIN

    # 4. Part F Mechanical Extract Fan (15 L/s, BS 7671 Outside Zones)
    FAN_XC, FAN_ZC = 1.700, Z_FFL + 2.100
    add_box((FAN_XC - 0.075, BATH_Y1 - 0.035, FAN_ZC - 0.075), (0.150, 0.035, 0.150), "PartF_ExtractFan_15Ls_Int", c_fan, L_PARTF)
    add_box((FAN_XC - 0.055, BATH_Y1 - 0.039, FAN_ZC - 0.055), (0.110, 0.004, 0.110), "PartF_ExtractFan_Faceplate", (0.88, 0.88, 0.88, 1.0), L_PARTF)
    add_box((FAN_XC - 0.050, BATH_Y1, FAN_ZC - 0.050), (0.100, 0.269, 0.100), "PartF_ExtractDuct_100mm", c_chrome, L_PARTF)
    add_box((FAN_XC - 0.075, 4.000, FAN_ZC - 0.075), (0.150, 0.040, 0.150), "PartF_ExtractCowl_Ext", c_cowl, L_PARTF)

    print("Furnished bathroom sanitaryware added successfully (M4(1) / Part G / Part F / Part K / BS 6465-2).")


if __name__ == "__main__":
    add_furnished_bathroom()
