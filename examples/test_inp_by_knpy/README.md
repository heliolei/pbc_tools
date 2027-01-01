# 100-grain polycrystal

`rve_gr100_vox40.inp`: a voxel mesh of 40 × 40 × 40 C3D8 elements (68 921 nodes, 0.12 mm edge) with 100 grains,
each an element set with its own solid section.

The microstructure was reconstructed with [kanapy](https://github.com/ICAMS/Kanapy) from an EBSD map measured by the author.
The file holds the mesh and the grain sets only: no material definition, no orientations, no boundary conditions.

```bash
pbc-generate --input examples/test_inp_by_knpy/rve_gr100_vox40.inp --output pbc_output
```

Expected: 9 602 `*Nset` and 14 754 `*Equation` cards.
