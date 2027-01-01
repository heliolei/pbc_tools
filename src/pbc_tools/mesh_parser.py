# -*- coding: utf-8 -*-
"""Mesh parser: read the nodes from an Abaqus .inp file."""

from __future__ import annotations

from typing import Dict, List

from .config import Node


class MeshParser:
    """Read the nodes of the first *Node block of an Abaqus .inp file.

    Only node coordinates are read; *Element and everything after it are ignored.
    Node lines are expected as: id, x, y, z (comma-separated).
    """

    @staticmethod
    def parse(filepath: str) -> List[Node]:
        """Read the *Node block of the .inp file and return the list of nodes."""
        nodes: List[Node] = []
        in_node_block: bool = False

        with open(filepath, 'r') as f:
            for line in f:
                stripped = line.strip()
                if not stripped:
                    continue

                # start of the node block
                if stripped.startswith("*Node"):
                    in_node_block = True
                    continue

                # next keyword: the node block is over
                if in_node_block and stripped.startswith("*"):
                    break

                if in_node_block:
                    parts = stripped.split(",")
                    if len(parts) >= 4:
                        nodes.append(Node(
                            id=int(parts[0]),
                            x=float(parts[1]),
                            y=float(parts[2]),
                            z=float(parts[3]),
                        ))

        if not nodes:
            raise ValueError(f"No nodes found in a *Node block of {filepath}")

        print(f"[MeshParser] read {len(nodes)} nodes")
        return nodes

    @staticmethod
    def get_bounds(nodes: List[Node]) -> Dict[str, float]:
        """Return the minimum and maximum node coordinate along x, y and z."""
        xs = [n.x for n in nodes]
        ys = [n.y for n in nodes]
        zs = [n.z for n in nodes]
        return {
            "x_min": min(xs), "x_max": max(xs),
            "y_min": min(ys), "y_max": max(ys),
            "z_min": min(zs), "z_max": max(zs),
        }
