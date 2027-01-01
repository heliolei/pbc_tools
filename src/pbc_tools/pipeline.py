# -*- coding: utf-8 -*-
"""Pipeline: the full PBC generation, from mesh to output files."""

from __future__ import annotations

from pathlib import Path

from .classifier import BoundaryClassifier
from .config import PBCConfig
from .equations import EquationGenerator
from .mesh_parser import MeshParser
from .writer import PBCWriter


def run_pbc_pipeline(config: PBCConfig) -> None:
    """Run the full PBC generation."""
    out_dir = Path(config.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("Periodic boundary condition generation")
    print(f"  Input:    {config.inp_path}")
    print(f"  Output:   {config.output_dir}/")
    print(f"  Instance: {config.instance_name}")
    print("=" * 60)

    # 1. read the mesh
    nodes = MeshParser.parse(config.inp_path)
    bounds = MeshParser.get_bounds(nodes)
    print(f"  Bounds: x∈[{bounds['x_min']:.3f}, {bounds['x_max']:.3f}], "
          f"y∈[{bounds['y_min']:.3f}, {bounds['y_max']:.3f}], "
          f"z∈[{bounds['z_min']:.3f}, {bounds['z_max']:.3f}]")

    # 2. classify the boundary nodes
    faces = BoundaryClassifier.classify_faces(nodes, bounds)
    edges = BoundaryClassifier.classify_edges(faces)
    vertices = BoundaryClassifier.classify_vertices(edges)
    pure_faces, pure_edges = BoundaryClassifier.purify(faces, edges, vertices)

    # 3. build the constraint equations
    gen = EquationGenerator(vertices, config.instance_name)
    pbc_content = gen.generate_all(pure_faces, pure_edges)

    # 4. write the files
    PBCWriter.write_boundary_nsets(faces, str(out_dir / "boundary_nsets.txt"))
    PBCWriter.write_pbc_equations(pbc_content, str(out_dir / "pbc_equations.txt"))

    # 5. summary
    print("\n" + "=" * 60)
    print("Summary:")
    print(f"  Nodes in mesh: {len(nodes)}")
    print(f"  Vertices: {len(vertices)}")
    print(f"  Edge nodes (vertices excluded): {sum(len(v) for v in pure_edges.values())}")
    print(f"  Face nodes (edges excluded): {sum(len(v) for v in pure_faces.values())}")
    independent = ["V1", "V2", "V4", "H1"]
    print(f"  Independent vertices ({len(independent)}): "
          f"{', '.join(f'{v}={vertices[v]}' for v in independent)}")
    print("=" * 60)
