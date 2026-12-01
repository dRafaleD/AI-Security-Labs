from lab import roots
import unittest
class Tests(unittest.TestCase):
    def test_shared(self):
        self.assertEqual(roots({"a":[],"b":["a"],"c":["a","b"]},"c"),{"a"})
    def test_independent(self):
        self.assertEqual(roots({"a":[],"b":[],"c":["a","b"]},"c"),{"a","b"})
    def test_cycle(self):
        self.assertIsNone(roots({"a":["b"],"b":["a"]},"a"))
    def test_missing(self):
        self.assertIsNone(roots({"a":["x"]},"a"))

if __name__ == '__main__':
    unittest.main()
