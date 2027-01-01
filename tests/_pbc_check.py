"""Helpers shared by the tests: parse meshes and generated constraint files."""

import re
from fractions import Fraction


def read_nodes(inp_path):
    """Return {node_id: (x, y, z)} from the first *Node block of an Abaqus input file."""
    coords = {}
    inside = False
    with open(inp_path) as f:
        for line in f:
            s = line.strip()
            if s.startswith("*Node"):
                inside = True
                continue
            if inside and s.startswith("*"):
                break
            if inside and s:
                p = s.split(",")
                coords[int(p[0])] = tuple(float(v) for v in p[1:4])
    return coords


def read_equations(path):
    """Return a list of equations; each is (dof, {node_id: coefficient}).

    Every node set written by pbc_tools holds one node and its name ends in
    that node's id (for example ``TopNode_3281``), so the id is read from the name.
    """
    with open(path) as f:
        lines = [l.strip() for l in f]
    eqs = []
    i = 0
    while i < len(lines):
        if lines[i].startswith("*Equation"):
            n_terms = int(lines[i + 1])
            terms = {}
            dof = None
            for t in lines[i + 2:i + 2 + n_terms]:
                name, d, coef = [x.strip() for x in t.split(",")]
                node = int(re.search(r"_(\d+)$", name).group(1))
                dof = int(d)
                terms[node] = terms.get(node, 0) + Fraction(coef.rstrip("."))
            eqs.append((dof, terms))
            i += 2 + n_terms
        else:
            i += 1
    return eqs


def affine_violations(eqs, coords, tol=1e-9):
    """Count equations that a homogeneous deformation u = G.x does not satisfy.

    A periodic constraint set must let the cell deform homogeneously, so each
    equation has to vanish when u is replaced by x, by y and by z.
    """
    bad = 0
    for _dof, terms in eqs:
        for k in range(3):
            if abs(sum(float(c) * coords[n][k] for n, c in terms.items())) > tol:
                bad += 1
                break
    return bad


class RowSpace:
    """Exact row space of sparse equations (Gaussian elimination on fractions)."""

    def __init__(self):
        self.pivots = {}  # pivot column -> row (dict), normalised so row[pivot] == 1

    def reduce(self, row):
        row = dict(row)
        while row:
            col = max(row)
            piv = self.pivots.get(col)
            if piv is None:
                return row
            f = row[col]
            for c, v in piv.items():
                nv = row.get(c, 0) - f * v
                if nv:
                    row[c] = nv
                else:
                    row.pop(c, None)
        return row

    def add(self, row):
        """Add a row; return True if it was independent of the rows already held."""
        row = self.reduce(row)
        if not row:
            return False
        col = max(row)
        f = row[col]
        self.pivots[col] = {c: v / f for c, v in row.items()}
        return True

    @property
    def rank(self):
        return len(self.pivots)
