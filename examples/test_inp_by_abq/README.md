# Cube exported by Abaqus/CAE

A 1 × 1 × 1 cube meshed with 20 × 20 × 20 C3D8R elements (9 261 nodes, 8 000 elements), elastic steel (E = 210 GPa, ν = 0.3).

| File | Content |
|---|---|
| `create_cube.py` | Abaqus/CAE script that builds the model and writes `pbc_test_raw.inp` |
| `pbc_test_raw.inp` | the mesh, as written by Abaqus/CAE 2022 |
| `pbc_test_pbc/` | output of `pbc_tools` for this mesh |

Regenerate the mesh (needs Abaqus):

```bash
cd examples/test_inp_by_abq
abaqus cae noGUI=create_cube.py
```

Regenerate the constraints (from the repository root):

```bash
pbc-generate --input examples/test_inp_by_abq/pbc_test_raw.inp \
             --output examples/test_inp_by_abq/pbc_test_pbc --instance Part-1-1
```

Expected: 2 402 `*Nset` and 3 774 `*Equation` cards. Each face has 441 nodes (361 once edges are removed),
each edge 21 nodes (19 once vertices are removed).
