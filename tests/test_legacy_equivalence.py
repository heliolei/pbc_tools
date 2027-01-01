"""Check that the package imposes the same constraints as the original script.

`legacy/generate_pbc.py` is the flat script this package was rewritten from.
Both are run on the 100-grain example mesh. The two outputs are not the same
text (node-set labels differ, and a few edge equations are written between a
different but equivalent pair of edges), so the comparison is made on what the
equations mean: for each degree of freedom, the two sets must span the same
row space, that is, constrain the model in exactly the same way.

Run from the repository root:
    python3 -m unittest tests.test_legacy_equivalence -v
"""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from pbc_tools import PBCConfig, run_pbc_pipeline  # noqa: E402
from _pbc_check import RowSpace, read_equations  # noqa: E402

MESH = PROJECT_ROOT / "examples" / "test_inp_by_knpy" / "rve_gr100_vox40.inp"
LEGACY = PROJECT_ROOT / "legacy" / "generate_pbc.py"


class TestLegacyEquivalence(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        root = Path(cls.tmp.name)
        # The legacy script reads ../input/rve_gr100_vox40.inp and writes to ../output/.
        for d in ("input", "output", "run", "new"):
            (root / d).mkdir()
        shutil.copy(MESH, root / "input" / MESH.name)
        subprocess.run([sys.executable, str(LEGACY)], cwd=root / "run", check=True,
                       stdout=subprocess.DEVNULL)
        run_pbc_pipeline(PBCConfig(inp_path=str(MESH), output_dir=str(root / "new")))
        cls.legacy = read_equations(root / "output" / "pbc_equations.txt")
        cls.new = read_equations(root / "new" / "pbc_equations.txt")

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_same_number_of_equations(self):
        self.assertEqual(len(self.new), len(self.legacy))

    def test_same_constraint_space(self):
        for dof in (1, 2, 3):
            legacy_rows = [t for d, t in self.legacy if d == dof]
            new_rows = [t for d, t in self.new if d == dof]
            legacy_space, new_space = RowSpace(), RowSpace()
            for r in legacy_rows:
                legacy_space.add(r)
            for r in new_rows:
                new_space.add(r)
            self.assertEqual(new_space.rank, legacy_space.rank, f"dof {dof}: rank differs")
            outside = sum(1 for r in new_rows if legacy_space.reduce(r))
            self.assertEqual(outside, 0, f"dof {dof}: equations outside the legacy constraint space")


if __name__ == "__main__":
    unittest.main()
