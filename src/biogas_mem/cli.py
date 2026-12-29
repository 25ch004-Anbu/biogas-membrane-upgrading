from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from biogas_mem.membrane import solve_well_mixed_stage, stage_cut_sweep


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", default="results")
    out_dir = Path(p.parse_args().out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    sweep = stage_cut_sweep(0.40, 0.08, 35.0)
    design = solve_well_mixed_stage(0.40, 0.42, 0.08, 35.0)
    plt.figure(figsize=(8.6, 4.4), dpi=180)
    plt.plot([r["theta"] for r in sweep], [r["biomethane_CH4_pct"] for r in sweep], "o-", ms=3.5, label="Biomethane CH₄ Purity (%)")
    plt.plot([r["theta"] for r in sweep], [100 * r["CH4_recovery"] for r in sweep], "s-", ms=3.5, label="CH₄ Recovery (%)")
    plt.axhline(96.0, color="#dc2626", ls="--", label="IS 16087 Grid Spec (~96% CH₄)")
    plt.xlabel("Stage Cut θ = Q_perm / Q_feed")
    plt.ylabel("Percent (%)")
    plt.title("Single-Stage CO₂/CH₄ Membrane Trade-Off (α=35, P_p/P_f=0.08)")
    plt.legend(fontsize=8)
    plt.grid(alpha=0.25)
    plt.tight_layout()
    plt.savefig(out_dir / "overview.png", dpi=180, bbox_inches="tight")
    plt.close()
    (out_dir / "summary.json").write_text(json.dumps({"project_id": "G-04", "data_origin": "deterministic_simulation", "design_point": design, "sweep": sweep[:6]}, indent=2), encoding="utf-8")
    (out_dir / "VERIFICATION_REPORT.md").write_text(f"# G-04 Verification Report\n\n- **At θ=0.42:** Biomethane CH₄ = {design['biomethane_CH4_pct']:.2f}%, CH₄ recovery = {100*design['CH4_recovery']:.2f}%\n", encoding="utf-8")


if __name__ == "__main__":
    main()
