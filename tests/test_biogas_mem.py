import pytest

from biogas_mem.membrane import solve_well_mixed_stage


def test_mass_balance_and_enrichment():
    r = solve_well_mixed_stage(0.40, 0.40, 0.08, 35.0)
    lhs = r["theta"] * r["y_perm_CO2"] + (1.0 - r["theta"]) * r["x_ret_CO2"]
    assert lhs == pytest.approx(0.40, abs=1e-6)
    assert r["biomethane_CH4_pct"] > 80.0
    assert 0.8 < r["CH4_recovery"] < 1.0
