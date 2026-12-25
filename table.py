#!/usr/bin/env python3
"""Force F_x on the first atom (Ha/bohr) of all crystals, read from the outputs in this folder."""
import os
import re

print("| crystal | finite difference of the energy | current CP2K master, run 1 | run 2 | pull request, run 1 | run 2 |")
print("|---|---|---|---|---|---|")
for crystal in ("C", "Si", "SiC", "BN", "BP", "AlP", "LiH"):
    numbers = {}
    for run in os.listdir(crystal):
        text = open(f"{crystal}/{run}/cp2k.out", errors="replace").read()
        numbers[run] = float(re.search(r"FORCES\|\s+1\s+(\S+)", text).group(1))
        numerical = re.search(r"DEBUG\|\s+1\s+x\s+(\S+)\s+(\S+)", text)
        if numerical:
            numbers["numerical", "1e-7" in run] = float(numerical.group(1))
    rows = [(crystal, ("numerical", False), "pull_request_run_1", "pull_request_run_2_with_numerical_force")]
    if ("numerical", True) in numbers:
        rows.append((crystal + ", EPS_SCF 1e-7", ("numerical", True), "", "pull_request_with_numerical_force_eps_scf_1e-7"))
    for name, reference, first, second in rows:
        master = ("current_master_run_1", "current_master_run_2") if first else ("", "")
        print(f"| {name} | " + " | ".join(f"{numbers[n]:.8f}" if n in numbers else "" for n in (reference, *master, first, second)) + " |")
