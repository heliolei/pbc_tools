# -*- coding: utf-8 -*-
"""Basic data structures and the face-pair table."""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Tuple


@dataclass
class Node:
    """A finite-element node: id and 3D coordinates."""
    id: int
    x: float
    y: float
    z: float


@dataclass
class PBCConfig:
    """Settings of one PBC generation run."""
    inp_path: str
    output_dir: str
    instance_name: str = "Part-1-1"


@dataclass
class FaceGroup:
    """A pair of opposite faces: names, labels and how to pair their nodes."""
    name_min: str             # e.g. "x0" (Left)
    name_max: str             # e.g. "x1" (Right)
    label_min: str            # human-readable label, "Left"
    label_max: str            # "Right"
    coord_idx: int            # axis normal to the faces: 0→x, 1→y, 2→z
    sort_keys: Tuple[int, int]    # the two other axes, used for sorting
    ref_vertex_minus: str     # reference vertex in *Equation (minus side)
    ref_vertex_plus: str      # reference vertex in *Equation (plus side)


# ──────────────────────────────────────────────
# Face pairs (3D Coupling-U scheme).
# Nodes are sorted along the two in-plane axes, so that the nodes of
# opposite faces correspond one to one.
# ──────────────────────────────────────────────

FACE_GROUPS: List[FaceGroup] = [
    #     name  label      coord  sort_keys   ref_v(-)  ref_v(+)
    FaceGroup("x0", "x1", "Left",   "Right",  0, (1, 2), "V1", "V2"),  # x faces: sort (x,y,z) → effective (z,y)
    FaceGroup("y0", "y1", "Bottom", "Top",    1, (0, 2), "V1", "V4"),  # y faces: sort (y,x,z) → effective (z,x)
    FaceGroup("z0", "z1", "Front",  "Rear",   2, (0, 1), "V1", "H1"),  # z faces: sort (z,x,y) → effective (y,x)
]
