"""Generate 4 hand-measurable dimensioned SVG parcel setting-out plans + site/site-fit/index.html."""

from __future__ import annotations

import html
import math
import sys
from pathlib import Path

REPO_ROOT = Path("/Users/asc/git/shed-ai-rendered")
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import site_parcel_geometry as spg  # noqa: E402
from build_drawings_webpages import render_dialog, render_footer, render_header  # noqa: E402

SITE_FIT_DIR = REPO_ROOT / "site" / "site-fit"
RENDERS_DIR = SITE_FIT_DIR / "renders"


def esc(s: object) -> str:
    return html.escape(str(s), quote=True)


def _offset_segment_inward(a: tuple[float, float], b: tuple[float, float], dist_m: float) -> tuple[tuple[float, float], tuple[float, float]]:
    dx, dy = b[0] - a[0], b[1] - a[1]
    l = math.hypot(dx, dy)
    nx, ny = -dy / l, dx / l
    c = spg.CENTROID_M
    if (c[0] - a[0]) * nx + (c[1] - a[1]) * ny < 0:
        nx, ny = -nx, -ny
    return ((a[0] + dist_m * nx, a[1] + dist_m * ny), (b[0] + dist_m * nx, b[1] + dist_m * ny))


def _line_intersect(p1, p2, p3, p4):
    x1, y1 = p1; x2, y2 = p2; x3, y3 = p3; x4, y4 = p4
    denom = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    if abs(denom) < 1e-9:
        return p2
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / denom
    return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))


