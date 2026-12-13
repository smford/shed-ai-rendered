"""
UK CIAT Architectural & Technical CAD Drawing Engine (ISO A3 Landscape Vector SVG -> PDF)
=========================================================================================
Generates mathematically scaled ISO A3 (420 x 297 mm) architectural SVG drawings with
BS EN ISO 19650 title blocks, graphic scale bars, North arrows, dimension chains,
level markers, hatch patterns, callouts, and schedules, then compiles crisp 100% vector
A3 PDFs via Headless Google Chrome.

Coordinate system on sheet:
    1 SVG unit = 1.0 mm on ISO A3 Landscape paper (0..420 X, 0..297 Y, Y downwards).
"""

from __future__ import annotations

import csv
import html
import math
import os
import subprocess
import tempfile
from pathlib import Path
from typing import Iterable, Sequence

REPO_ROOT = Path("/Users/asc/git/shed-ai-rendered")
DRAWINGS_ROOT = REPO_ROOT / "drawings"
CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# ==============================================================================
# MASTER VERIFIED BUILDING DIMENSIONS (MILLIMETRES)
# ==============================================================================
EXT_W = 8000.0
EXT_D = 4000.0
BOUND_L = -1000.0
BOUND_R = 9000.0
BOUND_REAR = 5000.0

STR_X0, STR_X1 = 145.0, 7855.0   # 7710 mm structural frame width
STR_Y0, STR_Y1 = 132.0, 3855.0   # 3723 mm structural frame depth

FW_Y0, FW_Y1 = 132.0, 238.0      # Front 106 mm LGSF stud zone
RW_Y0, RW_Y1 = 3749.0, 3855.0    # Rear 106 mm LGSF stud zone
LW_X0, LW_X1 = 145.0, 251.0      # Left 106 mm LGSF stud zone
RT_X0, RT_X1 = 7749.0, 7855.0    # Right 106 mm LGSF stud zone

INT_X0, INT_X1 = 269.0, 7731.0   # 7462 mm clear internal width
INT_Y0, INT_Y1 = 256.0, 3731.0   # 3475 mm clear internal depth (25.93 m2 GIA)

Z_GROUND = 0.0
Z_SCREW_T = 50.0
Z_PEST_T = 53.0
Z_JOIST_T = 159.0
Z_PIR_T = 209.0
Z_FFL = 231.0
Z_SKIRT_T = 376.0
Z_WSILL = 426.0
Z_LHEAD = 2331.0
Z_CLER_B = 2439.0
Z_CLER_T = 2739.0

ROOF_SLOPE = -280.0 / 4000.0     # -0.070 (4.00 deg)
Y_ROOF_OVERHANG = 4045.0         # 45 mm rear overhang
Y_GUTTER_OUT = 4110.0            # 110 mm rear gutter -> 890 mm to rear boundary

# Washroom / WC (Back-left corner, long side along rear wall, upgraded 838mm pocket door)
BATH_X0, BATH_X1 = 269.0, 2369.0       # 2100 mm internal X
BATH_Y0, BATH_Y1 = 2531.0, 3731.0      # 1200 mm internal Y (2.52 m2)
BATH_PART_FRONT_Y0, BATH_PART_FRONT_Y1 = 2389.0, 2531.0  # 142 mm partition
BATH_PART_RIGHT_X0, BATH_PART_RIGHT_X1 = 2369.0, 2511.0  # 142 mm partition
POCKET_SVC_X1 = 642.0                  # 373 mm solid left service wall (269..642)
POCKET_CAS_X1 = 1531.0                 # 889 mm steel pocket cassette (642..1531)
POCKET_DOOR_X0, POCKET_DOOR_X1 = 1531.0, 2369.0  # 838 mm nominal pocket doorway
POCKET_DOOR_H = 1981.0                 # Z = 231..2212 (10 mm undercut at bottom)

SCREW_XS = [150.0, 2075.0, 4000.0, 5925.0, 7850.0]
SCREW_YS = [150.0, 2000.0, 3850.0]

FLOOR_JOIST_XS = [4000.0 + 400.0 * m for m in range(-9, 10)]  # 19 interior joists @ 400 c/c
REAR_STUD_XS = [4000.0 + 600.0 * m for m in range(-6, 7)]     # 13 studs @ 600 c/c
SIDE_STUD_YS = [800.0, 1400.0, 2000.0, 2600.0, 3200.0]        # 5 interior studs @ 600 c/c

# Front openings: (id, name, x0, x1, z0, z1)
FRONT_OPENINGS = [
    ("W1", "Front Left Window", 1000.0, 2000.0, 426.0, 2331.0),
    ("D1", "Central French Door", 3000.0, 5000.0, 231.0, 2331.0),
    ("W2", "Front Right Window", 6000.0, 7000.0, 426.0, 2331.0),
    ("C1", "Clerestory Left", 650.0, 2650.0, 2439.0, 2739.0),
    ("C2", "Clerestory Centre", 3000.0, 5000.0, 2439.0, 2739.0),
    ("C3", "Clerestory Right", 5350.0, 7350.0, 2439.0, 2739.0),
]

PROJECT_META = {
    "project": "PROPOSED DETACHED HOBBY WORKSHOP & HOME GYM (INCIDENTAL OUTBUILDING)",
    "subtitle": "Future-Proofed to Habitable Fabric Standard (Unfurnished Shell)",
    "site": "TBC — Site Address & Postcode",
    "client": "TBC",
    "lpa": "TBC — Local Planning Authority",
    "rev": "P01",
    "date": "2026-12-13",
    "author": "CIAT BIM/CAD",
}


