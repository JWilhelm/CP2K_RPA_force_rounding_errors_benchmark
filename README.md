# CP2K: rounding errors in the forces of RI_RS_RPA with k-points

Inputs and outputs for the CP2K pull request "RI_RS_RPA forces with k-points: avoid large rounding errors with nearly linearly dependent basis sets".

Each crystal is run twice with the current CP2K master and twice with the pull request, with the same settings. The second run with the pull request also computes the force as a finite difference of the total energy (`RUN_TYPE DEBUG`, displacement ±0.004 bohr).

- Test set, fixed before the runs: nine crystals (C, Si, SiC, BN, BP, AlP, MgO, LiF, LiH) with two atoms per cell; the first atom is displaced by 0.05 Å along x.
- Basis set cc-pVQZ-GTH-HF (file `BASIS_ccGTH` of CP2K), GTH-HF pseudopotentials, `3x3x3` k mesh, EPS_SCF 1e-5 unless noted below.
- One node with 128 cores (8 MPI ranks with 16 threads) for each run; only LiH with EPS_SCF 1e-7 used two nodes (16 MPI ranks).

## Force on the displaced atom along x (Ha/bohr)

| crystal | finite difference of the energy | current CP2K master, run 1 | run 2 | pull request, run 1 | run 2 |
|---|---|---|---|---|---|
| C | -0.04417226 | -0.08690350 | 0.01864153 | -0.04417788 | -0.04417787 |
| Si | -0.01494944 | -0.01332065 | -0.01535483 | -0.01495038 | -0.01495038 |
| SiC | -0.01934994 | -0.01674335 | -0.01984417 | -0.01935169 | -0.01935169 |
| BN | -0.02608305 | 0.41898821 | -0.20193171 | -0.02608356 | -0.02608357 |
| BP | -0.02147929 | -0.02151235 | -0.02147235 | -0.02147957 | -0.02147957 |
| AlP | -0.01009738 | -0.01009056 | -0.01009633 | -0.01010026 | -0.01010026 |
| LiH | -0.00114986 | -0.00104489 | -0.00104519 | -0.00104504 | -0.00104503 |
| LiH, EPS_SCF 1e-7 | -0.00104491 |  |  |  | -0.00104504 |

## What the table shows

- **C, Si, SiC, BN**: with the current CP2K master, the force is wrong by 0.0004 to 0.45 Ha/bohr, and two runs of the same input differ. With the pull request, it agrees with the finite difference within 6e-6 Ha/bohr.
- **BP, AlP, LiH**: the current CP2K master already has small errors only (at most 3.4e-5 Ha/bohr).
- **LiH, EPS_SCF 1e-5**: the finite difference is wrong by 1e-4 Ha/bohr because the total energies are not converged well enough. With EPS_SCF 1e-7 (last line of the table, two nodes), it agrees with the force within 2e-7 Ha/bohr. The force itself is the same with both thresholds.
- **MgO, LiF: no result.** The runs were stopped because one force calculation would have taken an estimated 9 hours or more (folder `not_finished`, also with `D_LP_COMPUTATION ANALYTIC`).
- **SiC** is computed with EPS_SCF 3e-5: with 1e-5, the SCF did not reach the threshold in 200 steps, although the energy no longer changed (`not_finished/SiC_EPS_SCF_1e-5`).

## Files

- `<crystal>/<run>/in.inp` and `cp2k.out`: input and output of every run.
- `make_inputs.py` writes the inputs, `table.py` prints the table from the outputs.
- `neutral_paths.py` replaced the account name and the scratch paths in the outputs.
- Current CP2K master: commit 5522b140e. The pull request is this commit plus its two changed files.
