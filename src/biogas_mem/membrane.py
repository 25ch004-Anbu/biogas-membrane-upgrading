"""Single-stage and two-stage cross-flow binary gas membrane stage solver."""
from __future__ import annotations

import numpy as np
from scipy.optimize import brentq


def solve_well_mixed_stage(
    xf_co2: float, theta: float, pr_ratio: float, alpha_co2_ch4: float = 35.0
) -> dict[str, float]:
    """Solve Weller-Steiner complete-mixing binary gas membrane stage for permeate y_CO2."""
    # pr_ratio = p_perm / p_feed < 1
    if theta <= 1e-6:
        y_co2 = alpha_co2_ch4 * xf_co2 / (1.0 + (alpha_co2_ch4 - 1.0) * xf_co2)
        return {"theta": 0.0, "y_perm_CO2": float(y_co2), "x_ret_CO2": xf_co2, "CH4_recovery": 1.0, "biomethane_CH4_pct": float(100.0 * (1.0 - xf_co2))}

    def resid(y: float) -> float:
        x_r = (xf_co2 - theta * y) / max(1.0 - theta, 1e-9)
        if x_r <= 0.0 or x_r >= 1.0:
            return 1.0 if x_r < 0 else -1.0
        flux_co2 = alpha_co2_ch4 * (x_r - pr_ratio * y)
        flux_ch4 = (1.0 - x_r) - pr_ratio * (1.0 - y)
        if flux_ch4 <= 1e-12:
            return -1.0
        return y / max(1.0 - y, 1e-12) - flux_co2 / flux_ch4

    lo = 1e-6
    hi = min(1.0 - 1e-6, xf_co2 / max(theta, 1e-6) - 1e-6)
    y_sol = float(brentq(resid, lo, hi))
    x_r = (xf_co2 - theta * y_sol) / max(1.0 - theta, 1e-9)
    ch4_rec = (1.0 - theta) * (1.0 - x_r) / max(1.0 - xf_co2, 1e-9)
    return {
        "theta": float(theta),
        "y_perm_CO2": y_sol,
        "x_ret_CO2": float(x_r),
        "CH4_recovery": float(ch4_rec),
        "biomethane_CH4_pct": float(100.0 * (1.0 - x_r)),
    }


def stage_cut_sweep(xf_co2: float = 0.40, pr_ratio: float = 0.08, alpha: float = 35.0) -> list[dict[str, float]]:
    return [solve_well_mixed_stage(xf_co2, float(th), pr_ratio, alpha) for th in np.linspace(0.05, 0.58, 30)]
