# -*- coding: utf-8 -*-
"""Equation generator: the Abaqus *Nset and *Equation constraint cards."""

from __future__ import annotations

import sys
from typing import Dict, List, Tuple


class EquationGenerator:
    """Abaqus linear constraint equations of the Coupling-U scheme.

    Form of each 4-term *Equation:
      u(slave_i) - u(master_i) = u(ref_plus) - u(ref_minus)
      written as: slave(+1) + master(-1) + ref_plus(-1) + ref_minus(+1) = 0
    """

    def __init__(self, vertices: Dict[str, int], instance: str = "Part-1-1"):
        self.vertices = vertices
        self.instance = instance

    # ── Abaqus cards ──

    def _nset(self, name: str, node_id: int) -> str:
        """One *Nset card holding a single node."""
        return f"*Nset, nset={name}_{node_id}, instance={self.instance}\n{node_id},\n"

    def _equation_4term(self, slave_name: str, slave_id: int, master_name: str, master_id: int,
                        ref_plus: str, ref_minus: str) -> str:
        """The three 4-term *Equation cards (one per dof) of one node pair."""
        rp = self.vertices[ref_plus]
        rm = self.vertices[ref_minus]
        lines = []
        for dof, _dof_label in [(1, "u_x"), (2, "u_y"), (3, "u_z")]:
            lines.append(f"*Equation\n4\n"
                         f"{slave_name}_{slave_id}, {dof},  1.\n"
                         f"{master_name}_{master_id}, {dof}, -1.\n"
                         f"{ref_plus}_Node_{rp}, {dof}, -1.\n"
                         f"{ref_minus}_Node_{rm}, {dof},  1.\n")
        return "".join(lines)

    def _check_lengths(self, pairs: List[Tuple[str, List[int]]]) -> None:
        """Check that all the paired lists have the same length."""
        lengths = [len(ids) for _, ids in pairs]
        if len(set(lengths)) > 1:
            names = [name for name, _ in pairs]
            raise ValueError(f"Edge node sets differ in length: {dict(zip(names, lengths))}")

    # ── all constraints ──

    def generate_all(
        self,
        pure_faces: Dict[str, List[int]],
        pure_edges: Dict[str, List[int]],
    ) -> str:
        """Return the full content of pbc_equations.txt."""
        buf: List[str] = []
        w = buf.append  # shorthand

        # ─── 0. *Nset of the 8 vertices ───
        w("**\n** ****************** vertices starts ******************\n**\n")
        for vname in ["V1", "V2", "V3", "V4", "H1", "H2", "H3", "H4"]:
            w(self._nset(f"{vname}_Node", self.vertices[vname]))
        w("**\n** ****************** vertices ends ******************\n**\n")

        # ─── 1. face nodes (edges excluded) ───
        face_pairs = [
            ("Front", "Rear", "H1", "V1"),    # z faces: z0↔z1
            ("Bottom", "Top", "V1", "V4"),    # y faces: y0↔y1
            ("Right", "Left", "V2", "V1"),    # x faces: x1↔x0
        ]

        for label_a, label_b, ref_plus, ref_minus in face_pairs:
            ids_a = pure_faces[label_a]
            ids_b = pure_faces[label_b]
            if len(ids_a) != len(ids_b):
                sys.exit(f"ERROR: {label_a}({len(ids_a)}) != {label_b}({len(ids_b)})")

            w(f"**\n** ************ {label_a}-{label_b} constraints starts ************\n**\n")
            for nid_a, nid_b in zip(ids_a, ids_b):
                w(self._nset(f"{label_a}Node", nid_a))
                w(self._nset(f"{label_b}Node", nid_b))
                w(self._equation_4term(f"{label_a}Node", nid_a, f"{label_b}Node", nid_b, ref_plus, ref_minus))
            w(f"**\n** ************ {label_a}-{label_b} constraints ends ************\n**\n")

        # ─── 2. edge nodes (vertices excluded) ───
        # X-Y plane: T2↔T4, B2↔B4, T4↔B4
        w("**\n** ************ X-Y plane constraints starts ************\n**\n")
        self._check_lengths([("T2", pure_edges["T2"]), ("T4", pure_edges["T4"]),
                             ("B2", pure_edges["B2"]), ("B4", pure_edges["B4"])])
        for t2, t4, b2, b4 in zip(pure_edges["T2"], pure_edges["T4"],
                                  pure_edges["B2"], pure_edges["B4"]):
            w(self._nset("T2_Node", t2)); w(self._nset("T4_Node", t4))
            w(self._nset("B2_Node", b2)); w(self._nset("B4_Node", b4))
            w(self._equation_4term("T2_Node", t2, "T4_Node", t4, "V2", "V1"))
            w(self._equation_4term("B2_Node", b2, "B4_Node", b4, "V2", "V1"))
            w(self._equation_4term("T4_Node", t4, "B4_Node", b4, "V4", "V1"))
        w("**\n** ************ X-Y plane constraints ends ************\n**\n")

        # Y-Z plane: T3↔T1, B3↔B1, T1↔B1
        w("**\n** ************ Y-Z plane constraints starts ************\n**\n")
        self._check_lengths([("T3", pure_edges["T3"]), ("T1", pure_edges["T1"]),
                             ("B3", pure_edges["B3"]), ("B1", pure_edges["B1"])])
        for t3, t1, b3, b1 in zip(pure_edges["T3"], pure_edges["T1"],
                                  pure_edges["B3"], pure_edges["B1"]):
            w(self._nset("T3_Node", t3)); w(self._nset("T1_Node", t1))
            w(self._nset("B3_Node", b3)); w(self._nset("B1_Node", b1))
            w(self._equation_4term("T3_Node", t3, "T1_Node", t1, "V1", "H1"))
            w(self._equation_4term("B3_Node", b3, "B1_Node", b1, "V1", "H1"))
            w(self._equation_4term("T1_Node", t1, "B1_Node", b1, "V4", "V1"))
        w("**\n** ************ Y-Z plane constraints ends ************\n**\n")

        # X-Z plane: M3↔M4, M2↔M1, M4↔M1
        w("**\n** ************ X-Z plane constraints starts ************\n**\n")
        self._check_lengths([("M3", pure_edges["M3"]), ("M4", pure_edges["M4"]),
                             ("M2", pure_edges["M2"]), ("M1", pure_edges["M1"])])
        for m3, m4, m2, m1 in zip(pure_edges["M3"], pure_edges["M4"],
                                  pure_edges["M2"], pure_edges["M1"]):
            w(self._nset("M1_Node", m1)); w(self._nset("M2_Node", m2))
            w(self._nset("M3_Node", m3)); w(self._nset("M4_Node", m4))
            w(self._equation_4term("M3_Node", m3, "M4_Node", m4, "V2", "V1"))
            w(self._equation_4term("M2_Node", m2, "M1_Node", m1, "V2", "V1"))
            w(self._equation_4term("M4_Node", m4, "M1_Node", m1, "V1", "H1"))
        w("**\n** ************ X-Z plane constraints ends ************\n**\n")

        # ─── 3. vertices ───
        w("**\n** ************ Corner nodes constraints starts ************\n**\n")
        vref = self.vertices  # shortcut
        corner_pairs = [
            ("H3", "V3", "H1", "V1"),
            ("H2", "V2", "H1", "V1"),
            ("H4", "V4", "H1", "V1"),
            ("V3", "V4", "V2", "V1"),
        ]
        for slave, master, rp, rm in corner_pairs:
            w(self._equation_4term(f"{slave}_Node", vref[slave],
                                   f"{master}_Node", vref[master], rp, rm))
        w("**\n** ************ Corner nodes constraints ends ************\n**\n")

        return "".join(buf)
