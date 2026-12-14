"""Single source of truth for UK Parcel 36461505 (Southend-on-Sea) & 4 Workshop Placement Options."""

from __future__ import annotations

import math
from dataclasses import dataclass

# Raw DXF coordinates in millimetres (True North = +Y, East = +X)
PARCEL_MM: list[tuple[float, float]] = [
    (0.0, 0.0),          # V1
    (7800.0, -2430.0),   # V2
    (7822.0, -2260.0),   # V3
    (7887.0, -1765.0),   # V4
    (9799.0, 12344.0),   # V5
    (7120.0, 12690.0),   # V6
    (-1830.0, 13840.0),  # V7
    (-8460.0, 14700.0),  # V8
    (-37850.0, 21800.0), # V9 (NW corner)
    (-38970.0, 12240.0), # V10 (SW corner)
    (-5290.0, 1660.0),   # V11
]

HOUSE_B1_MM: list[tuple[float, float]] = [
    (1997.0, 2464.0),
    (4847.0, 22388.0),
    (-7113.0, 24105.0),
    (-9957.0, 4170.0),
]

# Shift origin to V10 (SW corner) in metres for crisp 3D & 2D plotting (True North remains +Y!)
OX_MM, OY_MM = PARCEL_MM[9]  # (-38970.0, 12240.0)


def to_plot_m(p_mm: tuple[float, float]) -> tuple[float, float]:
    return ((p_mm[0] - OX_MM) / 1000.0, (p_mm[1] - OY_MM) / 1000.0)


PARCEL_M = [to_plot_m(p) for p in PARCEL_MM]
HOUSE_B1_M = [to_plot_m(p) for p in HOUSE_B1_MM]

V8_M = PARCEL_M[7]
V9_M = PARCEL_M[8]
V10_M = PARCEL_M[9]   # (0.0, 0.0)
V11_M = PARCEL_M[10]

# Unit vectors
# West fence V10 -> V9 (nearly North, bearing 6.68°)
_wx, _wy = V9_M[0] - V10_M[0], V9_M[1] - V10_M[1]
_wl = math.hypot(_wx, _wy)
WEST_T = (_wx / _wl, _wy / _wl)        # along West fence (South -> North)
WEST_N = (_wy / _wl, -_wx / _wl)       # inward East normal (bearing 96.68°)

# Garden axis bisector (halfway between North fence V9->V8 and South fence V10->V11)
_ang_n = math.atan2(V8_M[1] - V9_M[1], V8_M[0] - V9_M[0])
_ang_s = math.atan2(V11_M[1] - V10_M[1], V11_M[0] - V10_M[0])
_ang_bis = 0.5 * (_ang_n + _ang_s)
GARDEN_FWD = (math.cos(_ang_bis), math.sin(_ang_bis))   # ESE down garden toward house (bearing 105.5°)
GARDEN_LEFT = (-math.sin(_ang_bis), math.cos(_ang_bis)) # NNE across garden (South -> North)

CENTROID_M = (sum(x for x, _ in PARCEL_M) / len(PARCEL_M), sum(y for _, y in PARCEL_M) / len(PARCEL_M))


def signed_inward_dist(p: tuple[float, float], a: tuple[float, float], b: tuple[float, float]) -> float:
    abx, aby = b[0] - a[0], b[1] - a[1]
    l = math.hypot(abx, aby)
    val = ((p[0] - a[0]) * (-aby) + (p[1] - a[1]) * abx) / l
    c_val = ((CENTROID_M[0] - a[0]) * (-aby) + (CENTROID_M[1] - a[1]) * abx) / l
    return val if c_val >= 0 else -val


