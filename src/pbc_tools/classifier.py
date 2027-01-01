# -*- coding: utf-8 -*-
"""Boundary classifier: faces, edges and vertices; sorting; purification."""

from __future__ import annotations

from typing import Dict, List, Tuple

from .config import FACE_GROUPS, Node


class BoundaryClassifier:
    """Sort the mesh nodes into face nodes, edge nodes and vertices by position.

    Method:
      - 6 faces: nodes at the minimum / maximum coordinate of each axis
      - 12 edges: intersection of two faces
      - 8 vertices: intersection of three edges
      - purification: remove edges and vertices from the faces,
        and vertices from the edges
    """

    # ── helpers ──

    @staticmethod
    def _coord(n: Node, axis: int) -> float:
        """Coordinate by index: 0→x, 1→y, 2→z."""
        return (n.x, n.y, n.z)[axis]

    @staticmethod
    def _sort_nodes(nodes: List[Node], keys: Tuple[int, ...]) -> List[Node]:
        """Multi-key stable sort. The last entry of ``keys`` is the primary key."""
        result = nodes[:]
        for k in keys:
            result.sort(key=lambda n: BoundaryClassifier._coord(n, k))
        return result

    # ── faces ──

    @classmethod
    def classify_faces(cls, nodes: List[Node], bounds: Dict[str, float]) -> Dict[str, List[Node]]:
        """
        Assign the nodes to the 6 faces and sort them.

        Returns: {'x0': [Node,...], 'x1': [...], 'y0': [...], ...}
        """
        faces: Dict[str, List[Node]] = {}
        axis_names = ["x", "y", "z"]

        for fg in FACE_GROUPS:
            axis = axis_names[fg.coord_idx]
            v_min = bounds[f"{axis}_min"]
            v_max = bounds[f"{axis}_max"]

            # nodes on the two opposite faces
            nodes_min = [n for n in nodes if cls._coord(n, fg.coord_idx) == v_min]
            nodes_max = [n for n in nodes if cls._coord(n, fg.coord_idx) == v_max]

            # same ordering on both faces, so that opposite nodes pair up one to one
            faces[fg.name_min] = cls._sort_nodes(nodes_min, (fg.coord_idx, *fg.sort_keys))
            faces[fg.name_max] = cls._sort_nodes(nodes_max, (fg.coord_idx, *fg.sort_keys))

            print(f"[Classifier] {fg.name_min}({fg.label_min}): {len(faces[fg.name_min])} nodes, "
                  f"{fg.name_max}({fg.label_max}): {len(faces[fg.name_max])} nodes")

        return faces

    # ── edges ──

    @classmethod
    def classify_edges(cls, faces: Dict[str, List[Node]]) -> Dict[str, List[int]]:
        """
        Node ids of the 12 edges, as pairwise intersections of the face sets.

        Naming (after Boeff 2016, Fig. 2.15):
          T1=Top∩Front  T2=Top∩Right  T3=Top∩Rear  T4=Top∩Left
          B1=Bottom∩Front  B2=Bottom∩Right  B3=Bottom∩Rear  B4=Bottom∩Left
          M1=Left∩Front  M2=Right∩Front  M3=Right∩Rear  M4=Left∩Rear

        Returns: {'T1': [id,...], 'T2': [...], ...}
        """
        # node-id set of each face
        face_ids = {name: {n.id for n in nlist} for name, nlist in faces.items()}

        # edge definitions: (edge, face A, face B)
        edge_defs = [
            ("T1", "y1", "z0"), ("T2", "y1", "x1"), ("T3", "y1", "z1"), ("T4", "y1", "x0"),
            ("B1", "y0", "z0"), ("B2", "y0", "x1"), ("B3", "y0", "z1"), ("B4", "y0", "x0"),
            ("M1", "x0", "z0"), ("M2", "x1", "z0"), ("M3", "x1", "z1"), ("M4", "x0", "z1"),
        ]

        edges: Dict[str, List[int]] = {}
        for ename, fa, fb in edge_defs:
            ids = sorted(face_ids[fa] & face_ids[fb])
            edges[ename] = ids
            print(f"[Classifier] Edge {ename} ({fa}∩{fb}): {len(ids)} nodes")

        return edges

    # ── vertices ──

    @classmethod
    def classify_vertices(cls, edges: Dict[str, List[int]]) -> Dict[str, int]:
        """
        The 8 vertices, each as the intersection of three edges.

        Naming: V1–V4 lie on the z_max face, H1–H4 on the z_min face.
        Returns: {'V1': node_id, 'V2': node_id, ...}
        """
        edge_sets = {name: set(ids) for name, ids in edges.items()}

        vertex_defs = [
            ("V1", ("B4", "M4", "B3")),
            ("V2", ("B2", "B3", "M3")),
            ("V3", ("T2", "T3", "M3")),
            ("V4", ("T4", "M4", "T3")),
            ("H1", ("M1", "B1", "B4")),
            ("H2", ("B1", "B2", "M2")),
            ("H3", ("T1", "M2", "T2")),
            ("H4", ("M1", "T1", "T4")),
        ]

        vertices: Dict[str, int] = {}
        for vname, (e1, e2, e3) in vertex_defs:
            common = edge_sets[e1] & edge_sets[e2] & edge_sets[e3]
            if len(common) != 1:
                raise ValueError(f"Vertex {vname} should be exactly 1 node, found {len(common)}: {common}")
            vertices[vname] = common.pop()
            print(f"[Classifier] Vertex {vname}: node {vertices[vname]}")

        return vertices

    # ── purification ──

    @staticmethod
    def purify(
        faces: Dict[str, List[Node]],
        edges: Dict[str, List[int]],
        vertices: Dict[str, int],
    ) -> Tuple[Dict[str, List[int]], Dict[str, List[int]]]:
        """Remove edge and vertex nodes from the faces, and vertex nodes from the edges.

        Returns: (pure_faces, pure_edges)
          pure_faces: {'Left': [id,...], 'Right': [...], ...}
          pure_edges: {'T1': [id,...], 'T2': [...], ...}
        """
        # all edge and vertex node ids
        all_edge_ids: set = set()
        for ids in edges.values():
            all_edge_ids.update(ids)
        all_vertex_ids: set = set(vertices.values())

        # faces: drop edge and vertex nodes
        to_remove_from_face = all_edge_ids | all_vertex_ids

        # face name → label
        name_to_label: Dict[str, str] = {}
        for fg in FACE_GROUPS:
            name_to_label[fg.name_min] = fg.label_min
            name_to_label[fg.name_max] = fg.label_max

        pure_faces: Dict[str, List[int]] = {}
        for fname, nlist in faces.items():
            label = name_to_label[fname]
            pure_faces[label] = [n.id for n in nlist if n.id not in to_remove_from_face]
            print(f"[Purify] {fname}({label}): face {len(nlist)} → pure {len(pure_faces[label])}")

        # edges: drop vertex nodes
        pure_edges: Dict[str, List[int]] = {}
        for ename, ids in edges.items():
            pure_edges[ename] = [nid for nid in ids if nid not in all_vertex_ids]
            print(f"[Purify] Edge {ename}: {len(ids)} → pure {len(pure_edges[ename])}")

        return pure_faces, pure_edges
