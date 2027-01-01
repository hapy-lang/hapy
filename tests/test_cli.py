"""Tests for the command-line tool, run the way a user runs it."""
import os
import subprocess
import sys
import tempfile
import unittest

from hapy import __version__

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def hapy(*args, cwd=ROOT):
    env = {**os.environ, "PYTHONPATH": ROOT, "PYTHONIOENCODING": "utf-8"}
    return subprocess.run(
        [sys.executable, "-c", "from scripts.hapy_cli import cli; cli()", *args],
        cwd=cwd, env=env, capture_output=True, encoding="utf-8")


try:
    import click  # noqa: F401
    import click_default_group  # noqa: F401
    HAS_CLICK = True
except ImportError:
    HAS_CLICK = False


@unittest.skipUnless(HAS_CLICK, "needs the packages in requirements.txt")
class TestCli(unittest.TestCase):
    def test_version(self):
        result = hapy("--version")
        self.assertEqual(result.stdout.strip(), "Hapy " + __version__, result.stderr)

    def test_file_with_hausa_letters_and_a_local_module(self):
        with tempfile.TemporaryDirectory() as folder:
            files = {"gaisuwa.hapy": '#! lang=hausa\nkalma = "ƙarfe";\n',
                     "main.hapy": '#! lang=hausa\nkaro gaisuwa;\nnuna(gaisuwa.kalma, "ɗaya");\n'}
            for name, code in files.items():
                with open(os.path.join(folder, name), "w", encoding="utf-8") as file:
                    file.write(code)
            result = hapy(os.path.join(folder, "main.hapy"), "--save")
            self.assertIn("ƙarfe ɗaya", result.stdout, result.stderr)
            with open(os.path.join(folder, "main.ha.py"), encoding="utf-8") as file:
                self.assertIn("gaisuwa.kalma", file.read())


if __name__ == "__main__":
    unittest.main()
