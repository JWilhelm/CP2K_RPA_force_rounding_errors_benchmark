#!/usr/bin/env python3
"""Inputs of the benchmark: nine crystals, cc-pVQZ-GTH-HF, 3x3x3 k-points, first atom displaced by 0.05 A along x.

Usage: python3 make_inputs.py Si/current_master_run_1/in.inp  (every input of this folder can be the template)
"""
import os, sys
template = open(sys.argv[1]).read()
# name: (first atom, valence), (second atom, valence), lattice constant in A, position of the second atom in units of a
crystals = {
    "C": (("C", 4), ("C", 4), 3.567, 0.25), "Si": (("Si", 4), ("Si", 4), 5.430, 0.25),
    "SiC": (("Si", 4), ("C", 4), 4.360, 0.25), "BN": (("B", 3), ("N", 5), 3.615, 0.25),
    "BP": (("B", 3), ("P", 5), 4.538, 0.25), "AlP": (("Al", 3), ("P", 5), 5.463, 0.25),
    "MgO": (("Mg", 10), ("O", 6), 4.211, 0.5), "LiF": (("Li", 3), ("F", 7), 4.026, 0.5),
    "LiH": (("Li", 3), ("H", 1), 4.084, 0.5)}
for name, (atom1, atom2, a, x) in crystals.items():
    h = a/2
    kinds = ""
    for element, q in dict([atom1, atom2]).items():
        kinds += (f"    &KIND {element}\n      BASIS_SET cc-pVQZ-GTH-HF-q{q}\n"
                  f"      POTENTIAL GTH-HF-q{q}\n    &END KIND\n")
    subsys = (f"  &SUBSYS\n    &CELL\n      A 0.0 {h:.6f} {h:.6f}\n      B {h:.6f} 0.0 {h:.6f}\n      C {h:.6f} {h:.6f} 0.0\n"
              f"      PERIODIC XYZ\n      CANONICALIZE F\n    &END CELL\n    &COORD\n      {atom1[0]} 0.05 0.0 0.0\n"
              f"      {atom2[0]} {a*x:.6f} {a*x:.6f} {a*x:.6f}\n    &END COORD\n{kinds}  &END SUBSYS\n&END FORCE_EVAL\n")
    text = template[:template.index("  &SUBSYS")] + subsys
    if name == "SiC":  # with 1e-5 the SCF residual stays at 2e-5 for 200 steps, the energy is constant to 1e-12 Ha
        text = text.replace("EPS_SCF 1.0E-5", "EPS_SCF 3.0E-5")
    debug = text.replace("RUN_TYPE ENERGY_FORCE", "RUN_TYPE DEBUG").replace(
        "&FORCE_EVAL\n", "&DEBUG\n  DEBUG_FORCES T\n  DEBUG_STRESS_TENSOR F\n  DX 0.004\n  STOP_ON_MISMATCH F\n"
        "  CHECK_ATOM_FORCE 1 x\n&END DEBUG\n&FORCE_EVAL\n", 1)
    for run in ("current_master_run_1", "current_master_run_2", "pull_request_run_1",
                "pull_request_run_2_with_numerical_force"):
        os.makedirs(f"{name}/{run}", exist_ok=True)
        open(f"{name}/{run}/in.inp", "w").write(debug if "numerical" in run else text)
