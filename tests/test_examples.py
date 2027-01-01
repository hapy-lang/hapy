"""Run the example programs in hapy/examples and check their output."""
import os
import unittest
from hapy.transpiler import transpile
from hapy.exector import run

EXAMPLES = os.path.join(os.path.dirname(__file__), "..", "hapy", "examples")


def run_example(name):
    with open(os.path.join(EXAMPLES, name + ".hapy")) as f:
        return run(transpile(f.read()), return_output=True)


class TestExamples(unittest.TestCase):
    def test_fizzbuzz(self):
        err, out = run_example("fizzbuzz")
        self.assertEqual(err, "")
        lines = out.split()
        self.assertEqual(len(lines), 15)
        self.assertEqual(lines[2], "Fizz")
        self.assertEqual(lines[4], "Buzz")
        self.assertEqual(lines[14], "FizzBuzz")

    def test_fibonacci_recursion(self):
        self.assertEqual(run_example("fibonacci"),
                         ("", "0\n1\n1\n2\n3\n5\n8\n13\n21\n34\n"))

    def test_factorial(self):
        self.assertEqual(run_example("factorial"), ("", "120\n3628800\n"))

    def test_bank_account_class(self):
        self.assertEqual(run_example("bank_account"),
                         ("", "150\ninsufficient funds\n120\n"))

    def test_hausa_program(self):
        self.assertEqual(run_example("lissafi"), ("", "10\n4\n"))


if __name__ == "__main__":
    unittest.main()
