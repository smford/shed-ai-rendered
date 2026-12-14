"""Generate 4 dimensioned vector SVG parcel placement plans + site/site-fit/index.html."""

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
    # Check inward using parcel centroid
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
    W, H = 1280, 620
    # Dual panel: Left (Full Parcel Overview x=20..650), Right (Enlarged West End x=675..1260)
    parts: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        "<style>",
        "  text { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }",
        "  .hdr { font-size: 16px; font-weight: 700; fill: #0f172a; }",
        "  .sub { font-size: 11.5px; fill: #475569; }",
        "  .lbl { font-size: 11px; font-weight: 700; fill: #0f172a; }",
        "  .dim { font-size: 11px; font-weight: 700; }",
        "  .dim-sm { font-size: 10px; font-weight: 600; fill: #334155; }",
        "</style>",
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        # Header band
        f'<rect x="0" y="0" width="{W}" height="56" fill="#f8fafc"/>',
        f'<line x1="0" y1="56" x2="{W}" y2="56" stroke="#cbd5e1" stroke-width="1"/>',
        f'<text x="22" y="25" class="hdr">{esc(opt.code)} — {esc(opt.title)} (Southend-on-Sea Parcel 36461505)</text>',
        f'<text x="22" y="44" class="sub">West Rear: {cl["west_min"]}–{cl["west_max"]} mm (Gutter {cl["gutter_min"]} mm) · North Side: {cl["north_min"]} mm · South Side: {cl["south_min"]} mm · Clear to House: {cl["house_dist"]/1000:.2f} m · Front Faces {opt.front_bearing_deg()}° ESE</text>',
        # Panel boxes
        '<rect x="18" y="72" width="632" height="530" rx="8" fill="#fcfcfb" stroke="#cbd5e1" stroke-width="1.2"/>',
        '<rect x="668" y="72" width="594" height="530" rx="8" fill="#fcfcfb" stroke="#cbd5e1" stroke-width="1.2"/>',
        '<text x="32" y="94" class="lbl">A. FULL PARCEL OVERVIEW (563.4 m² · TRUE NORTH UP)</text>',
        '<text x="682" y="94" class="lbl">B. ENLARGED WEST BOUNDARY SETBACK DETAIL (1.0 m GUIDE IN GREEN)</text>',
    ]

    # ---------- PANEL A: Full parcel ----------
    # Parcel bounds in plot metres: X in [-1, 50], Y in [-15.5, 13.5]
    p_minx, p_maxx = -2.2, 50.5
    p_miny, p_maxy = -16.2, 14.5
    sA = min(595.0 / (p_maxx - p_minx), 475.0 / (p_maxy - p_miny))
    oxA = 34.0 + (595.0 - (p_maxx - p_minx) * sA) * 0.5
    oyA = 582.0 - (475.0 - (p_maxy - p_miny) * sA) * 0.5

    def ax(x: float) -> float: return oxA + (x - p_minx) * sA
    def ay(y: float) -> float: return oyA - (y - p_miny) * sA
    def polyA(pts): return " ".join(f"{ax(x):.1f},{ay(y):.1f}" for x, y in pts)

    ws = opt.corners_m()
    gt = opt.gutter_corners_m()

    parts.append(f'<polygon points="{polyA(spg.PARCEL_M)}" fill="#e8f5e9" stroke="#dc2626" stroke-width="2"/>')
    parts.append(f'<polygon points="{polyA(spg.HOUSE_B1_M)}" fill="#cbd5e1" stroke="#334155" stroke-width="1.6" fill-opacity="0.9"/>')
    parts.append(f'<polygon points="{polyA(gt)}" fill="#1e293b"/>')
    parts.append(f'<polygon points="{polyA(ws)}" fill="#a66e38" fill-opacity="0.88" stroke="#1e293b" stroke-width="1.8"/>')
    # Highlight front cedar edge in bright gold-amber
    parts.append(f'<line x1="{ax(ws[1][0]):.1f}" y1="{ay(ws[1][1]):.1f}" x2="{ax(ws[2][0]):.1f}" y2="{ay(ws[2][1]):.1f}" stroke="#f59e0b" stroke-width="3.2"/>')

    # Indicative BRE 365 soakaway 6.5 m in front of workshop
    f_mid = (0.5 * (ws[1][0] + ws[2][0]), 0.5 * (ws[1][1] + ws[2][1]))
    sk = (f_mid[0] + 6.5 * opt.v_vec[0], f_mid[1] + 6.5 * opt.v_vec[1])
    parts.append(f'<rect x="{ax(sk[0])-11:.1f}" y="{ay(sk[1])-8:.1f}" width="22" height="16" fill="#dbeafe" stroke="#2563eb" stroke-width="1.3" stroke-dasharray="3,2"/>')
    parts.append(f'<text x="{ax(sk[0]):.1f}" y="{ay(sk[1])+21:.1f}" class="dim-sm" fill="#1d4ed8" text-anchor="middle">BRE 365 Soakaway (≥5m)</text>')

    # Distance line from front facade to house rear
    hx_m = 0.5 * (spg.HOUSE_B1_M[2][0] + spg.HOUSE_B1_M[3][0]) - 0.5
    hy_m = f_mid[1] + (hx_m - f_mid[0]) * (opt.v_vec[1] / opt.v_vec[0])
    parts.append(f'<line x1="{ax(f_mid[0]):.1f}" y1="{ay(f_mid[1]):.1f}" x2="{ax(hx_m):.1f}" y2="{ay(hy_m):.1f}" stroke="#0f766e" stroke-width="1.3" stroke-dasharray="4,3"/>')
    mx_d, my_d = 0.5 * (f_mid[0] + hx_m), 0.5 * (f_mid[1] + hy_m)
    parts.append(f'<rect x="{ax(mx_d)-52:.1f}" y="{ay(my_d)-21:.1f}" width="104" height="16" rx="3" fill="#ffffff" fill-opacity="0.92" stroke="#0f766e" stroke-width="0.8"/>')
    parts.append(f'<text x="{ax(mx_d):.1f}" y="{ay(my_d)-9.5:.1f}" class="dim" fill="#0f766e" text-anchor="middle">{cl["house_dist"]/1000:.2f} m to House</text>')

    # Labels
    hc_x = sum(x for x, _ in spg.HOUSE_B1_M) / 4.0
    hc_y = sum(y for _, y in spg.HOUSE_B1_M) / 4.0
    parts.append(f'<text x="{ax(hc_x):.1f}" y="{ay(hc_y):.1f}" class="lbl" text-anchor="middle">EXISTING HOUSE</text>')
    parts.append(f'<text x="{ax(hc_x):.1f}" y="{ay(hc_y)+14:.1f}" class="dim-sm" text-anchor="middle">(B1 · 129.4 m²)</text>')
    parts.append(f'<text x="{ax(spg.V9_M[0])-5:.1f}" y="{ay(spg.V9_M[1])-8:.1f}" class="dim-sm" fill="#991b1b">V9 (NW)</text>')
    parts.append(f'<text x="{ax(spg.V10_M[0])-5:.1f}" y="{ay(spg.V10_M[1])+14:.1f}" class="dim-sm" fill="#991b1b">V10 (SW)</text>')

    # Morning sun arrows & North arrow in Panel A
    parts.append('<g transform="translate(608, 130)">')
    parts.append('<line x1="0" y1="26" x2="0" y2="-16" stroke="#0f172a" stroke-width="2.2"/>')
    parts.append('<polygon points="0,-24 -6,-10 6,-10" fill="#0f172a"/>')
    parts.append('<text x="0" y="-28" class="lbl" text-anchor="middle">N</text></g>')
    parts.append('<text x="32" y="586" class="dim-sm">HMLR INSPIRE 36461505 (±0.3–1.0 m General Boundaries tolerance — verify exact fence width on site).</text>')

    # ---------- PANEL B: Zoomed West End ----------
    # Fit x in [-1.2, 16.5], y in [-4.5, 11.2] (captures V9, V10, and even Option C2 at +6.6m!)
    z_minx, z_maxx = -1.4, 15.8
    z_miny, z_maxy = -4.2, 11.0
    sB = min(560.0 / (z_maxx - z_minx), 470.0 / (z_maxy - z_miny))
    oxB = 685.0 + (560.0 - (z_maxx - z_minx) * sB) * 0.5
    oyB = 582.0 - (470.0 - (z_maxy - z_miny) * sB) * 0.5

    def bx(x: float) -> float: return oxB + (x - z_minx) * sB
    def by(y: float) -> float: return oyB - (y - z_miny) * sB
    def polyB(pts): return " ".join(f"{bx(x):.1f},{by(y):.1f}" for x, y in pts)

    # Clip path for Panel B
    parts.append('<defs><clipPath id="clipB"><rect x="670" y="102" width="590" height="496"/></clipPath></defs>')
    parts.append('<g clip-path="url(#clipB)">')
    parts.append(f'<polygon points="{polyB(spg.PARCEL_M)}" fill="#ecfdf5" stroke="#dc2626" stroke-width="2.5"/>')

    # 1.0 m green dashed setback envelope inside West, North, South boundaries
    w1a, w1b = _offset_segment_inward(spg.V10_M, spg.V9_M, 1.0)
    n1a, n1b = _offset_segment_inward(spg.V9_M, spg.V8_M, 1.0)
    s1a, s1b = _offset_segment_inward(spg.V10_M, spg.V11_M, 1.0)
    nw_1m = _line_intersect(w1a, w1b, n1a, n1b)
    sw_1m = _line_intersect(w1a, w1b, s1a, s1b)
    parts.append(f'<polyline points="{bx(n1b[0]):.1f},{by(n1b[1]):.1f} {bx(nw_1m[0]):.1f},{by(nw_1m[1]):.1f} {bx(sw_1m[0]):.1f},{by(sw_1m[1]):.1f} {bx(s1b[0]):.1f},{by(s1b[1]):.1f}" fill="none" stroke="#16a34a" stroke-width="1.6" stroke-dasharray="6,4"/>')

    # Rear gutter + workshop footprint
    parts.append(f'<polygon points="{polyB(gt)}" fill="#1e293b"/>')
    parts.append(f'<polygon points="{polyB(ws)}" fill="#a66e38" fill-opacity="0.24" stroke="#1e293b" stroke-width="2.2"/>')
    # Highlight cedar front edge & entrance pad
    parts.append(f'<line x1="{bx(ws[1][0]):.1f}" y1="{by(ws[1][1]):.1f}" x2="{bx(ws[2][0]):.1f}" y2="{by(ws[2][1]):.1f}" stroke="#b45309" stroke-width="4.5"/>')

    # Center workshop label
    wcx = sum(x for x, _ in ws) / 4.0
    wcy = sum(y for _, y in ws) / 4.0
    parts.append(f'<text x="{bx(wcx):.1f}" y="{by(wcy)-6:.1f}" class="lbl" text-anchor="middle">{opt.width_m:.1f} × {opt.depth_m:.1f} m</text>')
    parts.append(f'<text x="{bx(wcx):.1f}" y="{by(wcy)+9:.1f}" class="dim-sm" text-anchor="middle">GIA {opt.gia_m2:.2f} m² · H 3.5 m</text>')
    parts.append(f'<text x="{bx(wcx):.1f}" y="{by(wcy)+23:.1f}" class="dim-sm" fill="#92400e" text-anchor="middle">Cedar Front → {opt.front_bearing_deg()}° ESE</text>')

    # Helper to draw perpendicular clearance badge from tightest corner to boundary segment
    def draw_clearance(corners, seg_a, seg_b, label_prefix, val_mm, offset_px=(0, 0)):
        # Find tightest corner
        tight_p = min(corners, key=lambda p: spg.signed_inward_dist(p, seg_a, seg_b))
        # Project tight_p onto seg_a->seg_b
        abx, aby = seg_b[0] - seg_a[0], seg_b[1] - seg_a[1]
        t = ((tight_p[0] - seg_a[0]) * abx + (tight_p[1] - seg_a[1]) * aby) / (abx * abx + aby * aby)
        proj = (seg_a[0] + t * abx, seg_a[1] + t * aby)
        col = "#15803d" if val_mm >= 995 else ("#b45309" if val_mm >= 750 else "#dc2626")
        bg = "#dcfce7" if val_mm >= 995 else ("#fef3c7" if val_mm >= 750 else "#fee2e2")
        parts.append(f'<line x1="{bx(tight_p[0]):.1f}" y1="{by(tight_p[1]):.1f}" x2="{bx(proj[0]):.1f}" y2="{by(proj[1]):.1f}" stroke="{col}" stroke-width="2.2"/>')
        parts.append(f'<circle cx="{bx(tight_p[0]):.1f}" cy="{by(tight_p[1]):.1f}" r="3.2" fill="{col}"/>')
        parts.append(f'<circle cx="{bx(proj[0]):.1f}" cy="{by(proj[1]):.1f}" r="3.2" fill="{col}"/>')
        lx = 0.5 * (bx(tight_p[0]) + bx(proj[0])) + offset_px[0]
        ly = 0.5 * (by(tight_p[1]) + by(proj[1])) + offset_px[1]
        txt = f"{label_prefix}: {val_mm} mm"
        bw = len(txt) * 6.8 + 14
        parts.append(f'<rect x="{lx - bw/2:.1f}" y="{ly - 10:.1f}" width="{bw:.1f}" height="19" rx="4" fill="{bg}" stroke="{col}" stroke-width="1.1"/>')
        parts.append(f'<text x="{lx:.1f}" y="{ly + 3.5:.1f}" class="dim" fill="{col}" text-anchor="middle">{esc(txt)}</text>')

    draw_clearance(ws, spg.V9_M, spg.V8_M, "NORTH", cl["north_min"], (0, -24))
    draw_clearance(ws, spg.V10_M, spg.V11_M, "SOUTH", cl["south_min"], (0, 26))
    draw_clearance(ws, spg.V10_M, spg.V9_M, "WEST REAR", cl["west_min"], (0, -22) if opt.key == "option_c2" else (72, -16))

    # Label West fence length 9.63 m
    wm_x, wm_y = 0.5 * (spg.V9_M[0] + spg.V10_M[0]), 0.5 * (spg.V9_M[1] + spg.V10_M[1])
    parts.append(f'<text x="{bx(wm_x)-10:.1f}" y="{by(wm_y):.1f}" class="dim" fill="#991b1b" text-anchor="middle" transform="rotate(-83.3 {bx(wm_x)-10:.1f} {by(wm_y):.1f})">WEST FENCE 9.63 m (V9–V10)</text>')

    if opt.key == "option_c2":
        parts.append(f'<text x="{bx(3.2):.1f}" y="{by(4.2):.1f}" class="lbl" fill="#15803d" text-anchor="middle">~64 m² Screened</text>')
        parts.append(f'<text x="{bx(3.2):.1f}" y="{by(4.2)+15:.1f}" class="dim-sm" fill="#15803d" text-anchor="middle">Rear Utility Yard</text>')

    parts.append("</g>")
    # Legend footer inside Panel B
    parts.append('<text x="682" y="586" class="dim-sm">Red = Boundary · Green Dashed = 1.0 m Setback · Dark = 110 mm Gutter · Gold = Cedar Front</text>')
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
                <div><dt>Front Solar Aspect</dt><dd>{opt.front_bearing_deg()}° ESE (Morning Sun)</dd></div>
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
{card_head(opt, f"1.76 m Scale Man · 1.8 m Fences")}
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
{card_head(opt, "Scaled Vector Plan")}
            <button type="button" class="image-trigger svg-elev-trigger" data-sheet-open
              data-sheet-title="{esc(opt.code)} — True-Scale Dimensioned Site Placement Plan (Parcel 36461505)"
              data-sheet-svg="{esc(p_svg)}" data-sheet-pdf="">
              <img src="{esc(p_svg)}" alt="{esc(opt.code)} dimensioned vector site placement plan" loading="lazy">
            </button>
            <div class="compare-card-body">
              <p class="pack-summary">Click to zoom full-screen and inspect exact millimetre setback lines against the green <code>1.0 m</code> boundary guide and BRE 365 soakaway zone.</p>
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
                <td><code>{opt.width_m:.1f} m</code> wide</td>
                <td><code>{cl['west_min']}–{cl['west_max']} mm</code><br><span class="scale-tag">Gutter {cl['gutter_min']} mm</span></td>
                <td><code>{cl['north_min']} / {cl['south_min']} mm</code></td>
                <td><code>{cl['house_dist']/1000:.2f} m</code></td>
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
        brand_sub="Real Site Placement Study · HMLR Parcel 36461505 (Southend-on-Sea)",
    )

    page = f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Site Placement Options on Parcel 36461505 — UK Garden Outbuilding</title>
  <meta name="description" content="3D architectural site renders and dimensioned parcel plans comparing Options A, B, C1, and C2 on the actual 563.4 m² Southend-on-Sea land parcel (HMLR INSPIRE 36461505).">
  <link rel="stylesheet" href="../styles.css">
  <link rel="stylesheet" href="../drawings/drawings.css">
  <style>
    .site-grid-2 {{
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 1.25rem;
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
        <p class="eyebrow">Real Land Parcel Feasibility Study · HMLR INSPIRE 36461505 · Southend-on-Sea City Council</p>
        <h1>Parcel Placement Options: Visualizing the 9.63 m West Boundary</h1>
        <p class="lead">
          Modelled directly from <code>data_files/uk_parcel_36461505.dxf</code> (<code>563.37 m²</code> plot, True North up, existing house <code>~29.8 m</code> East). Because the leftmost (West) fence <code>V9–V10</code> measures <strong><code>9.63 m</code></strong> and is skewed <code>8.8°</code> to the side fences, compare all <strong>4 placement options</strong> below (shown with the <code>3.5 m</code> high, <code>4.5 m</code> deep workshop &amp; <code>1.80 m</code> boundary fences).
        </p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="#closeup-3d">Compare Close-Up Setbacks</a>
          <a class="btn btn-secondary" href="#garden-views">Garden Perspectives</a>
          <a class="btn btn-secondary" href="#scaled-plans">Dimensioned Plans</a>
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

    <section id="aerial-3d" class="section">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="eyebrow">01 · Full-Plot 3D Aerial Context (Click Any Image to Zoom Full-Screen)</p>
            <h2>Full Southend-on-Sea Garden &amp; Existing House Context</h2>
          </div>
        </div>
        <div class="site-grid-2">
{chr(10).join(aerial_cards)}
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

    <section id="scaled-plans" class="section section-alt">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="eyebrow">04 · True-Scale Vector Architectural Site Plans (Click to Zoom)</p>
            <h2>Exact Millimetre Clearances, 1.0 m Setback Guide &amp; Soakaway Siting</h2>
          </div>
        </div>
        <div class="site-grid-2">
{chr(10).join(plan_cards)}
        </div>
      </div>
    </section>

    <section id="placement-matrix" class="section">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="eyebrow">05 · Exact Parcel Clearances &amp; Regulatory Summary</p>
            <h2>Side-by-Side Placement &amp; Depth Matrix (Parcel 36461505)</h2>
          </div>
        </div>
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th>Placement Option</th>
                <th>Width</th>
                <th>West (Rear) Gap</th>
                <th>North / South Gaps</th>
                <th>Clear to House</th>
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
{render_footer("../", "UK Garden Outbuilding — Real Parcel 36461505 (Southend-on-Sea) Placement Study · 3D Renders & Vector Site Plans")}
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