def build_option_svg(opt: spg.PlacementOption) -> Path:
    cl = opt.clearances_mm()
    hs = opt.hand_setting_out()
    W, H = 1360, 700
    parts: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        "<style>",
        "  text { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }",
        "  .hdr { font-size: 16.5px; font-weight: 700; fill: #0f172a; }",
        "  .sub { font-size: 11.5px; fill: #475569; }",
        "  .lbl { font-size: 11.5px; font-weight: 700; fill: #0f172a; }",
        "  .dim { font-size: 10.5px; font-weight: 700; }",
        "  .dim-sm { font-size: 9.8px; font-weight: 600; fill: #334155; }",
        "  .th { font-size: 10px; font-weight: 700; fill: #ffffff; }",
        "  .td { font-size: 10.5px; fill: #0f172a; }",
        "  .td-b { font-size: 10.5px; font-weight: 700; fill: #0f172a; }",
        "</style>",
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        # Header band
        f'<rect x="0" y="0" width="{W}" height="58" fill="#f8fafc"/>',
        f'<line x1="0" y1="58" x2="{W}" y2="58" stroke="#cbd5e1" stroke-width="1"/>',
        f'<text x="22" y="26" class="hdr">{esc(opt.code)} — {esc(opt.title)} · Hand Tape-Measure Setting-Out Plan</text>',
        f'<text x="22" y="45" class="sub">Southend-on-Sea Parcel 36461505 · Hook tape on Corner Post V9 (NW) or V10 (SW) · West: {cl["west_min"]}–{cl["west_max"]} mm · North: {cl["north_min"]} mm · South: {cl["south_min"]} mm · House: {cl["house_dist"]/1000:.2f} m</text>',
        # Panel frames
        '<rect x="18" y="72" width="600" height="362" rx="8" fill="#fcfcfb" stroke="#cbd5e1" stroke-width="1.2"/>',
        '<rect x="18" y="446" width="600" height="236" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>',
        '<rect x="634" y="72" width="708" height="610" rx="8" fill="#fcfcfb" stroke="#cbd5e1" stroke-width="1.2"/>',
        '<text x="32" y="94" class="lbl">A. FULL PARCEL OVERVIEW (563.4 m² · TRUE NORTH UP)</text>',
        '<text x="32" y="468" class="lbl">B. STEP-BY-STEP HAND TAPE-MEASURE RECIPE (FROM FENCE CORNER POSTS V9 &amp; V10)</text>',
        '<text x="648" y="94" class="lbl">C. ENLARGED SETTING-OUT PLAN — WALK ALONG FENCE + STEP INWARD + DIRECT TAPE CHECK</text>',
    ]

    # ---------- PANEL A: Full parcel (x=18..618, y=72..434) ----------
    p_minx, p_maxx = -2.5, 50.5
    p_miny, p_maxy = -16.0, 14.5
    sA = min(560.0 / (p_maxx - p_minx), 305.0 / (p_maxy - p_miny))
    oxA = 36.0 + (560.0 - (p_maxx - p_minx) * sA) * 0.5
    oyA = 414.0 - (305.0 - (p_maxy - p_miny) * sA) * 0.5

    def ax(x: float) -> float: return oxA + (x - p_minx) * sA
    def ay(y: float) -> float: return oyA - (y - p_miny) * sA
    def polyA(pts): return " ".join(f"{ax(x):.1f},{ay(y):.1f}" for x, y in pts)

    ws = opt.corners_m()  # [RS, FS, FN, RN]
    gt = opt.gutter_corners_m()

    parts.append(f'<polygon points="{polyA(spg.PARCEL_M)}" fill="#e8f5e9" stroke="#dc2626" stroke-width="1.8"/>')
    parts.append(f'<polygon points="{polyA(spg.HOUSE_B1_M)}" fill="#cbd5e1" stroke="#334155" stroke-width="1.5" fill-opacity="0.9"/>')
    parts.append(f'<polygon points="{polyA(gt)}" fill="#1e293b"/>')
    parts.append(f'<polygon points="{polyA(ws)}" fill="#a66e38" fill-opacity="0.88" stroke="#1e293b" stroke-width="1.6"/>')
    parts.append(f'<line x1="{ax(ws[1][0]):.1f}" y1="{ay(ws[1][1]):.1f}" x2="{ax(ws[2][0]):.1f}" y2="{ay(ws[2][1]):.1f}" stroke="#f59e0b" stroke-width="3"/>')

    # Soakaway & distance to house
    f_mid = (0.5 * (ws[1][0] + ws[2][0]), 0.5 * (ws[1][1] + ws[2][1]))
    sk = (f_mid[0] + 6.5 * opt.v_vec[0], f_mid[1] + 6.5 * opt.v_vec[1])
    parts.append(f'<rect x="{ax(sk[0])-10:.1f}" y="{ay(sk[1])-7:.1f}" width="20" height="14" fill="#dbeafe" stroke="#2563eb" stroke-width="1.2" stroke-dasharray="3,2"/>')
    parts.append(f'<text x="{ax(sk[0]):.1f}" y="{ay(sk[1])+19:.1f}" class="dim-sm" fill="#1d4ed8" text-anchor="middle">BRE 365 Soakaway (≥5m)</text>')

    hx_m = 0.5 * (spg.HOUSE_B1_M[2][0] + spg.HOUSE_B1_M[3][0]) - 0.5
    hy_m = f_mid[1] + (hx_m - f_mid[0]) * (opt.v_vec[1] / opt.v_vec[0])
    parts.append(f'<line x1="{ax(f_mid[0]):.1f}" y1="{ay(f_mid[1]):.1f}" x2="{ax(hx_m):.1f}" y2="{ay(hy_m):.1f}" stroke="#0f766e" stroke-width="1.2" stroke-dasharray="4,3"/>')
    mx_d, my_d = 0.5 * (f_mid[0] + hx_m), 0.5 * (f_mid[1] + hy_m)
    parts.append(f'<rect x="{ax(mx_d)-50:.1f}" y="{ay(my_d)-19:.1f}" width="100" height="15" rx="3" fill="#ffffff" fill-opacity="0.92" stroke="#0f766e" stroke-width="0.8"/>')
    parts.append(f'<text x="{ax(mx_d):.1f}" y="{ay(my_d)-8.5:.1f}" class="dim" fill="#0f766e" text-anchor="middle">{cl["house_dist"]/1000:.2f} m to House</text>')

    hc_x = sum(x for x, _ in spg.HOUSE_B1_M) / 4.0
    hc_y = sum(y for _, y in spg.HOUSE_B1_M) / 4.0
    parts.append(f'<text x="{ax(hc_x):.1f}" y="{ay(hc_y):.1f}" class="lbl" text-anchor="middle">EXISTING HOUSE</text>')
    parts.append(f'<text x="{ax(hc_x):.1f}" y="{ay(hc_y)+13:.1f}" class="dim-sm" text-anchor="middle">(B1 · 129.4 m²)</text>')
    parts.append(f'<circle cx="{ax(spg.V9_M[0]):.1f}" cy="{ay(spg.V9_M[1]):.1f}" r="3.5" fill="#dc2626"/>')
    parts.append(f'<circle cx="{ax(spg.V10_M[0]):.1f}" cy="{ay(spg.V10_M[1]):.1f}" r="3.5" fill="#dc2626"/>')
    parts.append(f'<text x="{ax(spg.V9_M[0])-4:.1f}" y="{ay(spg.V9_M[1])-8:.1f}" class="dim-sm" fill="#991b1b">V9 (NW)</text>')
    parts.append(f'<text x="{ax(spg.V10_M[0])-4:.1f}" y="{ay(spg.V10_M[1])+14:.1f}" class="dim-sm" fill="#991b1b">V10 (SW)</text>')
    parts.append('<g transform="translate(580, 126)"><line x1="0" y1="22" x2="0" y2="-14" stroke="#0f172a" stroke-width="2"/><polygon points="0,-21 -5,-9 5,-9" fill="#0f172a"/><text x="0" y="-25" class="lbl" text-anchor="middle">N</text></g>')

    # ---------- PANEL B: Hand Tape-Measure Recipe Table (x=30..606, y=478..672) ----------
    tx, ty = 30, 478
    cols = [118, 130, 110, 108, 110]
    headers = ["Workshop Corner", "Hook Tape On", "Walk Along Fence", "Step Inward (90°)", "Direct Tape Check"]
    parts.append(f'<rect x="{tx}" y="{ty}" width="{sum(cols)}" height="24" rx="3" fill="#1e293b"/>')
    cx = tx
    for w_c, h_t in zip(cols, headers):
        parts.append(f'<text x="{cx + 7}" y="{ty + 15.5}" class="th">{esc(h_t)}</text>')
        cx += w_c

    rows_data = [
        ("RN (Rear-North)",  "V9 (NW Post) · North", f"{hs['RN_from_V9']['along_m']:.2f} m",  f"{hs['RN_from_V9']['perp_m']:.2f} m ({int(round(hs['RN_from_V9']['perp_m']*1000))}mm)",  f"{hs['RN_from_V9']['direct_m']:.2f} m"),
        ("FN (Front-North)", "V9 (NW Post) · North", f"{hs['FN_from_V9']['along_m']:.2f} m",  f"{hs['FN_from_V9']['perp_m']:.2f} m ({int(round(hs['FN_from_V9']['perp_m']*1000))}mm)",  f"{hs['FN_from_V9']['direct_m']:.2f} m"),
        ("RS (Rear-South)",  "V10 (SW Post) · South", f"{hs['RS_from_V10']['along_m']:.2f} m", f"{hs['RS_from_V10']['perp_m']:.2f} m ({int(round(hs['RS_from_V10']['perp_m']*1000))}mm)", f"{hs['RS_from_V10']['direct_m']:.2f} m"),
        ("FS (Front-South)", "V10 (SW Post) · South", f"{hs['FS_from_V10']['along_m']:.2f} m", f"{hs['FS_from_V10']['perp_m']:.2f} m ({int(round(hs['FS_from_V10']['perp_m']*1000))}mm)", f"{hs['FS_from_V10']['direct_m']:.2f} m"),
    ]
    for ri, row in enumerate(rows_data):
        ry = ty + 24 + ri * 28
        fill_r = "#ffffff" if ri % 2 == 0 else "#f1f5f9"
        parts.append(f'<rect x="{tx}" y="{ry}" width="{sum(cols)}" height="28" fill="{fill_r}" stroke="#cbd5e1" stroke-width="0.6"/>')
        cx = tx
        for ci, (w_c, val) in enumerate(zip(cols, row)):
            cls = "td-b" if ci in (0, 2, 4) else "td"
            col_fill = "#1d4ed8" if ci == 2 else ("#7c3aed" if ci == 4 else "#0f172a")
            parts.append(f'<text x="{cx + 7}" y="{ry + 17.5}" class="{cls}" fill="{col_fill}">{esc(val)}</text>')
            cx += w_c

    # Squaring check callout below table
    sq_y = ty + 24 + 4 * 28 + 14
    parts.append(f'<rect x="{tx}" y="{sq_y}" width="{sum(cols)}" height="44" rx="5" fill="#fef3c7" stroke="#d97706" stroke-width="1"/>')
    parts.append(f'<text x="{tx + 10}" y="{sq_y + 17}" class="td-b" fill="#92400e">Final Peg Verification (Squaring Check):</text>')
    parts.append(f'<text x="{tx + 10}" y="{sq_y + 33}" class="dim-sm" fill="#78350f">Sides = {opt.width_m:.1f} × {opt.depth_m:.1f} m · Diagonals RS↔FN &amp; RN↔FS = {hs["diag_m"]:.2f} m · West gap = {cl["west_min"]/1000:.2f}–{cl["west_max"]/1000:.2f} m</text>')

    # ---------- PANEL C: Zoomed West End Setting-Out Plan (x=634..1342, y=72..682) ----------
    if opt.key == "option_c2":
        z_minx, z_maxx = -2.4, 16.5
        z_miny, z_maxy = -5.6, 12.2
    else:
        z_minx, z_maxx = -2.6, 11.4
        z_miny, z_maxy = -4.2, 12.2

    sB = min(668.0 / (z_maxx - z_minx), 530.0 / (z_maxy - z_miny))
    oxB = 654.0 + (668.0 - (z_maxx - z_minx) * sB) * 0.5
    oyB = 646.0 - (530.0 - (z_maxy - z_miny) * sB) * 0.5

    def bx(x: float) -> float: return oxB + (x - z_minx) * sB
    def by(y: float) -> float: return oyB - (y - z_miny) * sB
    def polyB(pts): return " ".join(f"{bx(x):.1f},{by(y):.1f}" for x, y in pts)

    parts.append('<defs><clipPath id="clipC"><rect x="636" y="102" width="704" height="552"/></clipPath></defs>')
    parts.append('<g clip-path="url(#clipC)">')
    parts.append(f'<polygon points="{polyB(spg.PARCEL_M)}" fill="#ecfdf5" stroke="#dc2626" stroke-width="2.5"/>')

    # 1.0 m green dashed setback guide
    w1a, w1b = _offset_segment_inward(spg.V10_M, spg.V9_M, 1.0)
    n1a, n1b = _offset_segment_inward(spg.V9_M, spg.V8_M, 1.0)
    s1a, s1b = _offset_segment_inward(spg.V10_M, spg.V11_M, 1.0)
    nw_1m = _line_intersect(w1a, w1b, n1a, n1b)
    sw_1m = _line_intersect(w1a, w1b, s1a, s1b)
    parts.append(f'<polyline points="{bx(n1b[0]):.1f},{by(n1b[1]):.1f} {bx(nw_1m[0]):.1f},{by(nw_1m[1]):.1f} {bx(sw_1m[0]):.1f},{by(sw_1m[1]):.1f} {bx(s1b[0]):.1f},{by(s1b[1]):.1f}" fill="none" stroke="#16a34a" stroke-width="1.5" stroke-dasharray="6,4"/>')

    # Rear gutter + workshop footprint
    parts.append(f'<polygon points="{polyB(gt)}" fill="#1e293b"/>')
    parts.append(f'<polygon points="{polyB(ws)}" fill="#a66e38" fill-opacity="0.22" stroke="#1e293b" stroke-width="2.2"/>')
    parts.append(f'<line x1="{bx(ws[1][0]):.1f}" y1="{by(ws[1][1]):.1f}" x2="{bx(ws[2][0]):.1f}" y2="{by(ws[2][1]):.1f}" stroke="#b45309" stroke-width="4.5"/>')

    # Building squaring diagonal inside workshop (RS <-> FN)
    rs, fs, fn, rn = ws
    parts.append(f'<line x1="{bx(rs[0]):.1f}" y1="{by(rs[1]):.1f}" x2="{bx(fn[0]):.1f}" y2="{by(fn[1]):.1f}" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5,4"/>')

    # Center workshop label
    wcx = sum(x for x, _ in ws) / 4.0
    wcy = sum(y for _, y in ws) / 4.0
    parts.append(f'<rect x="{bx(wcx)-74:.1f}" y="{by(wcy)-26:.1f}" width="148" height="54" rx="5" fill="#ffffff" fill-opacity="0.88" stroke="#cbd5e1" stroke-width="0.8"/>')
    parts.append(f'<text x="{bx(wcx):.1f}" y="{by(wcy)-10:.1f}" class="lbl" text-anchor="middle">{opt.width_m:.1f} × {opt.depth_m:.1f} m (H 3.5 m)</text>')
    parts.append(f'<text x="{bx(wcx):.1f}" y="{by(wcy)+5:.1f}" class="dim-sm" text-anchor="middle">GIA {opt.gia_m2:.2f} m² · Diag {hs["diag_m"]:.2f} m</text>')
    parts.append(f'<text x="{bx(wcx):.1f}" y="{by(wcy)+20:.1f}" class="dim-sm" fill="#92400e" text-anchor="middle">Cedar Front → {opt.front_bearing_deg()}° ESE</text>')

    # Helper to draw a pill label
    def pill(cx_p, cy_p, txt, col, bg):
        bw = len(txt) * 6.4 + 12
        parts.append(f'<rect x="{cx_p - bw/2:.1f}" y="{cy_p - 9.5:.1f}" width="{bw:.1f}" height="18" rx="4" fill="{bg}" stroke="{col}" stroke-width="1.1"/>')
        parts.append(f'<text x="{cx_p:.1f}" y="{cy_p + 3.2:.1f}" class="dim" fill="{col}" text-anchor="middle">{esc(txt)}</text>')

    # 1) Direct purple dashed tape lines from corner posts V9 -> RN and V10 -> RS (placed cleanly in open space!)
    rn_dir_pos = (bx(spg.V9_M[0]) - 52, by(spg.V9_M[1]) + 34) if opt.key != "option_c2" else (0.5 * (bx(spg.V9_M[0]) + bx(rn[0])) - 10, 0.5 * (by(spg.V9_M[1]) + by(rn[1])) + 16)
    rs_dir_pos = (bx(rs[0]) + 54, by(rs[1]) - 18) if opt.key != "option_c2" else (0.5 * (bx(spg.V10_M[0]) + bx(rs[0])) - 6, 0.5 * (by(spg.V10_M[1]) + by(rs[1])) - 18)

    for post, corner, label, lpos in [
        (spg.V9_M, rn, f"Direct {hs['RN_from_V9']['direct_m']:.2f} m", rn_dir_pos),
        (spg.V10_M, rs, f"Direct {hs['RS_from_V10']['direct_m']:.2f} m", rs_dir_pos),
    ]:
        parts.append(f'<line x1="{bx(post[0]):.1f}" y1="{by(post[1]):.1f}" x2="{bx(corner[0]):.1f}" y2="{by(corner[1]):.1f}" stroke="#7c3aed" stroke-width="1.8" stroke-dasharray="5,3"/>')
        mx, my = 0.5 * (bx(post[0]) + bx(corner[0])), 0.5 * (by(post[1]) + by(corner[1]))
        if math.hypot(lpos[0] - mx, lpos[1] - my) > 28:
            parts.append(f'<line x1="{mx:.1f}" y1="{my:.1f}" x2="{lpos[0]:.1f}" y2="{lpos[1]:.1f}" stroke="#7c3aed" stroke-width="0.9" stroke-dasharray="2,2"/>')
        pill(lpos[0], lpos[1], label, "#6d28d9", "#f3e8ff")

    # 2) Fence-walk blue lines + perpendicular inward step lines for ALL 4 workshop corners (RN, FN, RS, FS)
    def draw_fence_offset(post, corner, info, tag_along, side_sign: float, along_tier: int):
        proj = info["proj"]
        perp_mm = int(round(info["perp_m"] * 1000))
        col_p = "#15803d" if perp_mm >= 995 else ("#b45309" if perp_mm >= 750 else "#dc2626")
        bg_p = "#dcfce7" if perp_mm >= 995 else ("#fef3c7" if perp_mm >= 750 else "#fee2e2")
        # Perpendicular line from fence tick (proj) to workshop corner
        parts.append(f'<line x1="{bx(proj[0]):.1f}" y1="{by(proj[1]):.1f}" x2="{bx(corner[0]):.1f}" y2="{by(corner[1]):.1f}" stroke="{col_p}" stroke-width="2.0"/>')
        parts.append(f'<circle cx="{bx(proj[0]):.1f}" cy="{by(proj[1]):.1f}" r="3.2" fill="#1d4ed8"/>')
        # Inward offset pill placed cleanly to the RIGHT of the perpendicular line (never touching V9/V10 or West fence!)
        px_m, py_m = 0.5 * (bx(proj[0]) + bx(corner[0])), 0.5 * (by(proj[1]) + by(corner[1]))
        pill(px_m + 31, py_m + (2 if tag_along in ("RN", "FN") else -2), f"{info['perp_m']:.2f} m", col_p, bg_p)

        # Fence-walk dimension line OUTSIDE the boundary with generous 32 px tier spacing
        fx, fy = bx(proj[0]) - bx(post[0]), by(proj[1]) - by(post[1])
        fl = math.hypot(fx, fy)
        if fl < 1:
            return
        nx_p, ny_p = -fy / fl, fx / fl
        if (side_sign < 0 and ny_p > 0) or (side_sign > 0 and ny_p < 0):
            nx_p, ny_p = -nx_p, -ny_p
        off_d = 20.0 + along_tier * 32.0
        p1x, p1y = bx(post[0]) + nx_p * off_d, by(post[1]) + ny_p * off_d
        p2x, p2y = bx(proj[0]) + nx_p * off_d, by(proj[1]) + ny_p * off_d
        parts.append(f'<line x1="{bx(post[0]):.1f}" y1="{by(post[1]):.1f}" x2="{p1x + nx_p*4:.1f}" y2="{p1y + ny_p*4:.1f}" stroke="#64748b" stroke-width="0.9" stroke-dasharray="2,2"/>')
        parts.append(f'<line x1="{bx(proj[0]):.1f}" y1="{by(proj[1]):.1f}" x2="{p2x + nx_p*4:.1f}" y2="{p2y + ny_p*4:.1f}" stroke="#64748b" stroke-width="0.9" stroke-dasharray="2,2"/>')
        parts.append(f'<line x1="{p1x:.1f}" y1="{p1y:.1f}" x2="{p2x:.1f}" y2="{p2y:.1f}" stroke="#1d4ed8" stroke-width="1.6"/>')
        parts.append(f'<circle cx="{p1x:.1f}" cy="{p1y:.1f}" r="2.5" fill="#1d4ed8"/>')
        parts.append(f'<circle cx="{p2x:.1f}" cy="{p2y:.1f}" r="2.5" fill="#1d4ed8"/>')
        # Place short pill at t=0.50 (or slightly right if segment is very short like 0.87m)
        t_lbl = 0.58 if along_tier == 1 else (0.50 if fl > 80 else 1.25)
        mx_a = p1x + (p2x - p1x) * t_lbl
        my_a = p1y + (p2y - p1y) * t_lbl
        pill(mx_a, my_a, f"{info['along_m']:.2f} m → {tag_along}", "#1d4ed8", "#eff6ff")

    draw_fence_offset(spg.V9_M, rn, hs["RN_from_V9"], "RN", side_sign=-1, along_tier=0)
    draw_fence_offset(spg.V9_M, fn, hs["FN_from_V9"], "FN", side_sign=-1, along_tier=1)
    draw_fence_offset(spg.V10_M, rs, hs["RS_from_V10"], "RS", side_sign=+1, along_tier=0)
    draw_fence_offset(spg.V10_M, fs, hs["FS_from_V10"], "FS", side_sign=+1, along_tier=1)

    # Corner markers for workshop corners RN, FN, RS, FS
    for c_pt, c_lbl, dx_l, dy_l in [
        (rn, "RN", 13, 14),
        (fn, "FN", -14, 14),
        (rs, "RS", 13, -10),
        (fs, "FS", -14, -10),
    ]:
        parts.append(f'<circle cx="{bx(c_pt[0]):.1f}" cy="{by(c_pt[1]):.1f}" r="4.2" fill="#0f172a" stroke="#ffffff" stroke-width="1.2"/>')
        parts.append(f'<text x="{bx(c_pt[0])+dx_l:.1f}" y="{by(c_pt[1])+dy_l:.1f}" class="lbl" text-anchor="middle">{c_lbl}</text>')

    # Bold red target circles for Property Corner Posts V9 & V10 (labels cleanly to the LEFT of West fence!)
    for p_pt, p_lbl, dx_p, dy_p in [
        (spg.V9_M, "V9 (NW POST)", -54, 4),
        (spg.V10_M, "V10 (SW POST)", -56, 4),
    ]:
        parts.append(f'<circle cx="{bx(p_pt[0]):.1f}" cy="{by(p_pt[1]):.1f}" r="6.5" fill="#dc2626" stroke="#ffffff" stroke-width="2"/>')
        parts.append(f'<text x="{bx(p_pt[0])+dx_p:.1f}" y="{by(p_pt[1])+dy_p:.1f}" class="dim" fill="#991b1b" text-anchor="middle">{p_lbl}</text>')

    # West fence label
    wm_x, wm_y = 0.5 * (spg.V9_M[0] + spg.V10_M[0]), 0.5 * (spg.V9_M[1] + spg.V10_M[1])
    parts.append(f'<text x="{bx(wm_x)-14:.1f}" y="{by(wm_y):.1f}" class="dim" fill="#991b1b" text-anchor="middle" transform="rotate(-83.3 {bx(wm_x)-14:.1f} {by(wm_y):.1f})">WEST FENCE 9.63 m (V9–V10)</text>')

    if opt.key == "option_c2":
        parts.append(f'<text x="{bx(3.1):.1f}" y="{by(4.2):.1f}" class="lbl" fill="#15803d" text-anchor="middle">~64 m² Screened</text>')
        parts.append(f'<text x="{bx(3.1):.1f}" y="{by(4.2)+15:.1f}" class="dim-sm" fill="#15803d" text-anchor="middle">Rear Utility Yard</text>')

    parts.append("</g>")
    parts.append('<text x="648" y="669" class="dim-sm">Blue = Walk Along Fence from V9/V10 · Green/Amber/Red = Step Inward 90° · Purple = Direct Tape Check from Corner Post</text>')
    parts.append("</svg>")

    out = RENDERS_DIR / f"{opt.key}_plan.svg"
    out.write_text("\n".join(parts), encoding="utf-8")
    return out


