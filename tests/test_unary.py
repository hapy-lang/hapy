"""Tests for the prefix operators: negative values and 'not'."""
import unittest
from hapy.transpiler import transpile
from hapy.exector import run


class TestUnary(unittest.TestCase):
    def check(self, expression, setup=""):
        """the Hapy expression must give the same value as in Python"""
        scope = {}
        exec(setup, scope)
        want = "%s\n" % (eval(expression, scope),)
        code = "#! lang=eng\n%sprint(%s);" % (setup, expression)
        self.assertEqual(run(transpile(code), return_output=True), ("", want), expression)

    def test_negative_values(self):
        for e in ("-5", "-2.5", "- 5", "--5", "-(1 + 2)", "[-1, 2]", "abs(-3)",
                  "max(1, -2)", '{"a":-1}', "[1,2,3][-1]"):
            self.check(e)

    def test_minus_precedence(self):
        for e in ("3 - -2", "3--2", "3*-2", "-2 * 3 + 1", "-2 + 5", "-2 ** 2",
                  "2 ** -1", "2 * 3 ** 2", "1 > -1", "1==-1", "10 - 3 - 2"):
            self.check(e)

    def test_not_precedence(self):
        for e in ("not True", "not 1 > 2", "not (1 > 2) and 3 > 2",
                  "not 1 == 1 or True", "True and not False", "not not 1",
                  "not 5 in [1, 2]"):
            self.check(e)

    def test_operand_keeps_calls_and_access(self):
        self.check("-x.real", "x = 4;\n")
        self.check("-x[0]", "x = [7];\n")
        self.check("not x.isdigit()", 'x = "a";\n')

    def test_assignment_without_spaces(self):
        code = "#! lang=eng\nx=-5;\nprint(x);"
        self.assertEqual(run(transpile(code), return_output=True), ("", "-5\n"))

    def test_class_default_and_return(self):
        code = """#! lang=eng
class P { has x = -3; def __startwith__() {}; def flip() { return -self.x; }; };
p = P();
print(p.x);
print(p.flip());"""
        self.assertEqual(run(transpile(code), return_output=True), ("", "-3\n3\n"))

    def test_bad_operators_still_fail(self):
        for bad in ("x -= 1;", "x = -;", "x = not;", "x => 1;"):
            with self.assertRaises(Exception):
                transpile("#! lang=eng\nx = 1;\n" + bad)


if __name__ == "__main__":
    unittest.main()
