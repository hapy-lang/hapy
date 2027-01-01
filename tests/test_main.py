import io
import unittest
from contextlib import redirect_stdout
from hapy import main


class TestMain(unittest.TestCase):
    def test_do_transpiles_and_runs(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            main.do("#! lang=eng\nprint('hello main');")
        self.assertIn("hello main", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