@dataclass(frozen=True)
class PlacementOption:
    key: str
    code: str
    title: str
    subtitle: str
    badge: str
    badge_cls: str
    width_m: float          # along facade (local X)
    depth_m: float          # front-to-rear (local Y)
    height_m: float         # front ridge (3.5 m)
    gia_m2: float
    # Building local frame in plot metres:
    # origin_m = Rear-Left (NW) or Front-Right? Let's standardize clearly:
    # Let origin_m = Rear-South corner (so local +U goes South->North along building length 0..width_m,
    # and local +V goes Rear->Front 0..depth_m toward the house! That way Front Cedar facade is at v = depth_m,
    # facing +V (ESE toward the house), and Rear Steel + Gutter is at v = 0 facing West boundary!)
    origin_m: tuple[float, float]
    u_vec: tuple[float, float]   # along building width (South -> North, length = width_m)
    v_vec: tuple[float, float]   # from Rear wall to Front Cedar wall (West -> East, length = depth_m)
    notes: str

    def corners_m(self) -> list[tuple[float, float]]:
        """Return [Rear-South, Front-South, Front-North, Rear-North] in plot metres."""
        ox, oy = self.origin_m
        ux, uy = self.u_vec
        vx, vy = self.v_vec
        W, D = self.width_m, self.depth_m
        return [
            (ox, oy),
            (ox + D * vx, oy + D * vy),
            (ox + D * vx + W * ux, oy + D * vy + W * uy),
            (ox + W * ux, oy + W * uy),
        ]

    def gutter_corners_m(self) -> list[tuple[float, float]]:
        """Rear 110 mm box gutter rectangle behind v = 0 (v in [-0.11, 0])."""
        ox, oy = self.origin_m
        ux, uy = self.u_vec
        vx, vy = self.v_vec
        W = self.width_m
        return [
            (ox - 0.11 * vx, oy - 0.11 * vy),
            (ox, oy),
            (ox + W * ux, oy + W * uy),
            (ox - 0.11 * vx + W * ux, oy - 0.11 * vy + W * uy),
        ]

    def clearances_mm(self) -> dict[str, int]:
        cs = self.corners_m()
        gc = self.gutter_corners_m()
        dw_min = min(signed_inward_dist(p, V10_M, V9_M) for p in cs)
        dw_max = max(signed_inward_dist(p, V10_M, V9_M) for p in (cs[0], cs[3]))
        dg_min = min(signed_inward_dist(p, V10_M, V9_M) for p in gc)
        dn_min = min(signed_inward_dist(p, V9_M, V8_M) for p in cs)
        ds_min = min(signed_inward_dist(p, V10_M, V11_M) for p in cs)
        # Front facade midpoint to house rear face (B1[2]..B1[3])
        f_mid = (0.5 * (cs[1][0] + cs[2][0]), 0.5 * (cs[1][1] + cs[2][1]))
        b_wx, b_wy = HOUSE_B1_M[2][0] - HOUSE_B1_M[3][0], HOUSE_B1_M[2][1] - HOUSE_B1_M[3][1]
        house_dist = abs((f_mid[0] - HOUSE_B1_M[3][0]) * (-b_wy) + (f_mid[1] - HOUSE_B1_M[3][1]) * b_wx) / math.hypot(b_wx, b_wy)
        return {
            "west_min": int(round(dw_min * 1000)),
            "west_max": int(round(dw_max * 1000)),
            "gutter_min": int(round(dg_min * 1000)),
            "north_min": int(round(dn_min * 1000)),
            "south_min": int(round(ds_min * 1000)),
            "house_dist": int(round(house_dist * 1000)),
        }

    def front_bearing_deg(self) -> float:
        vx, vy = self.v_vec
        return round((math.degrees(math.atan2(vx, vy)) + 360.0) % 360.0, 1)

    def hand_setting_out(self) -> dict[str, dict[str, float]]:
        """
        Easy tape-measure setting-out coordinates from the two back fence corner posts:
          - V9  (NW back-left corner post, looking from garden toward West fence = back-right post!)
          - V10 (SW back-left corner post, looking from house down the garden = back-left post!)
        Returns distances in METRES (rounded to 0.01 m / 10 mm) AND exact mm for each workshop corner:
          RS (Rear-South), FS (Front-South), FN (Front-North), RN (Rear-North).
        """
        rs, fs, fn, rn = self.corners_m()

        def dist(a, b):
            return math.hypot(a[0] - b[0], a[1] - b[1])

        def along_and_perp(corner, fence_start, fence_end):
            fx, fy = fence_end[0] - fence_start[0], fence_end[1] - fence_start[1]
            fl = math.hypot(fx, fy)
            along = ((corner[0] - fence_start[0]) * fx + (corner[1] - fence_start[1]) * fy) / fl
            perp = signed_inward_dist(corner, fence_start, fence_end)
            proj = (fence_start[0] + (along / fl) * fx, fence_start[1] + (along / fl) * fy)
            return {"along_m": along, "perp_m": perp, "direct_m": dist(fence_start, corner), "proj": proj}

        return {
            # North fence: walk East from V9 (NW corner post) toward house (V8)
            "RN_from_V9": along_and_perp(rn, V9_M, V8_M),
            "FN_from_V9": along_and_perp(fn, V9_M, V8_M),
            # South fence: walk East from V10 (SW corner post) toward house (V11)
            "RS_from_V10": along_and_perp(rs, V10_M, V11_M),
            "FS_from_V10": along_and_perp(fs, V10_M, V11_M),
            # West fence: walk along V10 -> V9
            "RS_from_West": along_and_perp(rs, V10_M, V9_M),
            "RN_from_West": along_and_perp(rn, V9_M, V10_M),
            # Diagonal squaring check of workshop footprint
            "diag_m": math.hypot(self.width_m, self.depth_m),
        }


