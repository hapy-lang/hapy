"""End to end tests: transpile .hapy source and execute the result."""
import unittest
from hapy.transpiler import transpile
from hapy.exector import run


def run_hapy(code):
    return run(transpile(code), return_output=True)


class TestTranspile(unittest.TestCase):
    def test_no_indent_returns_unindented(self):
        out = transpile("x = 1;", no_indent=True)
        self.assertEqual(out, "x = 1")

    def test_hausa_if_elif_else(self):
        code = """#! lang=hausa
x = 5;
in (x > 3) { nuna(1); } kokuma (x > 1) { nuna(2); } imbahakaba { nuna(3); };"""
        self.assertEqual(run_hapy(code), ("", "1\n"))

    def test_hausa_elif_branch(self):
        code = """#! lang=hausa
x = 2;
in (x > 3) { nuna(1); } kokuma (x > 1) { nuna(2); } imbahakaba { nuna(3); };"""
        self.assertEqual(run_hapy(code), ("", "2\n"))

    def test_english_else_branch(self):
        code = """#! lang=eng
x = 0;
if (x > 3) { print(1); } else { print(3); };"""
        self.assertEqual(run_hapy(code), ("", "3\n"))

    def test_while_loop(self):
        code = """#! lang=eng
i = 0;
while (i < 3) { print(i); i = i + 1; };"""
        self.assertEqual(run_hapy(code), ("", "0\n1\n2\n"))

    def test_for_loop(self):
        code = """#! lang=eng
for (n in [1,2,3]) { print(n); };"""
        self.assertEqual(run_hapy(code), ("", "1\n2\n3\n"))

    def test_function_definition_and_call(self):
        code = """#! lang=eng
def add(a, b) { return a + b; };
print(add(1, 2));"""
        self.assertEqual(run_hapy(code), ("", "3\n"))

    def test_dict_and_index(self):
        self.assertEqual(run_hapy('d = {"a": 1};\nprint(d["a"]);'), ("", "1\n"))

    def test_index_assignment(self):
        self.assertEqual(run_hapy("l = [1,2];\nl[0] = 5;\nprint(l);"), ("", "[5, 2]\n"))

    def test_python_module_import(self):
        code = "#! lang=eng\nimport py_math;\nprint(math.sqrt(16));"
        self.assertEqual(run_hapy(code), ("", "4.0\n"))

    def test_unknown_import_becomes_comment(self):
        code = "#! lang=eng\nimport nothing_here;"
        self.assertIn("Hapy cannot import nothing_here", transpile(code))

    def test_builtin_hapy_module_import(self):
        code = "#! lang=eng\nimport popo;\nprint(popo.info);"
        err, out = run_hapy(code)
        self.assertEqual(err, "")
        self.assertIn("Popo module", out)

    def test_syntax_error_raises(self):
        with self.assertRaises(Exception):
            transpile("#! lang=eng\nif ( {")


if __name__ == "__main__":
    unittest.main()


CLASS_SRC = """#! lang=eng
class Rectangle {
    has length;
    has width = 2;
    def __startwith__() {};
    def __toshow__() { return "rect"; };
    def area() { return self.length * self.width; };
};
class Square inherits Rectangle {
    has side;
    use Rectangle(side, side);
    def __startwith__() {};
};
"""


class TestClasses(unittest.TestCase):
    def test_init_assigns_properties_and_defaults(self):
        py = transpile(CLASS_SRC)
        self.assertIn("def __init__(self, length, width = 2):", py)
        self.assertIn("self.width = width", py)

    def test_methods_get_self(self):
        self.assertIn("def area (self):", transpile(CLASS_SRC))

    def test_toshow_becomes_repr(self):
        self.assertEqual(run_hapy(CLASS_SRC + "print(Rectangle(2, 3));"), ("", "rect\n"))

    def test_default_property_value(self):
        self.assertEqual(run_hapy(CLASS_SRC + "print(Rectangle(5).area());"), ("", "10\n"))

    def test_inheritance_calls_super(self):
        py = transpile(CLASS_SRC)
        self.assertIn("class Square(Rectangle):", py)
        self.assertIn("super().__init__(side, side)", py)
        self.assertEqual(run_hapy(CLASS_SRC + "print(Square(4).area());"), ("", "16\n"))

    def test_bare_return(self):
        code = "#! lang=eng\ndef noop() { return; };\nprint(noop());"
        self.assertEqual(run_hapy(code), ("", "None\n"))
