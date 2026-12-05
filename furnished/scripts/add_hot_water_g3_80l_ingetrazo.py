"""
Option 1 Hot Water System — Slimline 80L Electric Unvented Cylinder & Approved Document G3 Safety Group
=======================================================================================================
Adds layer `36_HotWater_Unvented_80L_G3` onto the furnished Granny Annex IngeTrazo model:
  - Ariston Velis Evo 80L horizontal slimline cylinder (1066 x 275 x 506 mm, 3.0 kW / 16A radial)
  - Warm oak floating kitchen wall shelf (X = 2.685 .. 3.700, Z = 1.630) + 16A DP isolator switch
  - Approved Document G3 safety kit: 8L potable expansion vessel, PRV manifold, visible air-gap tundish,
    and 22 mm copper D2 discharge pipe exiting rear external wall to safe wall-turned elbow @ Z = 140 mm
  - Direct short (< 2 m) insulated hot/cold branch feeds through X = 2.511 to bathroom shower & basin
"""


def add_hot_water_g3_80l():
    def ensure_layer(name):
        if not any(l.name == name for l in layers):
            layers.append(Layer(name))
        return name

    L_DHW     = ensure_layer("36_HotWater_Unvented_80L_G3")
    L_KITCHEN = "32_Kitchen_Galley_2400mm"
    INT_Y1    = 3.731

    c_cyl     = (0.95, 0.96, 0.97, 1.0)
    c_cyl_end = (0.86, 0.88, 0.90, 1.0)
    c_lcd     = (0.12, 0.14, 0.16, 1.0)
    c_copper  = (0.76, 0.44, 0.28, 1.0)
    c_insul   = (0.22, 0.23, 0.25, 1.0)
    c_tundish = (0.14, 0.14, 0.15, 1.0)
    c_vessel  = (0.93, 0.94, 0.96, 1.0)
    c_brass   = (0.78, 0.64, 0.26, 1.0)
    c_switch  = (0.94, 0.94, 0.93, 1.0)
    c_oak     = (0.74, 0.57, 0.37, 1.0)
    c_chrome  = (0.82, 0.85, 0.88, 1.0)

    def add_box(pos, size, name, color, layer):
        g = box(pos, size, name=name, color=color)
        g.layer = layer
        return g

    def move_group(g, dx, dy, dz):
        dv = QVector3D(dx, dy, dz)
        for v in list(g.mesh.vertices):
            g.mesh.move_vertex(v, dv)
        return g

    removed_cabs = {"Kitchen_WallCab_1", "Kitchen_WallCab_Door_1", "Kitchen_WallCab_2", "Kitchen_WallCab_Door_2"}
    groups[:] = [g for g in groups if g.name not in removed_cabs]

    add_box((2.685, INT_Y1 - 0.220, 1.630), (1.015, 0.220, 0.034), "Kitchen_Oak_WallShelf", c_oak, L_KITCHEN)

    CYL_X0, CYL_W, CYL_D, CYL_H, CYL_Z0 = 2.580, 1.066, 0.275, 0.506, 1.880
    CYL_Y0 = INT_Y1 - CYL_D

    add_box((CYL_X0 + 0.140, INT_Y1 - 0.014, CYL_Z0 + 0.110), (0.045, 0.014, 0.280), "DHW_WallBracket_L", c_chrome, L_DHW)
    add_box((CYL_X0 + CYL_W - 0.185, INT_Y1 - 0.014, CYL_Z0 + 0.110), (0.045, 0.014, 0.280), "DHW_WallBracket_R", c_chrome, L_DHW)
    add_box((CYL_X0 + 0.030, CYL_Y0, CYL_Z0), (CYL_W - 0.060, CYL_D, CYL_H), "DHW_Velis80L_MainBody", c_cyl, L_DHW)
    add_box((CYL_X0, CYL_Y0 + 0.008, CYL_Z0 + 0.008), (0.030, CYL_D - 0.016, CYL_H - 0.016), "DHW_Velis80L_EndCap_L", c_cyl_end, L_DHW)
    add_box((CYL_X0 + CYL_W - 0.030, CYL_Y0 + 0.008, CYL_Z0 + 0.008), (0.030, CYL_D - 0.016, CYL_H - 0.016), "DHW_Velis80L_EndCap_R", c_cyl_end, L_DHW)
    add_box((CYL_X0 + 0.085, CYL_Y0 - 0.005, CYL_Z0 + 0.185), (0.145, 0.005, 0.135), "DHW_Velis80L_ControlDisplay", c_lcd, L_DHW)
    add_box((3.665, INT_Y1 - 0.024, 1.700), (0.086, 0.024, 0.086), "DHW_IsolatorSwitch_16A", c_switch, L_DHW)

    g_p_hot = revolve([(0.014, 0.0), (0.014, CYL_Z0 - 0.620)], name="DHW_Pipe_HotOutlet_Insulated", color=c_insul, segments=14)
    move_group(g_p_hot, 2.615, INT_Y1 - 0.045, 0.620)
    g_p_hot.layer = L_DHW

    g_p_cold = revolve([(0.009, 0.0), (0.009, CYL_Z0 - 0.620)], name="DHW_Pipe_ColdInlet_15mm", color=c_copper, segments=14)
    move_group(g_p_cold, 2.655, INT_Y1 - 0.045, 0.620)
    g_p_cold.layer = L_DHW

    add_box((CYL_X0 - 0.045, INT_Y1 - 0.110, CYL_Z0 + 0.120), (0.045, 0.042, 0.060), "DHW_G3_TPRV_Valve", c_brass, L_DHW)

    g_d1 = revolve([(0.008, 0.0), (0.008, (CYL_Z0 + 0.120) - 1.560)], name="DHW_G3_D1_Pipe_15mm", color=c_copper, segments=14)
    move_group(g_d1, 2.555, INT_Y1 - 0.085, 1.560)
    g_d1.layer = L_DHW

    g_tun = revolve([(0.012, 0.000), (0.026, 0.065), (0.026, 0.090)], name="DHW_G3_Visual_Tundish", color=c_tundish, segments=20)
    move_group(g_tun, 2.555, INT_Y1 - 0.085, 1.470)
    g_tun.layer = L_DHW

    g_d2_in = revolve([(0.011, 0.0), (0.011, 1.470 - 0.420)], name="DHW_G3_D2_VerticalDrop_22mm", color=c_copper, segments=16)
    move_group(g_d2_in, 2.555, INT_Y1 - 0.085, 0.420)
    g_d2_in.layer = L_DHW

    add_box((2.544, INT_Y1 - 0.085, 0.409), (0.022, 4.035 - (INT_Y1 - 0.085), 0.022), "DHW_G3_D2_WallExit_22mm", c_copper, L_DHW)
    g_d2_ext = revolve([(0.011, 0.0), (0.011, 0.420 - 0.140)], name="DHW_G3_D2_ExtDrop_22mm", color=c_copper, segments=16)
    move_group(g_d2_ext, 2.555, 4.024, 0.140)
    g_d2_ext.layer = L_DHW
    add_box((2.544, 3.998, 0.130), (0.022, 0.036, 0.022), "DHW_G3_D2_WallTurnedElbow", c_copper, L_DHW)

    g_exp = revolve([(0.098, 0.000), (0.098, 0.280), (0.020, 0.300), (0.020, 0.320)],
                    name="DHW_G3_ExpansionVessel_8L", color=c_vessel, segments=24)
    move_group(g_exp, 2.940, INT_Y1 - 0.160, 0.410)
    g_exp.layer = L_DHW
    add_box((2.640, INT_Y1 - 0.140, 0.600), (0.280, 0.055, 0.055), "DHW_G3_InletControlGroup_PRV", c_brass, L_DHW)

    add_box((2.370, INT_Y1 - 0.055, 0.620), (0.255, 0.024, 0.024), "DHW_HotFeed_ToBathroom", c_insul, L_DHW)
    add_box((2.370, INT_Y1 - 0.095, 0.570), (0.295, 0.018, 0.018), "DHW_ColdFeed_ToBathroom", c_copper, L_DHW)

    print("Option 1 80L unvented cylinder & Approved Document G3 safety kit added successfully.")


if __name__ == "__main__":
    add_hot_water_g3_80l()
