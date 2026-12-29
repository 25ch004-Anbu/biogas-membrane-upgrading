# `G-04` — Hollow-Fiber Gas Separation Membrane Network Simulator (CO₂/CH₄ Biogas Upgrading)

![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-1.0.0-teal.svg)
![Cost](https://img.shields.io/badge/execution-₹0_open_source-brightgreen.svg)

> **Domain:** Separations & Membranes | **Tier:** Intermediate | **Priority Score:** 8.12/10 (Rank #34)  
> **Contribution Class:** `Integration + Cascade Trade-Off` | **Data Provenance:** `deterministic_simulation`

## Engineering Problem
Single-stage polymeric membranes (polyimide/polysulfone) upgrading raw biogas cannot achieve both >97% CH₄ purity AND <1% methane slip simultaneously (permeability–selectivity Robeson upper bound).

## Scope & Implementation Summary
Hollow-fiber CO2/CH4 biogas upgrading membrane simulator solving cross-flow stage-cut mass balances, permeate purity, methane recovery, and 1-stage vs 2-stage cascade comparison.

## Mathematical Model & Governing Equations
- Solution-diffusion flux: $J_i = P_i (p_f x_i - p_p y_i)$
- Selectivity: $\alpha = P_{CO_2} / P_{CH_4}$, Stage cut: $\theta = Q_p / Q_f$
- Methane recovery: $R_{CH_4} = \frac{Q_r (1 - x_r)}{Q_f (1 - x_f)}$

## Verification Plot
![Verification Plot](results/overview.png)



## Quickstart (₹0 Local Reproduction)
```bash
git clone https://github.com/25ch004-Anbu/biogas-membrane-upgrading.git
cd biogas-membrane-upgrading
python -m pip install -e ".[dev]"
ruff check src tests
pytest -v
python -m biogas_mem.cli --out-dir results
```

## Repository Layout
```text
biogas-membrane-upgrading/
├── src/biogas_mem/          # Pure typed engineering model & CLI
├── tests/                   # Unit tests, conservation & benchmark checks
├── docs/LIMITATIONS.md      # Honest scope, bounds & upgrade path
├── results/                 # Reproducible summary JSON, report & PNG figure
├── .github/workflows/ci.yml # Automated ruff + pytest CI
├── CITATION.cff
├── LICENSE
└── pyproject.toml
```

## Known Limitations & Honest Scope
See [docs/LIMITATIONS.md](docs/LIMITATIONS.md). All computational results are strictly separated from unperformed physical lab measurements; zero experimental/CFD/GPU data is fabricated.

## References
- Baker, R. W. (2012). *Membrane Technology and Applications* (3rd ed.). Wiley.

## Citation
Cite using [`CITATION.cff`](CITATION.cff) — `https://github.com/25ch004-Anbu/biogas-membrane-upgrading`.