def z_roof_top(y: float) -> float:
    return 3000.0 + ROOF_SLOPE * y


def z_joist_top(y: float) -> float:
    return 2845.0 + ROOF_SLOPE * y


def z_joist_bot(y: float) -> float:
    return 2739.0 + ROOF_SLOPE * y


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


# ==============================================================================
# SVG SHEET BUILDER
# ==============================================================================
class A3Sheet:
    """ISO A3 Landscape (420 x 297 mm) architectural CAD sheet."""

    W = 420.0
    H = 297.0

    def __init__(
        self,
        dwg_no: str,
        title: str,
        pack_label: str,
        scale_text: str,
        status: str,
        rev: str = PROJECT_META["rev"],
    ):
        self.dwg_no = dwg_no
        self.title = title
        self.pack_label = pack_label
        self.scale_text = scale_text
        self.status = status
        self.rev = rev
        self.elements: list[str] = []
        self.defs: list[str] = []
        self._init_patterns()
        self._draw_border_and_titleblock()

    def _init_patterns(self) -> None:
        self.defs.append(
            """
            <style>
              text { font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; }
              .halo { paint-order: stroke; stroke: #FFFFFF; stroke-width: 0.9; stroke-linejoin: round; }
              .halo-sm { paint-order: stroke; stroke: #FFFFFF; stroke-width: 0.65; stroke-linejoin: round; }
            </style>
            <pattern id="hatch-steel" width="2.4" height="2.4" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
              <rect width="2.4" height="2.4" fill="#E2E8F0"/>
              <line x1="0" y1="0" x2="0" y2="2.4" stroke="#64748B" stroke-width="0.22"/>
            </pattern>
            <pattern id="hatch-pir" width="3.0" height="3.0" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
              <rect width="3.0" height="3.0" fill="#FEF3C7"/>
              <line x1="0" y1="0" x2="0" y2="3.0" stroke="#D97706" stroke-width="0.16"/>
              <line x1="0" y1="0" x2="3.0" y2="0" stroke="#D97706" stroke-width="0.16"/>
            </pattern>
            <pattern id="hatch-rockwool" width="3.2" height="2.4" patternUnits="userSpaceOnUse">
              <rect width="3.2" height="2.4" fill="#F5ECD7"/>
              <path d="M 0,1.2 Q 0.8,0.2 1.6,1.2 T 3.2,1.2" fill="none" stroke="#A68B5B" stroke-width="0.18"/>
            </pattern>
            <pattern id="hatch-osb" width="2.8" height="2.8" patternUnits="userSpaceOnUse">
              <rect width="2.8" height="2.8" fill="#E7D2B0"/>
              <line x1="0.3" y1="0.6" x2="1.2" y2="0.9" stroke="#9C7A47" stroke-width="0.18"/>
              <line x1="1.6" y1="1.9" x2="2.5" y2="1.5" stroke="#9C7A47" stroke-width="0.18"/>
              <line x1="0.5" y1="2.3" x2="1.3" y2="2.1" stroke="#9C7A47" stroke-width="0.15"/>
            </pattern>
            <pattern id="hatch-earth" width="6.0" height="6.0" patternUnits="userSpaceOnUse">
              <rect width="6.0" height="6.0" fill="#F4F1EA"/>
              <line x1="0" y1="6" x2="3" y2="3" stroke="#9CA3AF" stroke-width="0.18"/>
              <line x1="1.5" y1="6" x2="4.5" y2="3" stroke="#9CA3AF" stroke-width="0.18"/>
              <line x1="3" y1="6" x2="6" y2="3" stroke="#9CA3AF" stroke-width="0.18"/>
              <line x1="0" y1="0" x2="3" y2="3" stroke="#9CA3AF" stroke-width="0.18"/>
              <line x1="1.5" y1="0" x2="4.5" y2="3" stroke="#9CA3AF" stroke-width="0.18"/>
            </pattern>
            <pattern id="hatch-cedar" width="1.8" height="8.0" patternUnits="userSpaceOnUse">
              <rect width="1.8" height="8.0" fill="#C48850"/>
              <line x1="0" y1="0" x2="0" y2="8.0" stroke="#8C5828" stroke-width="0.18"/>
            </pattern>
            <pattern id="hatch-anth-rib" width="2.0" height="8.0" patternUnits="userSpaceOnUse">
              <rect width="2.0" height="8.0" fill="#3B4048"/>
              <rect x="0.0" y="0" width="0.7" height="8.0" fill="#4B525C"/>
              <line x1="0" y1="0" x2="0" y2="8.0" stroke="#1F2328" stroke-width="0.14"/>
            </pattern>
            <pattern id="hatch-roof-rib" width="3.33" height="8.0" patternUnits="userSpaceOnUse">
              <rect width="3.33" height="8.0" fill="#3E444D"/>
              <rect x="1.2" y="0" width="0.75" height="8.0" fill="#525965"/>
              <line x1="1.2" y1="0" x2="1.2" y2="8.0" stroke="#22262C" stroke-width="0.14"/>
              <line x1="1.95" y1="0" x2="1.95" y2="8.0" stroke="#22262C" stroke-width="0.14"/>
            </pattern>
            <pattern id="hatch-timber" width="2.4" height="2.4" patternUnits="userSpaceOnUse">
              <rect width="2.4" height="2.4" fill="#FDE68A"/>
              <line x1="0" y1="0" x2="2.4" y2="2.4" stroke="#B45309" stroke-width="0.16"/>
              <line x1="2.4" y1="0" x2="0" y2="2.4" stroke="#B45309" stroke-width="0.16"/>
            </pattern>
            <pattern id="hatch-zone1" width="2.5" height="2.5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
              <rect width="2.5" height="2.5" fill="#DBEAFE" fill-opacity="0.55"/>
              <line x1="0" y1="0" x2="0" y2="2.5" stroke="#2563EB" stroke-width="0.22"/>
            </pattern>
            <pattern id="hatch-zone2" width="3.0" height="3.0" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">
              <rect width="3.0" height="3.0" fill="#E0F2FE" fill-opacity="0.45"/>
              <line x1="0" y1="0" x2="0" y2="3.0" stroke="#0284C7" stroke-width="0.18" stroke-dasharray="0.9,0.6"/>
            </pattern>
            <marker id="arrow-end" viewBox="0 0 6 6" refX="5" refY="3" markerWidth="2.6" markerHeight="2.6" orient="auto">
              <path d="M 0,1 L 5.5,3 L 0,5 z" fill="#1F2937"/>
            </marker>
            <marker id="arrow-blue" viewBox="0 0 6 6" refX="5" refY="3" markerWidth="2.8" markerHeight="2.8" orient="auto">
              <path d="M 0,1 L 5.5,3 L 0,5 z" fill="#1D4ED8"/>
            </marker>
            <marker id="arrow-red" viewBox="0 0 6 6" refX="5" refY="3" markerWidth="2.8" markerHeight="2.8" orient="auto">
              <path d="M 0,1 L 5.5,3 L 0,5 z" fill="#DC2626"/>
            </marker>
            """
        )

    def add(self, snippet: str) -> None:
        self.elements.append(snippet)

    def rect(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        fill: str = "none",
        stroke: str = "#111827",
        sw: float = 0.25,
        dash: str = "",
        opacity: float = 1.0,
        rx: float = 0.0,
    ) -> None:
        extra = ""
        if dash:
            extra += f' stroke-dasharray="{dash}"'
        if opacity < 1.0:
            extra += f' fill-opacity="{opacity:.2f}"'
        if rx > 0:
            extra += f' rx="{rx:.2f}"'
        self.add(
            f'<rect x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw:.3f}"{extra}/>'
        )

    def line(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        stroke: str = "#111827",
        sw: float = 0.25,
        dash: str = "",
        marker_end: str = "",
    ) -> None:
        extra = ""
        if dash:
            extra += f' stroke-dasharray="{dash}"'
        if marker_end:
            extra += f' marker-end="url(#{marker_end})"'
        self.add(
            f'<line x1="{x1:.3f}" y1="{y1:.3f}" x2="{x2:.3f}" y2="{y2:.3f}" '
            f'stroke="{stroke}" stroke-width="{sw:.3f}"{extra}/>'
        )

    def poly(
        self,
        pts: Sequence[tuple[float, float]],
        fill: str = "none",
        stroke: str = "#111827",
        sw: float = 0.25,
        dash: str = "",
        close: bool = True,
        opacity: float = 1.0,
    ) -> None:
        pstr = " ".join(f"{x:.3f},{y:.3f}" for x, y in pts)
        tag = "polygon" if close else "polyline"
        extra = ""
        if dash:
            extra += f' stroke-dasharray="{dash}"'
        if opacity < 1.0:
            extra += f' fill-opacity="{opacity:.2f}"'
        self.add(
            f'<{tag} points="{pstr}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.3f}"{extra}/>'
        )

    def circle(
        self,
        cx: float,
        cy: float,
        r: float,
        fill: str = "none",
        stroke: str = "#111827",
        sw: float = 0.25,
        dash: str = "",
    ) -> None:
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(
            f'<circle cx="{cx:.3f}" cy="{cy:.3f}" r="{r:.3f}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw:.3f}"{extra}/>'
        )

    def text(
        self,
        x: float,
        y: float,
        content: str,
        size: float = 2.6,
        weight: str = "normal",
        fill: str = "#111827",
        anchor: str = "start",
        rotate: float = 0.0,
        halo: bool = False,
        italic: bool = False,
    ) -> None:
        tf = f' transform="rotate({rotate:.2f} {x:.3f} {y:.3f})"' if rotate else ""
        cls = ' class="halo"' if halo else ""
        st = ' font-style="italic"' if italic else ""
        self.add(
            f'<text x="{x:.3f}" y="{y:.3f}" font-size="{size:.2f}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}"{tf}{cls}{st}>{esc(content)}</text>'
        )

    def text_lines(
        self,
        x: float,
        y: float,
        lines: Sequence[str],
        size: float = 2.2,
        leading: float = 3.0,
        weight: str = "normal",
        fill: str = "#1F2937",
        anchor: str = "start",
        halo: bool = False,
    ) -> None:
        for i, ln in enumerate(lines):
            self.text(x, y + i * leading, ln, size=size, weight=weight, fill=fill, anchor=anchor, halo=halo)

    def _draw_border_and_titleblock(self) -> None:
        # Clean white background
        self.rect(0, 0, self.W, self.H, fill="#FFFFFF", stroke="none", sw=0)
        # Outer & inner A3 drawing frame
        self.rect(8, 8, 404, 281, fill="none", stroke="#111827", sw=0.55)
        self.rect(9.5, 9.5, 401, 278, fill="none", stroke="#374151", sw=0.18)

        # Subtle reference grid ticks on border (A-D vertically, 1-6 horizontally)
        for i, ch in enumerate(["1", "2", "3", "4", "5", "6"]):
            cx = 9.5 + (i + 0.5) * (401.0 / 6.0)
            self.text(cx, 7.2, ch, size=1.8, fill="#6B7280", anchor="middle")
            self.text(cx, 291.0, ch, size=1.8, fill="#6B7280", anchor="middle")
            if i > 0:
                tx = 9.5 + i * (401.0 / 6.0)
                self.line(tx, 8.0, tx, 9.5, stroke="#6B7280", sw=0.18)
                self.line(tx, 287.5, tx, 289.0, stroke="#6B7280", sw=0.18)
        for i, ch in enumerate(["A", "B", "C", "D"]):
            cy = 9.5 + (i + 0.5) * (278.0 / 4.0)
            self.text(6.6, cy + 0.6, ch, size=1.8, fill="#6B7280", anchor="middle")
            self.text(413.4, cy + 0.6, ch, size=1.8, fill="#6B7280", anchor="middle")
            if i > 0:
                ty = 9.5 + i * (278.0 / 4.0)
                self.line(8.0, ty, 9.5, ty, stroke="#6B7280", sw=0.18)
                self.line(410.5, ty, 412.0, ty, stroke="#6B7280", sw=0.18)

        # BS EN ISO 19650 Title Block (bottom-right: X=284..410.5, Y=238..287.5 -> 126.5 x 49.5 mm)
        tx0, ty0, tw, th = 284.0, 238.0, 126.5, 49.5
        self.rect(tx0, ty0, tw, th, fill="#FFFFFF", stroke="#111827", sw=0.45)

        # Top banner inside title block (pack & status)
        self.rect(tx0, ty0, tw, 7.5, fill="#1E293B", stroke="#111827", sw=0.3)
        self.text(tx0 + 2.5, ty0 + 5.0, self.pack_label.upper(), size=2.35, weight="bold", fill="#FFFFFF")
        self.text(tx0 + tw - 2.5, ty0 + 5.0, f"ISO A3  |  {PROJECT_META['date']}", size=1.9, fill="#CBD5E1", anchor="end")

        # Row 2: Project & Site
        self.line(tx0, ty0 + 18.5, tx0 + tw, ty0 + 18.5, stroke="#374151", sw=0.22)
        self.text(tx0 + 2.5, ty0 + 10.6, "PROJECT", size=1.55, weight="bold", fill="#64748B")
        self.text(tx0 + 2.5, ty0 + 13.5, PROJECT_META["project"], size=2.05, weight="bold", fill="#0F172A")
        self.text(tx0 + 2.5, ty0 + 16.5, f"Site: {PROJECT_META['site']}   |   Client: {PROJECT_META['client']}", size=1.8, fill="#334155")

        # Row 3: Drawing Title
        self.line(tx0, ty0 + 30.0, tx0 + tw, ty0 + 30.0, stroke="#374151", sw=0.22)
        self.text(tx0 + 2.5, ty0 + 21.4, "DRAWING TITLE", size=1.55, weight="bold", fill="#64748B")
        self.text(tx0 + 2.5, ty0 + 25.0, self.title, size=2.7, weight="bold", fill="#0F172A")
        self.text(tx0 + 2.5, ty0 + 28.2, f"Status: {self.status}", size=1.85, weight="bold", fill="#B45309")

        # Row 4: Drawing No | Scale | Rev
        self.line(tx0, ty0 + 41.5, tx0 + tw, ty0 + 41.5, stroke="#374151", sw=0.22)
        c1, c2 = tx0 + 52.0, tx0 + 106.0
        self.line(c1, ty0 + 30.0, c1, ty0 + 41.5, stroke="#374151", sw=0.22)
        self.line(c2, ty0 + 30.0, c2, ty0 + 41.5, stroke="#374151", sw=0.22)

        self.text(tx0 + 2.5, ty0 + 33.0, "DRAWING NO.", size=1.55, weight="bold", fill="#64748B")
        self.text(tx0 + 2.5, ty0 + 38.8, self.dwg_no, size=4.0, weight="bold", fill="#0F172A")

        self.text(c1 + 2.2, ty0 + 33.0, "SCALE @ A3", size=1.55, weight="bold", fill="#64748B")
        self.text(c1 + 2.2, ty0 + 38.2, self.scale_text, size=2.6, weight="bold", fill="#0F172A")

        self.text(c2 + 2.2, ty0 + 33.0, "REV", size=1.55, weight="bold", fill="#64748B")
        self.text(c2 + 2.2, ty0 + 38.5, self.rev, size=3.4, weight="bold", fill="#0F172A")

        # Row 5: Legal disclaimer bar
        self.rect(tx0, ty0 + 41.5, tw, 8.0, fill="#F8FAFC", stroke="none", sw=0)
        self.text(
            tx0 + 2.5,
            ty0 + 44.6,
            "DO NOT SCALE — WORK TO FIGURED DIMENSIONS. ALL DIMENSIONS IN MILLIMETRES.",
            size=1.55,
            weight="bold",
            fill="#334155",
        )
        self.text(
            tx0 + 2.5,
            ty0 + 47.7,
            f"LPA: {PROJECT_META['lpa']}  |  Unfurnished Incidental Outbuilding (Future-Proofed Fabric)",
            size=1.55,
            fill="#475569",
        )

    # ------------------------------------------------------------------
    # CAD ANNOTATION WIDGETS
    # ------------------------------------------------------------------
    def view_title(self, x: float, y: float, title: str, scale: str = "") -> None:
        self.text(x, y, title.upper(), size=3.2, weight="bold", fill="#0F172A")
        w_line = max(36.0, len(title) * 1.95 + (len(scale) * 1.5 if scale else 0))
        self.line(x, y + 1.2, x + w_line, y + 1.2, stroke="#0F172A", sw=0.4)
        if scale:
            self.text(x, y + 4.0, f"SCALE {scale} @ A3", size=2.0, weight="bold", fill="#475569")

    def north_arrow(self, cx: float, cy: float, r: float = 6.5, label: str = "N (TBC)") -> None:
        self.circle(cx, cy, r, fill="#FFFFFF", stroke="#111827", sw=0.25)
        self.poly([(cx, cy - r), (cx + r * 0.42, cy + r * 0.55), (cx, cy + r * 0.18)], fill="#111827", stroke="#111827", sw=0.18)
        self.poly([(cx, cy - r), (cx - r * 0.42, cy + r * 0.55), (cx, cy + r * 0.18)], fill="#FFFFFF", stroke="#111827", sw=0.18)
        self.text(cx, cy - r - 1.4, label, size=2.1, weight="bold", fill="#0F172A", anchor="middle")

    def scale_bar(self, x: float, y: float, denom: int) -> None:
        # Pick clean length in real metres so bar is ~40..60 mm wide on paper
        if denom >= 200:
            step_m, steps = 2, 5  # 10 m -> 50 mm @ 1:200
        elif denom >= 100:
            step_m, steps = 1, 5  # 5 m -> 50 mm @ 1:100
        elif denom >= 50:
            step_m, steps = 0.5, 5  # 2.5 m -> 50 mm @ 1:50
        elif denom >= 25:
            step_m, steps = 0.25, 4  # 1.0 m -> 40 mm @ 1:25
        elif denom >= 20:
            step_m, steps = 0.2, 5  # 1.0 m -> 50 mm @ 1:20
        else:
            step_m, steps = 0.1, 5  # 0.5 m -> 50 mm @ 1:10

        seg_mm = (step_m * 1000.0) / denom
        bar_h = 1.8
        self.text(x, y - 1.5, f"GRAPHIC SCALE 1:{denom} (METRES)", size=1.8, weight="bold", fill="#334155")
        for i in range(steps):
            fill = "#111827" if i % 2 == 0 else "#FFFFFF"
            self.rect(x + i * seg_mm, y, seg_mm, bar_h, fill=fill, stroke="#111827", sw=0.2)
            val = i * step_m
            lbl = f"{int(val)}" if abs(val - round(val)) < 1e-6 else f"{val:.2g}"
            self.text(x + i * seg_mm, y + bar_h + 2.4, lbl, size=1.7, fill="#334155", anchor="middle")
        tot = steps * step_m
        lbl_end = f"{int(tot)}m" if abs(tot - round(tot)) < 1e-6 else f"{tot:.2g}m"
        self.text(x + steps * seg_mm, y + bar_h + 2.4, lbl_end, size=1.7, weight="bold", fill="#111827", anchor="middle")

    def dim_h(
        self,
        x0: float,
        x1: float,
        y_line: float,
        y_ref0: float,
        y_ref1: float | None = None,
        label: str = "",
        text_dy: float = -1.1,
        color: str = "#334155",
        font_size: float = 2.0,
    ) -> None:
        if y_ref1 is None:
            y_ref1 = y_ref0
        # Extension lines with 1.2 mm gap from object and 1.2 mm overshoot past dim line
        for xp, yr in [(x0, y_ref0), (x1, y_ref1)]:
            sgn = 1.0 if y_line >= yr else -1.0
            if abs(y_line - yr) > 1.8:
                self.line(xp, yr + sgn * 1.2, xp, y_line + sgn * 1.3, stroke=color, sw=0.14)
        self.line(x0 - 1.2, y_line, x1 + 1.2, y_line, stroke=color, sw=0.16)
        # 45-deg architectural slash ticks
        t = 1.15
        for xp in (x0, x1):
            self.line(xp - t, y_line + t, xp + t, y_line - t, stroke=color, sw=0.28)
        if label:
            xm = (x0 + x1) / 2.0
            self.text(xm, y_line + text_dy, label, size=font_size, weight="bold", fill=color, anchor="middle", halo=True)

    def dim_v(
        self,
        y0: float,
        y1: float,
        x_line: float,
        x_ref0: float,
        x_ref1: float | None = None,
        label: str = "",
        text_dx: float = -1.2,
        color: str = "#334155",
        font_size: float = 2.0,
    ) -> None:
        if x_ref1 is None:
            x_ref1 = x_ref0
        for yp, xr in [(y0, x_ref0), (y1, x_ref1)]:
            sgn = 1.0 if x_line >= xr else -1.0
            if abs(x_line - xr) > 1.8:
                self.line(xr + sgn * 1.2, yp, x_line + sgn * 1.3, yp, stroke=color, sw=0.14)
        self.line(x_line, y0 - 1.2, x_line, y1 + 1.2, stroke=color, sw=0.16)
        t = 1.15
        for yp in (y0, y1):
            self.line(x_line - t, yp + t, x_line + t, yp - t, stroke=color, sw=0.28)
        if label:
            ym = (y0 + y1) / 2.0
            self.text(
                x_line + text_dx,
                ym,
                label,
                size=font_size,
                weight="bold",
                fill=color,
                anchor="middle",
                rotate=-90.0,
                halo=True,
            )

    def level_marker(self, x: float, y: float, label: str, side: str = "right", color: str = "#0F172A") -> None:
        sgn = 1.0 if side == "right" else -1.0
        self.line(x, y, x + sgn * 16.0, y, stroke=color, sw=0.18)
        tri = [(x + sgn * 3.0, y), (x + sgn * 1.5, y - 2.0), (x + sgn * 4.5, y - 2.0)]
        self.poly(tri, fill=color, stroke=color, sw=0.15)
        anchor = "start" if side == "right" else "end"
        self.text(x + sgn * 5.2, y - 0.6, label, size=1.85, weight="bold", fill=color, anchor=anchor, halo=True)

    def callout(
        self,
        px: float,
        py: float,
        tx: float,
        ty: float,
        lines: Sequence[str],
        anchor: str = "start",
        color: str = "#1F2937",
        size: float = 1.95,
    ) -> None:
        elbow_x = tx - 2.5 if anchor == "start" else tx + 2.5
        self.poly([(px, py), (elbow_x, ty), (tx, ty)], fill="none", stroke=color, sw=0.18, close=False)
        self.circle(px, py, 0.55, fill=color, stroke=color, sw=0.1)
        x_txt = tx + (1.0 if anchor == "start" else -1.0)
        self.text_lines(x_txt, ty + 0.6, lines, size=size, leading=2.55, fill=color, anchor=anchor, halo=True)

    def note_box(
        self,
        x: float,
        y: float,
        w: float,
        title: str,
        bullets: Sequence[str],
        size: float = 1.9,
        leading: float = 2.65,
        fill: str = "#F8FAFC",
        accent: str = "#1E293B",
    ) -> float:
        h = 6.8 + len(bullets) * leading + 2.0
        self.rect(x, y, w, h, fill=fill, stroke="#CBD5E1", sw=0.25)
        self.rect(x, y, w, 5.2, fill=accent, stroke="none", sw=0)
        self.text(x + 2.2, y + 3.6, title.upper(), size=2.0, weight="bold", fill="#FFFFFF")
        cy = y + 8.0
        for b in bullets:
            self.text(x + 2.2, cy, b, size=size, fill="#1E293B")
            cy += leading
        return h

    def table(
        self,
        x: float,
        y: float,
        col_widths: Sequence[float],
        headers: Sequence[str],
        rows: Sequence[Sequence[str]],
        row_h: float = 5.0,
        header_h: float = 5.6,
        font_size: float = 1.85,
        title: str = "",
        aligns: Sequence[str] | None = None,
    ) -> float:
        tot_w = sum(col_widths)
        cy = y
        if title:
            self.rect(x, cy, tot_w, 5.2, fill="#0F172A", stroke="#0F172A", sw=0.25)
            self.text(x + 2.0, cy + 3.6, title.upper(), size=2.05, weight="bold", fill="#FFFFFF")
            cy += 5.2

        # Header row
        self.rect(x, cy, tot_w, header_h, fill="#E2E8F0", stroke="#334155", sw=0.22)
        cx = x
        for i, (cw, htxt) in enumerate(zip(col_widths, headers)):
            if i > 0:
                self.line(cx, cy, cx, cy + header_h, stroke="#64748B", sw=0.16)
            self.text(cx + 1.5, cy + header_h * 0.68, htxt, size=font_size, weight="bold", fill="#0F172A")
            cx += cw
        cy += header_h

        for r_idx, row in enumerate(rows):
            bg = "#FFFFFF" if r_idx % 2 == 0 else "#F8FAFC"
            self.rect(x, cy, tot_w, row_h, fill=bg, stroke="#CBD5E1", sw=0.16)
            cx = x
            for i, (cw, cell) in enumerate(zip(col_widths, row)):
                if i > 0:
                    self.line(cx, cy, cx, cy + row_h, stroke="#CBD5E1", sw=0.14)
                al = aligns[i] if aligns and i < len(aligns) else "start"
                tx = cx + 1.5 if al == "start" else (cx + cw - 1.5 if al == "end" else cx + cw / 2.0)
                w_txt = "bold" if i == 0 else "normal"
                self.text(tx, cy + row_h * 0.68, str(cell), size=font_size, weight=w_txt, fill="#1E293B", anchor=al)
                cx += cw
            cy += row_h

        # Outer crisp box around table
        self.rect(x, y, tot_w, cy - y, fill="none", stroke="#334155", sw=0.28)
        return cy - y

    def to_svg(self) -> str:
        defs_str = "\n".join(self.defs)
        body_str = "\n".join(self.elements)
        return (
            f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="420mm" height="297mm" viewBox="0 0 420 297">\n'
            f"<defs>{defs_str}</defs>\n"
            f"{body_str}\n"
            f"</svg>\n"
        )

    def save(self, folder: Path, basename: str) -> tuple[Path, Path]:
        folder.mkdir(parents=True, exist_ok=True)
        svg_path = folder / f"{basename}.svg"
        pdf_path = folder / f"{basename}.pdf"
        svg_content = self.to_svg()
        svg_path.write_text(svg_content, encoding="utf-8")
        svg_to_a3_pdf(svg_path, pdf_path)
        return svg_path, pdf_path


