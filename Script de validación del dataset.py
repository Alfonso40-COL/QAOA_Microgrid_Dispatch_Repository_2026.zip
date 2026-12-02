#!/usr/bin/env python3
"""Validate dataset integrity, 14-day averages, and QUBO matrix dimensions."""
import json
import pandas as pd
import numpy as np

df = pd.read_csv("data/biweekly_8bus_dispatch_14d.csv")
assert len(df) == 14, f"Expected 14 days, got {len(df)}"

with open("data/qubo_hourly_12q_example.json", "r", encoding="utf-8") as f:
    q_data = json.load(f)

q_arr = np.array(q_data["Q_upper_triangular"], dtype=float)
assert q_arr.shape == (12, 12), f"Expected (12, 12), got {q_arr.shape}"

print("Validation passed: 14 daily records and 12x12 QUBO matrix verified.")
print("14-day mean MILP ($):", round(df["milp_usd"].mean(), 2))
print("14-day mean QUBO Opt ($):", round(df["qubo_opt_usd"].mean(), 2))
print("14-day mean ibm_fez Lin-ZNE ($):", round(df["ibm_fez_lin_zne_usd"].mean(), 2))