def build_site_fit_html(opts: list[spg.PlacementOption]) -> None:
    def card_head(opt: spg.PlacementOption, extra_badge: str | None = None) -> str:
        b_txt = extra_badge or opt.badge
        b_cls = f"compare-badge {opt.badge_cls}".strip()
        return f"""            <div class="compare-card-head">
              <h3>{esc(opt.code)} — {esc(opt.title)}</h3>
              <span class="{b_cls}">{esc(b_txt)}</span>
            </div>"""

    aerial_cards = []
    closeup_cards = []
    garden_cards = []
    plan_cards = []
    matrix_rows = []

    for opt in opts:
        cl = opt.clearances_mm()
        hs = opt.hand_setting_out()
        a_src = f"./renders/{opt.key}_01_aerial.png"
        g_src = f"./renders/{opt.key}_02_garden.png"
        c_src = f"./renders/{opt.key}_03_closeup.png"
        p_svg = f"./renders/{opt.key}_plan.svg"

        aerial_cards.append(
            f"""          <article class="compare-card">
{card_head(opt)}
            <button type="button" class="image-trigger" data-sheet-open
              data-sheet-title="{esc(opt.code)}: {esc(opt.title)} — Full Parcel 3D Aerial View"
              data-sheet-svg="{esc(a_src)}" data-sheet-pdf="">
              <img src="{esc(a_src)}" alt="{esc(opt.code)} full Southend-on-Sea parcel 3D aerial view" width="1600" height="900">
            </button>
            <div class="compare-card-body">
              <dl class="compare-specs-mini">
                <div><dt>North / South Gaps</dt><dd>{cl['north_min']} / {cl['south_min']} mm</dd></div>
                <div><dt>West Rear / Gutter</dt><dd>{cl['west_min']}–{cl['west_max']} mm ({cl['gutter_min']} mm)</dd></div>
                <div><dt>Clear Lawn to House</dt><dd>{cl['house_dist']/1000:.2f} m</dd></div>
                <div><dt>Direct Tape (V9→RN / V10→RS)</dt><dd>{hs['RN_from_V9']['direct_m']:.2f} m / {hs['RS_from_V10']['direct_m']:.2f} m</dd></div>
              </dl>
              <p class="pack-summary">{esc(opt.notes)}</p>
            </div>
          </article>"""
        )

        closeup_cards.append(
            f"""          <article class="compare-card">
{card_head(opt, f"N {cl['north_min']} · S {cl['south_min']} · W {cl['west_min']} mm")}
            <button type="button" class="image-trigger" data-sheet-open
              data-sheet-title="{esc(opt.code)} — Close-Up 3D Setbacks &amp; Side Maintenance Alleys"
              data-sheet-svg="{esc(c_src)}" data-sheet-pdf="">
              <img src="{esc(c_src)}" alt="{esc(opt.code)} close-up 3D boundary setbacks view" width="1600" height="900" loading="lazy">
            </button>
            <div class="compare-card-body">
              <p class="pack-summary"><strong>{esc(opt.subtitle)}:</strong> Side alleys measure <code>{cl['north_min']} mm</code> (North) and <code>{cl['south_min']} mm</code> (South); rear wall clearance is <code>{cl['west_min']}–{cl['west_max']} mm</code>.</p>
            </div>
          </article>"""
        )

        garden_cards.append(
            f"""          <article class="compare-card">
{card_head(opt, "1.76 m Scale Man · 1.8 m Fences")}
            <button type="button" class="image-trigger" data-sheet-open
              data-sheet-title="{esc(opt.code)} — Garden Eye-Level View Looking West Toward Cedar Facade"
              data-sheet-svg="{esc(g_src)}" data-sheet-pdf="">
              <img src="{esc(g_src)}" alt="{esc(opt.code)} garden perspective looking toward Western Red Cedar facade" width="1600" height="900" loading="lazy">
            </button>
            <div class="compare-card-body">
              <p class="pack-summary">Matched garden camera showing how the <code>3.50 m</code> cedar front rises above the <code>1.80 m</code> boundary fences relative to the <code>1.76 m</code> average UK adult male scale figure.</p>
            </div>
          </article>"""
        )

        plan_cards.append(
            f"""          <article class="compare-card">
{card_head(opt, f"Diag Check {hs['diag_m']:.2f} m")}
            <button type="button" class="image-trigger svg-elev-trigger" data-sheet-open
              data-sheet-title="{esc(opt.code)} — Hand Tape-Measure Setting-Out Plan (Parcel 36461505)"
              data-sheet-svg="{esc(p_svg)}" data-sheet-pdf="">
              <img src="{esc(p_svg)}" alt="{esc(opt.code)} hand tape-measure setting-out plan" style="aspect-ratio:1360/700;" loading="lazy">
            </button>
            <div class="compare-card-body">
              <table class="mini-tape-table" aria-label="Hand tape-measure coordinates for {esc(opt.code)}">
                <thead>
                  <tr><th>Corner</th><th>From Post</th><th>Along Fence</th><th>Inward 90°</th><th>Direct Tape</th></tr>
                </thead>
                <tbody>
                  <tr><td><strong>RN</strong></td><td>V9 (NW)</td><td><code>{hs['RN_from_V9']['along_m']:.2f} m</code></td><td><code>{hs['RN_from_V9']['perp_m']:.2f} m</code></td><td><code>{hs['RN_from_V9']['direct_m']:.2f} m</code></td></tr>
                  <tr><td><strong>FN</strong></td><td>V9 (NW)</td><td><code>{hs['FN_from_V9']['along_m']:.2f} m</code></td><td><code>{hs['FN_from_V9']['perp_m']:.2f} m</code></td><td><code>{hs['FN_from_V9']['direct_m']:.2f} m</code></td></tr>
                  <tr><td><strong>RS</strong></td><td>V10 (SW)</td><td><code>{hs['RS_from_V10']['along_m']:.2f} m</code></td><td><code>{hs['RS_from_V10']['perp_m']:.2f} m</code></td><td><code>{hs['RS_from_V10']['direct_m']:.2f} m</code></td></tr>
                  <tr><td><strong>FS</strong></td><td>V10 (SW)</td><td><code>{hs['FS_from_V10']['along_m']:.2f} m</code></td><td><code>{hs['FS_from_V10']['perp_m']:.2f} m</code></td><td><code>{hs['FS_from_V10']['direct_m']:.2f} m</code></td></tr>
                </tbody>
              </table>
              <p class="pack-summary" style="margin-top:0.25rem;">Final squaring check: opposite peg diagonals <code>RS↔FN</code> &amp; <code>RN↔FS</code> must both measure <strong><code>{hs['diag_m']:.2f} m</code></strong>. Click diagram above to zoom full-screen.</p>
            </div>
          </article>"""
        )

        fire_status = (
            "≥1.0 m all 3 sides (Euroclass A1 steel also fitted)"
            if min(cl["north_min"], cl["south_min"], cl["west_min"]) >= 995
            else "<1.0 m side corners — COMPLIANT via Euroclass A1 non-combustible steel walls"
        )
        gia_40 = round((opt.width_m - 0.538) * (4.0 - 0.525), 2)
        gia_45 = round((opt.width_m - 0.538) * (4.5 - 0.525), 2)
        gia_50 = round((opt.width_m - 0.538) * (5.0 - 0.525), 2)
        matrix_rows.append(
            f"""              <tr>
                <td><strong>{esc(opt.code)}</strong><br><span class="scale-tag">{esc(opt.subtitle)}</span></td>
                <td><code>{opt.width_m:.1f} m</code></td>
                <td><code>{hs['RN_from_V9']['along_m']:.2f} m</code> / <code>{hs['RN_from_V9']['perp_m']:.2f} m</code><br><span class="scale-tag">Direct {hs['RN_from_V9']['direct_m']:.2f} m</span></td>
                <td><code>{hs['RS_from_V10']['along_m']:.2f} m</code> / <code>{hs['RS_from_V10']['perp_m']:.2f} m</code><br><span class="scale-tag">Direct {hs['RS_from_V10']['direct_m']:.2f} m</span></td>
                <td><code>{cl['west_min']}–{cl['west_max']} mm</code></td>
                <td><code>{gia_40:.2f}</code> / <code>{gia_45:.2f}</code> / <code>{gia_50:.2f} m²</code></td>
                <td>{esc(fire_status)}</td>
              </tr>"""
        )

    header = render_header(
        root_rel="../",
        active_nav="site-fit",
        active_height=None,
        height_link_fn=lambda tag: f"../index.html?height={tag}",
        compare_href="../compare/index.html",
        brand_sub="Real Site Placement & Hand Setting-Out · Parcel 36461505 (Southend-on-Sea)",
    )

    page = f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Site Placement &amp; Hand Setting-Out on Parcel 36461505 — UK Garden Outbuilding</title>
  <meta name="description" content="3D site renders and hand tape-measure setting-out plans from property corner posts V9 and V10 comparing Options A, B, C1, and C2 on Southend-on-Sea Parcel 36461505.">
  <link rel="stylesheet" href="../styles.css">
  <link rel="stylesheet" href="../drawings/drawings.css">
  <style>
    .site-grid-2 {{
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 1.25rem;
    }}
    .mini-tape-table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 0.78rem;
      margin-top: 0.2rem;
    }}
    .mini-tape-table th,
    .mini-tape-table td {{
      padding: 0.32rem 0.42rem;
      border: 1px solid var(--border);
      text-align: left;
    }}
    .mini-tape-table th {{
      background: var(--surface-alt);
      font-weight: 700;
      color: var(--ink);
    }}
    .tape-howto {{
      background: #eff6ff;
      border: 1px solid #bfdbfe;
      border-left: 4px solid #1d4ed8;
      border-radius: var(--radius);
      padding: 1rem 1.2rem;
      margin-bottom: 1.25rem;
      font-size: 0.9rem;
    }}
    .tape-howto h3 {{
      margin: 0 0 0.45rem;
      font-size: 1rem;
      color: #1e3a8a;
    }}
    .tape-howto ol {{
      margin: 0;
      padding-left: 1.25rem;
      display: grid;
      gap: 0.25rem;
    }}
    @media (max-width: 900px) {{
      .site-grid-2 {{
        grid-template-columns: 1fr;
      }}
    }}
  </style>