def _solve_centered_bisector(width_m: float, depth_m: float, min_west_m: float = 1.0, min_side_m: float = 0.0) -> tuple[float, float]:
    """Find smallest forward s along GARDEN_FWD where west >= min_west_m and N/S >= min_side_m, centered N/S."""
    bx, by = GARDEN_FWD
    px, py = GARDEN_LEFT
    for si in range(0, 1000):
        s = si * 0.02
        best_w = None
        best_min_ns = -1.0
        for wi in range(0, 350):
            w0 = wi * 0.01
            ox, oy = s * bx + w0 * px, s * by + w0 * py
            cs = [
                (ox, oy),
                (ox + depth_m * bx, oy + depth_m * by),
                (ox + depth_m * bx + width_m * px, oy + depth_m * by + width_m * py),
                (ox + width_m * px, oy + width_m * py),
            ]
            dw = min(signed_inward_dist(p, V10_M, V9_M) for p in cs)
            dn = min(signed_inward_dist(p, V9_M, V8_M) for p in cs)
            ds = min(signed_inward_dist(p, V10_M, V11_M) for p in cs)
            if dw >= min_west_m and min(dn, ds) >= min_side_m:
                if min(dn, ds) > best_min_ns:
                    best_min_ns = min(dn, ds)
                    best_w = (ox, oy)
        if best_w is not None:
            return best_w
    raise RuntimeError("No placement found")


def _solve_parallel_west(width_m: float, depth_m: float, rear_gap_m: float = 1.0) -> tuple[float, float]:
    ux, uy = WEST_T
    vx, vy = WEST_N
    best_pt = None
    best_min_ns = -1.0
    for wi in range(0, 350):
        w0 = wi * 0.01
        ox, oy = rear_gap_m * vx + w0 * ux, rear_gap_m * vy + w0 * uy
        cs = [
            (ox, oy),
            (ox + depth_m * vx, oy + depth_m * vy),
            (ox + depth_m * vx + width_m * ux, oy + depth_m * vy + width_m * uy),
            (ox + width_m * ux, oy + width_m * uy),
        ]
        dn = min(signed_inward_dist(p, V9_M, V8_M) for p in cs)
        ds = min(signed_inward_dist(p, V10_M, V11_M) for p in cs)
        if min(dn, ds) > best_min_ns:
            best_min_ns = min(dn, ds)
            best_pt = (ox, oy)
    assert best_pt is not None
    return best_pt


