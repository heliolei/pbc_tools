# -*- coding: utf-8 -*-
"""pbc_tools: periodic boundary conditions for Abaqus RVE meshes.

Implements the three-dimensional "Coupling-U" scheme described in Sec. 2.4 of
M. Boeff's doctoral thesis (Ruhr-Universität Bochum, 2016).

Modules:
    config      - data structures (Node, PBCConfig, FaceGroup) and the FACE_GROUPS table
    mesh_parser - MeshParser: read node coordinates from an .inp file
    classifier  - BoundaryClassifier: find faces, edges and vertices; sort and purify them
    equations   - EquationGenerator: write the *Nset and *Equation cards
    writer      - PBCWriter: write boundary_nsets.txt and pbc_equations.txt
    pipeline    - run_pbc_pipeline: the whole procedure

Invariants:
    - Of the 8 vertices, only V1, V2, V4 and H1 are independent; loads and
      boundary conditions are applied to these four nodes.
    - Every other boundary node is tied to them through *Equation.
    - Over-constraint is avoided by removing edge nodes from the faces and
      vertex nodes from the edges before the equations are written.
"""

from .config import Node, PBCConfig, FaceGroup, FACE_GROUPS
from .mesh_parser import MeshParser
from .classifier import BoundaryClassifier
from .equations import EquationGenerator
from .writer import PBCWriter
from .pipeline import run_pbc_pipeline

__all__ = [
    "Node",
    "PBCConfig",
    "FaceGroup",
    "FACE_GROUPS",
    "MeshParser",
    "BoundaryClassifier",
    "EquationGenerator",
    "PBCWriter",
    "run_pbc_pipeline",
]
