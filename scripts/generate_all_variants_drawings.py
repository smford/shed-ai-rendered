"""
Master runner generating ALL 10 stakeholder packs (20 ISO A3 PDFs, 20 SVGs, 5 CSVs,
and DRAWING_REGISTER.md) for all five dimensional variants:
  - variants/3.0m/drawings/         (8×4×3.0 m)
  - variants/3.5m/drawings/         (8×4×3.5 m)
  - variants/4.0m/drawings/         (8×4×4.0 m)
  - variants/8x4.5x3.5m/drawings/   (8×4.5×3.5 m)
  - variants/8x5x3.5m/drawings/     (8×5×3.5 m)
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from drawings_lib import HEIGHT_VARIANTS, VARIANTS_ROOT, set_active_variant
from generate_packs_1_to_3 import build_packs_1_to_3
from generate_packs_4_to_10 import build_packs_4_to_10


def write_register(tag: str, base_dir: Path) -> None:
    v = HEIGHT_VARIANTS[tag]
    md = f"""# Architectural & Technical Drawing Register — {v.label} (`{v.tag}`)

**Project:** Proposed Detached Hobby Workshop & Home Gym (Incidental Outbuilding — Future-Proofed to Habitable Fabric Standard)  
**Dimensions Variant:** `{v.label}` (`8000 × {int(v.ext_d)} × {int(v.max_h)} mm`) — Net GIA **`{v.gia_m2:.2f} m²`** ({'< 30 m² Class 6 BC Exempt Threshold' if v.gia_m2 < 30.0 else '> 30 m² Mandatory Full Building Control'})  
**Roofline:** Front Ridge **`{int(v.max_h)} mm`** (`+{v.max_h/1000:.3f} m`) → Rear Eaves **`{int(v.rear_eaves)} mm`** (`+{v.rear_eaves/1000:.3f} m`, `4.0°` pitch, `{int(v.roof_joist_d)} mm` roof joists @ `{int(v.roof_joist_cc)} c/c`, `{v.screw_count}` ground screws)  
**Clear Internal Headroom:** **`{int(v.clear_front)} mm`** (front) → **`{int(v.clear_rear)} mm`** (rear) above FFL (`+231 mm`)  
**Front Clerestories (`3×`):** `2000 × {int(v.cler_h)} mm` (`Z = {int(v.cler_b)}..{int(v.cler_t)} mm`, `{int(v.transom_h)} mm` cedar transom, `{int(v.upper_cedar_frieze)} mm` upper cedar frieze)  
**Washroom Door:** **`838 × 1981 mm`** (`2'9"`) Part M4(1) pocket door with `10 mm` Part F undercut (full-height partitions to sloped roof joists)  
**Format:** ISO A3 Landscape (`420 × 297 mm`), Vector PDF + SVG + CSV Schedules · Revision `P02` · Site Metadata: `TBC`

---

## Complete Pack Register (20 ISO A3 Sheets + 5 CSV Schedules)

| Pack | Stakeholder Audience | Sheets / CSV |
| :---: | :--- | :--- |
| **01** | Local Council — Planning Permission | `PL-01`, `PL-02`, `PL-03`, `PL-04` |
| **02** | Local Council — Building Control | `BC-01`, `BC-02`, `BC-03`, `BC-04` |
| **03** | LGSF Manufacturer & Structural Engineer | `ST-01`, `ST-02`, `ST-03`, `ST-04` + `LGSF_OPENINGS_AND_MEMBERS.csv` |
| **04** | Ground Screw & Foundation Installer | `FD-01` |
| **05** | Window & Door Fabricator | `GL-01` + `GLAZING_SCHEDULE.csv` |
| **06** | Roofing & Cladding Suppliers | `RC-01` + `CLADDING_SCHEDULE.csv` |
| **07** | M&E Contractors (Part P, G3 & Drainage) | `ME-01`, `ME-02` |
| **08** | SAP / Energy Assessor | `EN-01` + `THERMAL_ELEMENTS_SAP.csv` |
| **09** | Quantity Surveyor / Builders' Merchant | `QS-01` + `BILL_OF_QUANTITIES.csv` |
| **10** | Neighbours, Conveyancer, Lender & Insurer | `NC-01` |
"""
    (base_dir / "DRAWING_REGISTER.md").write_text(md, encoding="utf-8")


def main() -> None:
    tags = sys.argv[1:] if len(sys.argv) > 1 else ["3.0m", "3.5m", "4.0m", "8x4.5x3.5m", "8x5x3.5m"]
    for tag in tags:
        v = set_active_variant(tag)
        base_dir = VARIANTS_ROOT / v.tag / "drawings"
        base_dir.mkdir(parents=True, exist_ok=True)
        print(f"=== Building 10 packs for {v.label} ({v.tag}) -> {base_dir} ===")
        build_packs_1_to_3(base_dir)
        build_packs_4_to_10(base_dir)
        write_register(v.tag, base_dir)
        print(f"Done {v.tag}: 20 A3 PDFs + 20 SVGs + 5 CSVs + Register.")


if __name__ == "__main__":
    main()
