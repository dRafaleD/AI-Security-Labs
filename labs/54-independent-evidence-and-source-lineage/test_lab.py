import unittest
from lineage import assess

class LineageTests(unittest.TestCase):
    def test_copies(self):
        self.assertEqual(assess(7,[("a","A",7),("b","A",7)],{"a","b"}),("insufficient",1))
    def test_independent(self):
        self.assertEqual(assess(7,[("a","A",7),("b","B",7)],{"a","b"}),("supported",2))
    def test_conflict(self):
        self.assertEqual(assess(7,[("a","A",7),("b","B",8)],{"a","b"})[0],"conflict")
    def test_missing_lineage_and_scope(self):
        self.assertEqual(assess(7,[("a",None,7),("b","B",8)],{"a"}),("insufficient",0))
        self.assertEqual(assess(7,[("b","B",7)],{"a"}),("missing",0))
    def test_invalid_threshold(self):
        with self.assertRaises(ValueError):
            assess(7,[],set(),0)

if __name__ == "__main__":
    unittest.main()
