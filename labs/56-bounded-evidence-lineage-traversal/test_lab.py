import unittest
from lab import audit_lineage

class Tests(unittest.TestCase):
    def test_shared(self):
        self.assertEqual(audit_lineage({"a":[],"b":["a"],"c":["a","b"]},"c",3),("ok",["a"]))
    def test_budget(self):
        self.assertEqual(audit_lineage({"a":["b"],"b":[]},"a",1),("budget_exceeded",[]))
    def test_cycle(self):
        self.assertEqual(audit_lineage({"a":["b"],"b":["a"]},"a",2),("cycle",[]))
    def test_missing(self):
        self.assertEqual(audit_lineage({"a":["b"]},"a",2),("missing",[]))
    def test_deep(self):
        graph={str(i):[str(i+1)] for i in range(1200)}
        graph["1200"]=[]
        self.assertEqual(audit_lineage(graph,"0",1201),("ok",["1200"]))
    def test_bad_budget(self):
        with self.assertRaises(ValueError):
            audit_lineage({}, "a", True)

if __name__ == "__main__":
    unittest.main()