def svg_to_a3_pdf(svg_path: Path, pdf_path: Path) -> None:
    """Compile an ISO A3 Landscape SVG into a crisp 100% vector A3 PDF via Headless Chrome."""
    svg_text = svg_path.read_text(encoding="utf-8")
    # Strip xml header if present
    if svg_text.startswith("<?xml"):
        svg_text = svg_text.split("?>", 1)[1].lstrip()

    html_doc = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  @page {{ size: 420mm 297mm; margin: 0; }}
  html, body {{
    margin: 0;
    padding: 0;
    width: 420mm;
    height: 297mm;
    overflow: hidden;
    background: #FFFFFF;
  }}
  svg {{
    display: block;
    width: 420mm;
    height: 297mm;
  }}
</style>
</head>
<body>
{svg_text}
</body>
</html>
"""
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tf:
        tf.write(html_doc)
        tmp_html = Path(tf.name)
    try:
        cmd = [
            CHROME_BIN,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_path}",
            tmp_html.as_uri(),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if res.returncode != 0 or not pdf_path.exists():
            raise RuntimeError(f"Chrome PDF export failed for {svg_path.name}: {res.stderr}")
    finally:
        tmp_html.unlink(missing_ok=True)


def write_csv(path: Path, headers: Sequence[str], rows: Iterable[Sequence[object]]) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(headers)
        for r in rows:
            w.writerow(r)
    return path


# ==============================================================================
# PLAN / ELEVATION COORDINATE HELPERS
# ==============================================================================
class PlanTransform:
    """Maps building (X, Y) mm to A3 paper (px, py) mm with Front (Y=0) at BOTTOM and Rear (Y=4000) at TOP."""

    def __init__(self, ox: float, oy: float, denom: int):
        # (ox, oy) = paper coordinates of building front-left external corner (0, 0)
        self.ox = ox
        self.oy = oy
        self.s = 1.0 / denom

    def x(self, mx: float) -> float:
        return self.ox + mx * self.s

    def y(self, my: float) -> float:
        return self.oy - my * self.s

    def rect_mm(self, x0: float, y0: float, x1: float, y1: float) -> tuple[float, float, float, float]:
        px0, px1 = self.x(x0), self.x(x1)
        py_top, py_bot = self.y(y1), self.y(y0)
        return px0, py_top, px1 - px0, py_bot - py_top


class ElevTransform:
    """Maps building horizontal H mm and vertical Z mm to A3 paper (px, py) mm with Z=0 at baseline oy."""

    def __init__(self, ox: float, oy: float, denom: int, flip_h: bool = False, span_h: float = 8000.0):
        self.ox = ox
        self.oy = oy
        self.s = 1.0 / denom
        self.flip_h = flip_h
        self.span_h = span_h

    def x(self, mh: float) -> float:
        h = (self.span_h - mh) if self.flip_h else mh
        return self.ox + h * self.s

    def y(self, mz: float) -> float:
        return self.oy - mz * self.s

    def rect_mm(self, h0: float, z0: float, h1: float, z1: float) -> tuple[float, float, float, float]:
        xa, xb = self.x(h0), self.x(h1)
        px0, px1 = min(xa, xb), max(xa, xb)
        py_top, py_bot = self.y(z1), self.y(z0)
        return px0, py_top, px1 - px0, py_bot - py_top


def draw_unfurnished_shell_plan(
    sh: A3Sheet,
    tf: PlanTransform,
    show_boundaries: bool = True,
    show_openings: bool = True,
    show_wall_layers: bool = False,
    show_pocket_door: bool = True,
    fill_walls: str = "#CBD5E1",
) -> None:
    """Draws the exact unfurnished shell footprint, external walls, front openings & back-left washroom."""
    # Site boundaries
    if show_boundaries:
        sh.poly(
            [
                (tf.x(BOUND_L), tf.y(0)),
                (tf.x(BOUND_L), tf.y(BOUND_REAR)),
                (tf.x(BOUND_R), tf.y(BOUND_REAR)),
                (tf.x(BOUND_R), tf.y(0)),
            ],
            fill="none",
            stroke="#DC2626",
            sw=0.35,
            dash="4.0,1.6,0.8,1.6",
            close=False,
        )

    # Roof rear overhang & gutter dashed outline
    x0, y0, w, h = tf.rect_mm(0, EXT_D, EXT_W, Y_ROOF_OVERHANG)
    sh.rect(x0, y0, w, h, fill="none", stroke="#475569", sw=0.16, dash="1.5,1.0")
    x0, y0, w, h = tf.rect_mm(0, EXT_D, EXT_W, Y_GUTTER_OUT)
    sh.rect(x0, y0, w, h, fill="#F1F5F9", stroke="#334155", sw=0.22, dash="2.2,1.2", opacity=0.7)

    # Outer building footprint & interior void
    ox, oy, ow, oh = tf.rect_mm(0, 0, EXT_W, EXT_D)
    sh.rect(ox, oy, ow, oh, fill=fill_walls, stroke="#0F172A", sw=0.45)

    if show_wall_layers:
        # Show PIR/cavity line and LGSF stud zone line inside external walls
        px, py, pw, ph = tf.rect_mm(70, 70, EXT_W - 70, EXT_D - 70)
        sh.rect(px, py, pw, ph, fill="none", stroke="#D97706", sw=0.14, dash="1.2,0.8")
        sx, sy, sw_r, sh_r = tf.rect_mm(STR_X0, STR_Y0, STR_X1, STR_Y1)
        sh.rect(sx, sy, sw_r, sh_r, fill="none", stroke="#334155", sw=0.16)

    # Clear internal space (7462 x 3475 mm)
    ix, iy, iw, ih = tf.rect_mm(INT_X0, INT_Y0, INT_X1, INT_Y1)
    sh.rect(ix, iy, iw, ih, fill="#FFFFFF", stroke="#0F172A", sw=0.35)

    # Back-left Washroom/WC partitions (142 mm overall, 2100 x 1200 mm clear)
    # Right return partition (X=2369..2511, Y=2389..3731)
    rx, ry, rw, rh = tf.rect_mm(BATH_PART_RIGHT_X0, BATH_PART_FRONT_Y0, BATH_PART_RIGHT_X1, BATH_Y1)
    sh.rect(rx, ry, rw, rh, fill="#CBD5E1", stroke="#0F172A", sw=0.32)

    # Front partition left solid + cassette zone (X=269..1531, Y=2389..2531)
    fx, fy, fw, fh = tf.rect_mm(BATH_X0, BATH_PART_FRONT_Y0, POCKET_DOOR_X0, BATH_PART_FRONT_Y1)
    sh.rect(fx, fy, fw, fh, fill="#CBD5E1", stroke="#0F172A", sw=0.32)

    if show_pocket_door:
        # Pocket cassette cavity (X=642..1531)
        cx, cy, cw, ch = tf.rect_mm(POCKET_SVC_X1, BATH_PART_FRONT_Y0 + 35, POCKET_CAS_X1, BATH_PART_FRONT_Y1 - 35)
        sh.rect(cx, cy, cw, ch, fill="#FFFFFF", stroke="#475569", sw=0.18, dash="1.2,0.8")
        # 838 mm clear doorway (X=1531..2369)
        dx, dy, dw, dh = tf.rect_mm(POCKET_DOOR_X0, BATH_PART_FRONT_Y0, POCKET_DOOR_X1, BATH_PART_FRONT_Y1)
        sh.rect(dx, dy, dw, dh, fill="#FFFFFF", stroke="none", sw=0)
        # Jamb ticks
        sh.line(tf.x(POCKET_DOOR_X0), tf.y(BATH_PART_FRONT_Y0), tf.x(POCKET_DOOR_X0), tf.y(BATH_PART_FRONT_Y1), stroke="#0F172A", sw=0.32)
        sh.line(tf.x(POCKET_DOOR_X1), tf.y(BATH_PART_FRONT_Y0), tf.x(POCKET_DOOR_X1), tf.y(BATH_PART_FRONT_Y1), stroke="#0F172A", sw=0.32)
        # Sliding door leaf half-drawn into pocket with arrow
        lx, ly, lw, lh = tf.rect_mm(POCKET_DOOR_X0 - 150, (BATH_PART_FRONT_Y0 + BATH_PART_FRONT_Y1) / 2 - 20, POCKET_DOOR_X1 - 150, (BATH_PART_FRONT_Y0 + BATH_PART_FRONT_Y1) / 2 + 20)
        sh.rect(lx, ly, lw, lh, fill="#94A3B8", stroke="#0F172A", sw=0.22)
        sh.line(
            tf.x(POCKET_DOOR_X1 - 80),
            tf.y(BATH_PART_FRONT_Y0 - 110),
            tf.x(POCKET_DOOR_X0 + 120),
            tf.y(BATH_PART_FRONT_Y0 - 110),
            stroke="#334155",
            sw=0.22,
            marker_end="arrow-end",
        )

    # Front elevation door & windows in plan
    if show_openings:
        # Left & Right main windows (1000 mm wide)
        for wx0, wx1 in [(1000.0, 2000.0), (6000.0, 7000.0)]:
            x0, y0, w, h = tf.rect_mm(wx0, 0, wx1, INT_Y0)
            sh.rect(x0, y0, w, h, fill="#FFFFFF", stroke="#0F172A", sw=0.25)
            # Frame & double glazing lines
            gx0, gy0, gw, gh = tf.rect_mm(wx0, 70, wx1, 140)
            sh.rect(gx0, gy0, gw, gh, fill="#DBEAFE", stroke="#1E40AF", sw=0.22)
            sh.line(tf.x(wx0), tf.y(105), tf.x(wx1), tf.y(105), stroke="#1E40AF", sw=0.16)

        # Central French Door (2000 mm wide, outward-opening twin leaves)
        dx0, dy0, dw, dh = tf.rect_mm(3000.0, 0, 5000.0, INT_Y0)
        sh.rect(dx0, dy0, dw, dh, fill="#FFFFFF", stroke="#0F172A", sw=0.25)
        gx0, gy0, gw, gh = tf.rect_mm(3000.0, 70, 5000.0, 140)
        sh.rect(gx0, gy0, gw, gh, fill="#DBEAFE", stroke="#1E40AF", sw=0.22)
        # Outward swing arcs (2 x 940 mm leaves)
        r_leaf = 940.0 * tf.s
        # Left leaf hinged at X=3055, Y=70 swinging outward (-Y -> +paper Y)
        lx_h, ly_h = tf.x(3055.0), tf.y(70.0)
        sh.line(lx_h, ly_h, lx_h, ly_h + r_leaf, stroke="#0F172A", sw=0.24)
        sh.add(
            f'<path d="M {lx_h:.3f},{ly_h + r_leaf:.3f} A {r_leaf:.3f},{r_leaf:.3f} 0 0 0 {lx_h + r_leaf:.3f},{ly_h:.3f}" '
            f'fill="none" stroke="#475569" stroke-width="0.16" stroke-dasharray="1.4,1.0"/>'
        )
        # Right leaf hinged at X=4945, Y=70 swinging outward
        rx_h, ry_h = tf.x(4945.0), tf.y(70.0)
        sh.line(rx_h, ry_h, rx_h, ry_h + r_leaf, stroke="#0F172A", sw=0.24)
        sh.add(
            f'<path d="M {rx_h:.3f},{ry_h + r_leaf:.3f} A {r_leaf:.3f},{r_leaf:.3f} 0 0 1 {rx_h - r_leaf:.3f},{ry_h:.3f}" '
            f'fill="none" stroke="#475569" stroke-width="0.16" stroke-dasharray="1.4,1.0"/>'
        )

        # Clerestory overhead dashed indicators on front wall
        for cx0, cx1 in [(650.0, 2650.0), (3000.0, 5000.0), (5350.0, 7350.0)]:
            sh.line(tf.x(cx0), tf.y(20), tf.x(cx1), tf.y(20), stroke="#64748B", sw=0.18, dash="1.0,0.8")
