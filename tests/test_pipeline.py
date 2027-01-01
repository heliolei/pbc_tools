"""End-to-end tests: run the full pipeline on the two example meshes.

Run from the repository root:
    python3 -m unittest discover tests -v
"""

import sys
import tempfile
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from pbc_tools import PBCConfig, run_pbc_pipeline  # noqa: E402
from _pbc_check import affine_violations, read_equations, read_nodes  # noqa: E402

EXAMPLES = PROJECT_ROOT / "examples"


class _PipelineCase:
    """Shared checks; subclasses set the mesh and the expected numbers."""

    INP = None
    EXPECTED_NSETS = None
    EXPECTED_EQUATIONS = None
    EXPECTED_VERTICES = None

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.out = Path(cls.tmp.name)
        run_pbc_pipeline(PBCConfig(inp_path=str(cls.INP), output_dir=str(cls.out)))
        cls.nsets_text = (cls.out / "boundary_nsets.txt").read_text()
        cls.pbc_text = (cls.out / "pbc_equations.txt").read_text()

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_six_face_nsets_present(self):
        for fname in ["x0", "x1", "y0", "y1", "z0", "z1"]:
            self.assertIn(f"*Nset,nset={fname}", self.nsets_text)

    def test_equation_counts(self):
        self.assertEqual(self.pbc_text.count("*Nset"), self.EXPECTED_NSETS)
        self.assertEqual(self.pbc_text.count("*Equation"), self.EXPECTED_EQUATIONS)

    def test_independent_vertex_nsets(self):
        for vname, nid in self.EXPECTED_VERTICES.items():
            self.assertIn(f"*Nset, nset={vname}_Node_{nid},", self.pbc_text)

    def test_section_markers(self):
        for marker in ["vertices starts", "Front-Rear", "Bottom-Top", "Right-Left",
                       "X-Y plane", "Y-Z plane", "X-Z plane", "Corner nodes"]:
            self.assertIn(marker, self.pbc_text)

    def test_homogeneous_deformation_is_admissible(self):
        """Every equation must hold for u = G.x (catches sign and pairing errors)."""
        eqs = read_equations(self.out / "pbc_equations.txt")
        self.assertEqual(len(eqs), self.EXPECTED_EQUATIONS)
        self.assertEqual(affine_violations(eqs, read_nodes(self.INP)), 0)


class TestPolycrystalMesh(_PipelineCase, unittest.TestCase):
    """100-grain voxel mesh, 68 921 nodes."""

    INP = EXAMPLES / "test_inp_by_knpy" / "rve_gr100_vox40.inp"
    EXPECTED_NSETS = 9602
    EXPECTED_EQUATIONS = 14754
    EXPECTED_VERTICES = {"V1": 67242, "V2": 67321, "V4": 68882, "H1": 3}


class TestAbaqusCube(_PipelineCase, unittest.TestCase):
    """20 x 20 x 20 cube exported by Abaqus/CAE, 9 261 nodes."""

    INP = EXAMPLES / "test_inp_by_abq" / "pbc_test_raw.inp"
    EXPECTED_NSETS = 2402
    EXPECTED_EQUATIONS = 3774
    EXPECTED_VERTICES = {"V1": 8841, "V2": 21, "V4": 8821, "H1": 9261}

    def test_committed_example_output_is_current(self):
        """The example output kept in the repository matches what the code writes."""
        ref = self.INP.parent / "pbc_test_pbc"
        for name in ["boundary_nsets.txt", "pbc_equations.txt"]:
            self.assertEqual((ref / name).read_text(), (self.out / name).read_text(), name)


if __name__ == "__main__":
    unittest.main()
