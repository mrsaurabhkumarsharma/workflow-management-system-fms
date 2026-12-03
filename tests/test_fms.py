import sys, pathlib, unittest
root = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from fms import Workflow

class FmsTest(unittest.TestCase):
    def setUp(self):
        self.wf = Workflow.load(root / "data" / "workflow.json")
    def test_advance(self):
        self.assertEqual(self.wf.advance("ORD-002"), "Order")
    def test_no_skipping(self):
        with self.assertRaises(ValueError):
            self.wf.move_to("ORD-002", "Dispatch")

if __name__ == "__main__":
    unittest.main()
