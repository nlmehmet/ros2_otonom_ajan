import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class NotebookStructureTests(unittest.TestCase):
    def setUp(self):
        self.notebook = json.loads((ROOT / "ros2_otonom_ajan.ipynb").read_text(encoding="utf-8"))

    def test_notebook_structure(self):
        self.assertEqual(self.notebook["nbformat"], 4)
        self.assertEqual(self.notebook["metadata"]["kernelspec"]["name"], "python3")
        for cell in self.notebook["cells"]:
            self.assertIn(cell["cell_type"], ("code", "markdown", "raw"))
            self.assertIsInstance(cell["source"], (list, str))

    def test_role_profiles_and_secret_reference(self):
        sources = "\n".join("".join(c["source"]) for c in self.notebook["cells"] if c["cell_type"] == "code")
        for role in ("ros2-navigation-specialist.md", "inventor-cad-automation-specialist.md",
                     "tkinter-ui-specialist.md"):
            self.assertIn(role, sources)
        self.assertIn("userdata.get('GEMINI_API_KEY')", sources)

    def test_saved_outputs_are_not_runtime_acceptance(self):
        code = [c for c in self.notebook["cells"] if c["cell_type"] == "code"]
        self.assertTrue(code)
        for cell in code:
            self.assertIsInstance(cell.get("outputs"), list)


if __name__ == "__main__":
    unittest.main()