def get_options() -> list[PlacementOption]:
    # Reference depth = 4.5 m (29.66 m² GIA max <30 m² sweet spot) at 3.5 m height
    opt_a_orig = _solve_centered_bisector(8.0, 4.5, min_west_m=1.00, min_side_m=0.80)
    opt_b_orig = _solve_parallel_west(8.0, 4.5, rear_gap_m=1.00)
    opt_c1_orig = _solve_centered_bisector(7.5, 4.5, min_west_m=1.00, min_side_m=1.00)
    opt_c2_orig = _solve_centered_bisector(8.0, 4.5, min_west_m=1.00, min_side_m=1.00)

    return [
        PlacementOption(
            key="option_a",
            code="Option A",
            title="8.0 × 4.5 m · Aligned with Garden Fences",
            subtitle="Recommended 8.0 m Fit — Square to Lawn & House",
            badge="Recommended 8 m Fit",
            badge_cls="is-sweet",
            width_m=8.0,
            depth_m=4.5,
            height_m=3.5,
            gia_m2=29.66,
            origin_m=opt_a_orig,
            u_vec=GARDEN_LEFT,
            v_vec=GARDEN_FWD,
            notes="Sits square to the North & South garden lines facing 105.5° ESE. Side alleys are ~830 mm (comfortable walk/maintenance width; Euroclass A1 steel satisfies Part B <1.0 m rule), with a tapered ≥1.0 m–2.2 m hidden maintenance/storage wedge behind the rear wall.",
        ),
        PlacementOption(
            key="option_b",
            code="Option B",
            title="8.0 × 4.5 m · Parallel to Leftmost Fence",
            subtitle="Even 1.00 m Rear Gap — Tighter 568 mm Side Pinch",
            badge="Tighter Side Pinch",
            badge_cls="is-bc-warn",
            width_m=8.0,
            depth_m=4.5,
            height_m=3.5,
            gia_m2=29.66,
            origin_m=opt_b_orig,
            u_vec=WEST_T,
            v_vec=WEST_N,
            notes="Hugs the leftmost (West) fence evenly at 1.00 m (890 mm from gutter), but because V9–V10 is skewed 8.8° to the garden fences, the North-Front and South-Rear corners pinch down to ~568 mm (tight for erecting scaffolding/cladding) and the facade looks slightly angled across the lawn.",
        ),
        PlacementOption(
            key="option_c1",
            code="Option C1",
            title="7.5 × 4.5 m · Slightly Narrower (≥1.0 m All Sides)",
            subtitle="Trimmed 500 mm Width — Full ≥1.0 m Clearance Everywhere",
            badge="≥1.0 m All 3 Sides",
            badge_cls="is-sweet",
            width_m=7.5,
            depth_m=4.5,
            height_m=3.5,
            gia_m2=27.70,
            origin_m=opt_c1_orig,
            u_vec=GARDEN_LEFT,
            v_vec=GARDEN_FWD,
            notes="Trimming width by 500 mm (from 8.0 m to 7.5 m) lets the workshop sit right at the bottom of the garden, completely square to the fences, with >1.05 m generous clearance on North, South, AND West boundaries (27.70 m² GIA at 4.5 m depth, or 31.19 m² at 5.0 m depth).",
        ),
        PlacementOption(
            key="option_c2",
            code="Option C2",
            title="8.0 × 4.5 m · Shifted 6.7 m Forward (≥1.0 m All Sides)",
            subtitle="Full 8.0 m Width + Hidden Rear Utility Yard",
            badge="Full 8 m + ≥1.0 m",
            badge_cls="",
            width_m=8.0,
            depth_m=4.5,
            height_m=3.5,
            gia_m2=29.66,
            origin_m=opt_c2_orig,
            u_vec=GARDEN_LEFT,
            v_vec=GARDEN_FWD,
            notes="Pulling the full 8.0 × 4.5 m building ~6.7 m East into the slightly wider part of the garden achieves ≥1.00 m clearance on both North & South fences while creating a ~64 m² screened rear utility/compost/shed yard behind the workshop and retaining ~18 m of open lawn in front.",
        ),
    ]


if __name__ == "__main__":
    for opt in get_options():
        cl = opt.clearances_mm()
        print(
            f"{opt.code:9s} | {opt.width_m:.1f}x{opt.depth_m:.1f}m | front={opt.front_bearing_deg()}° | "
            f"W={cl['west_min']}..{cl['west_max']}mm (gutter {cl['gutter_min']}mm) | "
            f"N={cl['north_min']}mm | S={cl['south_min']}mm | House={cl['house_dist']/1000:.2f}m"
        )
