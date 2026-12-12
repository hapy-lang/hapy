"""Tests for the code executor."""
import sys
import unittest
from hapy.exector import run, run2


class TestRun(unittest.TestCase):
    def setUp(self):
        # run() resets sys.stdout/stderr to the interpreter's originals,
        # so put back whatever the test runner had installed afterwards.
        self._out, self._err = sys.stdout, sys.stderr
        self.addCleanup(self._restore)

    def _restore(self):
        sys.stdout, sys.stderr = self._out, self._err

    def test_restores_standard_streams(self):
        run("print('x')", return_output=True)
        self.assertIs(sys.stdout, sys.__stdout__)
        self.assertIs(sys.stderr, sys.__stderr__)

    def test_captures_stdout(self):
        self.assertEqual(run("print('hi')", return_output=True), ("", "hi\n"))

    def test_captures_error_traceback(self):
        err, out = run("1/0", return_output=True)
        self.assertIn("ZeroDivisionError", err)
        self.assertEqual(out, "")

    def test_cloud_mode_has_sys(self):
        err, out = run("print(sys.__name__)", return_output=True, cloud=True)
        self.assertEqual((err, out), ("", "sys\n"))

    def test_cloud_mode_isolated_globals(self):
        run("leaked_var = 1", return_output=True, cloud=True)
        err, _ = run("print(leaked_var)", return_output=True, cloud=True)
        self.assertIn("NameError", err)

    def test_not_returning_output_prints(self):
        from unittest import mock
        with mock.patch("builtins.print") as p:
            self.assertIsNone(run("x = 1"))
        printed = " ".join(str(c.args[0]) for c in p.call_args_list)
        self.assertIn("output:", printed)

    def test_not_returning_output_prints_errors(self):
        from unittest import mock
        with mock.patch("builtins.print") as p:
            run("1/0")
        printed = " ".join(str(c.args[0]) for c in p.call_args_list)
        self.assertIn("ZeroDivisionError", printed)

    def test_run2_executes(self):
        import io
        from contextlib import redirect_stdout
        buf = io.StringIO()
        with redirect_stdout(buf):
            run2("print('from run2')")
        self.assertIn("from run2", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
