# legacy

`generate_pbc.py` is the original script that `pbc_tools` was rewritten from: one flat file, exported from a notebook.
It is kept for reference and for the equivalence test (`tests/test_legacy_equivalence.py`). It is not maintained.

To run it, start it from a directory that has `../input/rve_gr100_vox40.inp` and `../output/` next to it; the paths are hard-coded.
Two things to know before using its output directly:

- It writes the eight vertex `*Nset` cards without their data line (the node number), so `pbc_equations.txt` needs those lines added before Abaqus accepts it.
- It appends to `boundary_nsets.txt` instead of overwriting it.

Use the package in `src/pbc_tools/` instead.
