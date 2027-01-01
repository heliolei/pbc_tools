# pbc_tools

Generate periodic boundary conditions (PBC) for a cuboid RVE mesh in Abaqus.

`pbc_tools` reads the nodes of an Abaqus input file, finds the faces, edges and vertices of the box,
and writes the `*Nset` and `*Equation` cards that tie opposite boundary nodes together.
It needs only the Python standard library. Abaqus is needed only to run the resulting model.

The method is the three-dimensional "Coupling-U" scheme of Boeff's thesis, Sec. 2.4
(see [docs/REFERENCES.md](docs/REFERENCES.md)).

## Install

```bash
git clone https://github.com/heliolei/pbc_tools.git
cd pbc_tools
pip install -e .
```

Python 3.8 or later. Tested with Python 3.13 on Linux.

## Quick start

```bash
pbc-generate --input examples/test_inp_by_abq/pbc_test_raw.inp --output pbc_output
```

This reads a 20 × 20 × 20 cube (9 261 nodes) and writes two files in well under a second:

| File | Content |
|---|---|
| `pbc_output/pbc_equations.txt` | 2 402 `*Nset` and 3 774 `*Equation` cards: the periodic constraints |
| `pbc_output/boundary_nsets.txt` | six node sets `x0 x1 y0 y1 z0 z1`, one per face of the box (optional, for post-processing) |

Options: `--instance` is the name of the Abaqus instance the node sets refer to (default `Part-1-1`).

From Python:

```python
from pbc_tools import PBCConfig, run_pbc_pipeline

run_pbc_pipeline(PBCConfig(inp_path="mesh.inp", output_dir="pbc_output", instance_name="Part-1-1"))
```

## Using the result in Abaqus

1. Paste the content of `pbc_equations.txt` into the assembly, after `*End Instance` and before `*End Assembly`.
   The node sets carry `instance=<name>`, so they must be defined at assembly level.
2. Apply boundary conditions only to the four independent vertices. All other boundary nodes follow from the equations.

| Vertex | Position | | Vertex | Position |
|---|---|---|---|---|
| `V1` | (x min, y min, z max) | | `H1` | (x min, y min, z min) |
| `V2` | (x max, y min, z max) | | `H2` | (x max, y min, z min) |
| `V3` | (x max, y max, z max) | | `H3` | (x max, y max, z min) |
| `V4` | (x min, y max, z max) | | `H4` | (x min, y max, z min) |

`V1`, `V2`, `V4` and `H1` are independent. The equations impose, for every pair of opposite nodes,

```
u(x max) - u(x min) = u(V2) - u(V1)
u(y max) - u(y min) = u(V4) - u(V1)
u(z min) - u(z max) = u(H1) - u(V1)
```

so the three differences on the right are the macroscopic deformation of the cell.
For example, a uniaxial strain of 1 % along x on the cube above (edge length 1) is:

```
*Boundary
V1_Node_8841, 1, 3, 0.0
V2_Node_21,   1, 1, 0.01
V2_Node_21,   2, 3, 0.0
V4_Node_8821, 1, 1, 0.0
V4_Node_8821, 3, 3, 0.0
H1_Node_9261, 1, 2, 0.0
```

The node-set names contain the node numbers of your own mesh; read them from the top of `pbc_equations.txt`.
This loading block is an illustration derived from the equations; it is not run by the tests, which do not call Abaqus.

## Requirements on the mesh

- The RVE is a box aligned with the coordinate axes.
- Opposite faces carry matching nodes (the same in-plane coordinates), as in a voxel mesh or a structured hexahedral mesh.
  Nodes are paired by sorting, so a mesh without this property gives wrong pairs or an error.
- The file has one part. Only the first `*Node` block is read; the keyword must be written `*Node`, and node lines are comma-separated `id, x, y, z`.
- Face nodes are found by exact comparison with the smallest and largest coordinate, so boundary coordinates must be exact.

## Examples

| Directory | Mesh | Source |
|---|---|---|
| [`examples/test_inp_by_abq/`](examples/test_inp_by_abq/) | 20 × 20 × 20 cube, 9 261 nodes, 0.9 MB | Abaqus/CAE 2022, from the script in that directory |
| [`examples/test_inp_by_knpy/`](examples/test_inp_by_knpy/) | 100-grain polycrystal, 40 × 40 × 40 voxels, 68 921 nodes, 5.9 MB | reconstructed with kanapy from the author's own EBSD measurement |

## Tests

```bash
python3 -m unittest discover tests -v
```

The tests run the pipeline on both examples and check the number of cards, the independent vertices,
and that every equation admits a homogeneous deformation of the cell.

## Origin

This package is a rewrite of the author's earlier single-file script, kept unchanged in [`legacy/`](legacy/).
The rewrite imposes the same constraints as that script.
`tests/test_legacy_equivalence.py` runs both on the 100-grain example and checks that, for each degree of freedom,
the two sets of 4 918 equations span the same row space.
The output text is not identical: some node-set labels differ,
and 117 of the 14 754 equations are written between a different but equivalent pair of edges.

## Citing

See [CITATION.cff](CITATION.cff). Please also cite the thesis that describes the method ([docs/REFERENCES.md](docs/REFERENCES.md)).

## License

MIT, see [LICENSE](LICENSE).
