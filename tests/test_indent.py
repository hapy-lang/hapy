"""Tests for the brace -> indentation converter."""
import unittest
from hapy.indent import indent


class TestIndent(unittest.TestCase):
    def test_simple_block(self):
        self.assertEqual(indent("if (x) {\nprint(1)\n}"), "if (x):\n    print(1)\n\n")

    def test_nested_blocks(self):
        out = indent("if (a) {\nif (b) {\nx\n}\n}")
        self.assertIn("if (a):\n    if (b):\n        x\n", out)

    def test_else_if_becomes_elif(self):
        out = indent("if (a) {\nx\n} else if (b) {\ny\n}")
        self.assertIn("elif (b):", out)
        self.assertNotIn("else if", out)

    def test_trailing_semicolons_removed(self):
        self.assertEqual(indent("x = 1;\ny = 2;\n"), "x = 1\ny = 2\n\n")

    def test_dictionary_markers(self):
        self.assertIn('d = {"a": 1}', indent('d = <<<|"a": 1|>>>'))

    def test_comment_preserved(self):
        self.assertIn("# note", indent("x = 1 # note"))

    def test_hash_in_string_not_treated_as_comment(self):
        out = indent('print("a # b")')
        self.assertIn('print("a # b")', out)

    def test_empty_lines_keep_indent_level(self):
        out = indent("if (a) {\n\nx\n}")
        self.assertEqual(out.split("\n")[1], "    ")

    def test_empty_input(self):
        self.assertEqual(indent(""), "\n")


if __name__ == "__main__":
    unittest.main()
