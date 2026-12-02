
# Mitigated Gate-Based QAOA vs. Quantum Annealing for Microgrid Economic Dispatch

Reproducible repository accompanying the manuscript:
**"Mitigated gate-based QAOA versus quantum annealing for microgrid economic dispatch: A multi-week hardware benchmark"**

- **Author:** Alfonso Durán Caicedo (`alfonso.duran@libertadores.edu.co`)
- **Affiliation:** Faculty of Engineering and Basic Sciences, Fundación Universitaria Los Libertadores, Bogotá, Colombia
- **ORCID:** `https://orcid.org/0009-0003-2223-4473`

---

## Overview

This repository provides the 14-day (336-hour) 8-bus microgrid economic dispatch benchmark dataset, QUBO/MILP testbed parameters, benchmark evaluation scripts, and figure generation pipelines comparing:
1. **Exact continuous MILP reference** (daily mean cost: `$10,001.47/day`).
2. **Exact discretized QUBO via Google OR-Tools CP-SAT** (`12` qubits/hour, `288` coupled qubits/24h; daily mean cost: `$11,266.30/day`, isolating the `12.65%` binary discretization gap).
3. **Gate-based QAOA (`p = 3`, `198` native `CZ` gates on heavy-hex chains)** on IBM Heron processors (`ibm_fez` and `ibm_torino`), evaluating raw execution against **XY4 dynamical decoupling + Zero-Noise Extrapolation (ZNE)**.
4. **Pure quantum annealing (`D-Wave Advantage2`, Zephyr topology)** and **hybrid quantum-classical optimization (`D-Wave Stride`)**.

---

## Repository Structure

```text
qaoa-microgrid-economic-dispatch/
├── README.md
├── CITATION.cff
├── LICENSE
├── requirements.txt
├── .gitignore
├── data/
│   ├── biweekly_8bus_dispatch_14d.csv      # 14-day daily dispatch costs & hardware job IDs
│   ├── microgrid_8bus_testbed.json         # 8-bus microgrid asset parameters & QUBO settings
│   ├── benchmark_results_2026.json         # ibm_fez calibration & daily benchmark records
│   ├── qubo_hourly_12q_example.json        # 12x12 hourly upper-triangular QUBO matrix example
│   └── DATASET_CARD.md                     # Dataset summary and key benchmark metrics
├── src/
│   ├── microgrid_qubo_qaoa_benchmark.py    # Penalty bound (Proposition 1), ZNE & gap summary
│   ├── validate_dataset.py                 # Integrity checks for CSV, JSON, and QUBO shapes
│   ├── generate_all_figures.py             # Unified script generating Figures 1–4 (TIFF + PDF)
│   ├── generate_figure_1.py                # Standalone script for Figure 1
│   ├── generate_figure_2.py                # Standalone script for Figure 2
│   ├── generate_figure_3.py                # Standalone script for Figure 3
│   └── generate_figure_4.py                # Standalone script for Figure 4
├── figures/
│   ├── tiff/                               # Figure_1.tiff .. Figure_4.tiff (LZW compressed)
│   └── pdf/                                # Figure_1.pdf .. Figure_4.pdf (Vector PDF)
└── scripts/
    └── run_all.sh                          # End-to-end benchmark check & figure generation