</head>
<body>
{header}

  <main>
    <section class="drawings-hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="../index.html">3D BIM Showcase</a>
          <span aria-hidden="true">/</span>
          <span>Site Fit (Parcel 36461505)</span>
        </nav>
        <p class="eyebrow">Real Land Parcel Feasibility &amp; Hand Setting-Out · HMLR INSPIRE 36461505 · Southend-on-Sea</p>
        <h1>Parcel Placement Options &amp; Tape-Measure Setting-Out</h1>
        <p class="lead">
          Modelled directly from <code>data_files/uk_parcel_36461505.dxf</code> (<code>563.37 m²</code> plot, True North up, existing house <code>~29.8 m</code> East). Every option below includes exact <strong>hand tape-measure distances from your two rear corner fence posts (<code>V9</code> NW &amp; <code>V10</code> SW)</strong> so you can walk out with a tape measure and peg the footprint straight onto the lawn.
        </p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="#scaled-plans">Hand Tape-Measure Plans</a>
          <a class="btn btn-secondary" href="#closeup-3d">Close-Up 3D Setbacks</a>
          <a class="btn btn-secondary" href="#garden-views">Garden Perspectives</a>
          <a class="btn btn-secondary" href="#placement-matrix">Clearance Matrix</a>
        </div>
      </div>
    </section>

    <section class="metrics-band" aria-label="Parcel key metrics">
      <div class="container metrics-grid">
        <div class="metric-card">
          <span class="metric-value">563.37 m²</span>
          <span class="metric-label">Total Plot (House 23% · Workshop ≤9.2% Curtilage)</span>
        </div>
        <div class="metric-card">
          <span class="metric-value">9.63 m West</span>
          <span class="metric-label">V9–V10 Width (Widens to 11.58 m Near House)</span>
        </div>
        <div class="metric-card">
          <span class="metric-value">105.5° ESE</span>
          <span class="metric-label">Front Glazing Aspect (Morning Sun · Low Part O Risk)</span>
        </div>
        <div class="metric-card">
          <span class="metric-value">~24 m Lawn</span>
          <span class="metric-label">Clear to House (Ample BRE 365 Soakaway Space)</span>
        </div>
      </div>
    </section>

    <section id="scaled-plans" class="section">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="eyebrow">01 · Easy Hand Tape-Measure Setting-Out Plans (Click Any Plan to Zoom Full-Screen)</p>
            <h2>Peg Out Any Option Using Your Two Back Corner Fence Posts (V9 &amp; V10)</h2>
          </div>
        </div>

        <div class="tape-howto">
          <h3>How to Measure Out Any Option by Hand in 5 Minutes (1 Tape Measure + 4 Garden Pegs)</h3>
          <ol>
            <li><strong>North Side (from Corner Post <code>V9</code> — back-right post when standing in the garden looking at the West fence):</strong> Hook your tape on <code>V9</code>, walk East along the North fence to the two blue <em>Along Fence</em> marks, then measure <code>90°</code> straight into the lawn by the <em>Inward</em> distance to place pegs <strong><code>RN</code></strong> and <strong><code>FN</code></strong>.</li>
            <li><strong>South Side (from Corner Post <code>V10</code> — back-left post):</strong> Hook your tape on <code>V10</code>, walk East along the South fence to the two blue <em>Along Fence</em> marks, then measure <code>90°</code> inward to place pegs <strong><code>RS</code></strong> and <strong><code>FS</code></strong>.</li>
            <li><strong>Double-Check Accuracy:</strong> Pull the tape straight from post <code>V9 → RN</code> and post <code>V10 → RS</code> to match the purple <em>Direct Tape</em> numbers, then check that both workshop diagonals (<code>RS↔FN</code> and <code>RN↔FS</code>) match the exact <strong>Diag Check</strong> (<code>9.18 m</code> for <code>8.0×4.5 m</code>, <code>8.75 m</code> for <code>7.5×4.5 m</code>).</li>
          </ol>
        </div>

        <div class="site-grid-2">
{chr(10).join(plan_cards)}
        </div>
      </div>
    </section>

    <section id="closeup-3d" class="section section-alt">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="eyebrow">02 · Matched Close-Up 3D Bird's-Eye Camera at West Boundary V9–V10</p>
            <h2>Side Alleys, Rear Gutter Gap &amp; Corner Setback Comparison</h2>
          </div>
        </div>
        <div class="site-grid-2">
{chr(10).join(closeup_cards)}
        </div>
      </div>
    </section>

    <section id="garden-views" class="section">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="eyebrow">03 · Matched Garden Perspective Looking West Toward Cedar Facade</p>
            <h2>Visual Squareness, 3.5 m Height Above 1.8 m Fences &amp; 1.76 m Scale</h2>
          </div>
        </div>
        <div class="site-grid-2">
{chr(10).join(garden_cards)}
        </div>
      </div>
    </section>

    <section id="aerial-3d" class="section section-alt">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="eyebrow">04 · Full-Plot 3D Aerial Context (Click Any Image to Zoom Full-Screen)</p>
            <h2>Full Southend-on-Sea Garden &amp; Existing House Context</h2>
          </div>
        </div>
        <div class="site-grid-2">
{chr(10).join(aerial_cards)}
        </div>
      </div>
    </section>

    <section id="placement-matrix" class="section">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="eyebrow">05 · Exact Parcel Clearances, Hand Tape Coordinates &amp; Regulatory Summary</p>
            <h2>Side-by-Side Placement &amp; Depth Matrix (Parcel 36461505)</h2>
          </div>
        </div>
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th>Placement Option</th>
                <th>Width</th>
                <th>RN from V9 (Along / Inward)</th>
                <th>RS from V10 (Along / Inward)</th>
                <th>West (Rear) Gap</th>
                <th>GIA @ 4.0 / 4.5 / 5.0 m Depth</th>
                <th>Part B Fire &amp; Maintenance Status</th>
              </tr>
            </thead>
            <tbody>
{chr(10).join(matrix_rows)}
            </tbody>
          </table>
        </div>
        <p style="margin-top:0.85rem;font-size:0.86rem;color:var(--ink-muted);">
          <strong>Site Survey Note:</strong> HMLR INSPIRE General Boundaries carry a typical <code>±0.3–1.0 m</code> tolerance. Tape-measure the physical North-to-South fence width at <code>1 m</code> and <code>5 m</code> in from the West fence before locking final width, and check existing foul manhole invert depth + SWA cable sizing (<code>10–16 mm²</code>) for the <code>~25–30 m</code> run back to the house.
        </p>
      </div>
    </section>
  </main>

{render_dialog()}
{render_footer("../", "UK Garden Outbuilding — Real Parcel 36461505 (Southend-on-Sea) Placement & Hand Setting-Out Study")}
  <script type="module" src="../drawings/drawings.js"></script>
</body>
</html>
"""
    SITE_FIT_DIR.mkdir(parents=True, exist_ok=True)
    (SITE_FIT_DIR / "index.html").write_text(page, encoding="utf-8")


def main() -> None:
    RENDERS_DIR.mkdir(parents=True, exist_ok=True)
    opts = spg.get_options()
    for opt in opts:
        p = build_option_svg(opt)
        print("Wrote", p.relative_to(REPO_ROOT))
    build_site_fit_html(opts)
    print("Wrote site/site-fit/index.html")


if __name__ == "__main__":
    main()
