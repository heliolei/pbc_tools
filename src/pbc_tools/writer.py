# -*- coding: utf-8 -*-
"""Writer: the node-set and constraint-equation files, in Abaqus syntax."""

from __future__ import annotations

from typing import Dict, List

from .config import FACE_GROUPS, Node


class PBCWriter:
    """Write the classified node sets and the constraint equations to files."""

    @staticmethod
    def write_boundary_nsets(
        faces: Dict[str, List[Node]],
        output_path: str,
        nodes_per_line: int = 16,
    ) -> None:
        """
        Write one *Nset per boundary face (6 in total).
        Each face: *Nset, nset=<name>, then the node ids, at most
        ``nodes_per_line`` per line.
        """
        lines: List[str] = []
        for fg in FACE_GROUPS:
            for fname in (fg.name_min, fg.name_max):
                nlist = faces[fname]
                lines.append(f"*Nset,nset={fname}\n")
                for i, node in enumerate(nlist):
                    if i > 0:
                        if i % nodes_per_line == 0:
                            lines.append("\n")
                        else:
                            lines.append(",")
                    lines.append(str(node.id))
                lines.append("\n")

        with open(output_path, 'w') as f:
            f.write("".join(lines))
        print(f"[Writer] boundary_nsets → {output_path}")

    @staticmethod
    def write_pbc_equations(content: str, output_path: str) -> None:
        """Write pbc_equations.txt."""
        with open(output_path, 'w') as f:
            f.write(content)

        # counts
        n_nsets = content.count("*Nset")
        n_eqs = content.count("*Equation")
        print(f"[Writer] pbc_equations → {output_path}  ({n_nsets} *Nset, {n_eqs} *Equation)")
