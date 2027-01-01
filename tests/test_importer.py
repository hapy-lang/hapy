"""Tests for the module importer."""
import os
import sys
import tempfile
import unittest
from hapy import importer


class TestImporter(unittest.TestCase):
    def setUp(self):
        self.cwd = os.getcwd()
        self.tmp = tempfile.TemporaryDirectory()
        os.chdir(self.tmp.name)

    def tearDown(self):
        os.chdir(self.cwd)
        self.tmp.cleanup()
        for m in ("test", "popo", "cocoa", "mymod"):
            sys.modules.pop(m, None)

    def _write(self, name, content=""):
        with open(name, "w") as f:
            f.write(content)

    def test_all_local_modules_strips_exact_suffix(self):
        self._write("cocoa.hapy")
        self._write("other.txt")
        self.assertEqual(importer.all_local_modules(), ["cocoa"])

    def test_is_local_module(self):
        self._write("mymod.hapy")
        self.assertTrue(importer.is_local_module("mymod"))
        self.assertFalse(importer.is_local_module("nope"))

    def test_get_builtin_module(self):
        status, kind, result = importer.get("test")
        self.assertTrue(status)
        self.assertEqual(kind, 1)
        self.assertIn('sys.modules["test"]', result)
        self.assertEqual(sys.modules["test"].module_name, "TestModule")

    def test_get_local_module(self):
        self._write("mymod.hapy", "#! lang=eng\nx = 5;")
        status, kind, result = importer.get("mymod")
        self.assertEqual((status, kind), (True, 2))
        self.assertEqual(sys.modules["mymod"].x, 5)

    def test_get_python_module(self):
        self.assertEqual(importer.get("py_os"), (True, 3, "os"))

    def test_python_prefix_is_stripped_exactly(self):
        """regression test: lstrip("py_") turned py_pygame into game"""
        self.assertEqual(importer.get("py_pygame"), (True, 3, "pygame"))

    def test_get_unknown(self):
        self.assertEqual(importer.get("zzz"), (False, 4, None))

    def test_local_module_vanishes(self):
        self._write("mymod.hapy")
        orig = importer.is_local_module
        importer.is_local_module = lambda n: True
        try:
            self.assertEqual(importer.get("ghost"), (False, 4, None))
        finally:
            importer.is_local_module = orig

    def test_make_module(self):
        out = importer.make_module("y = 3", "mymod")
        self.assertIn('mymod = sys.modules["mymod"]', out)
        self.assertEqual(sys.modules["mymod"].y, 3)


if __name__ == "__main__":
    unittest.main()
