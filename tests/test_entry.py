import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAIN_PY = ROOT / "main.py"
EXPECTED_LINE = "One star: the chicken was dry, the smoke was the only thing with any depth, and the chef kept waving a towel at me like I was the problem."


class TestEntryWriter(unittest.TestCase):
    def setUp(self):
        self._temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self._temp_dir.cleanup)
        self.output_dir = Path(self._temp_dir.name) / "output"
        self.entry_path = self.output_dir / "entry.txt"

    def run_main(self, *args):
        run_env = os.environ.copy()
        run_env["MAKEFUN_OUTPUT_DIR"] = str(self.output_dir)
        return subprocess.run(
            [sys.executable, str(MAIN_PY), *args],
            cwd=str(ROOT),
            env=run_env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )

    def read_entry(self):
        with open(self.entry_path, encoding="utf-8", newline="") as file:
            return file.read()

    def assert_exact_entry(self):
        expected = EXPECTED_LINE + "\n"
        self.assertEqual(self.read_entry(), expected)
        self.assertEqual(self.entry_path.read_bytes(), expected.encode("utf-8"))

    def test_writes_exact_line_with_single_trailing_newline(self):
        result = self.run_main()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "")
        self.assert_exact_entry()

    def test_line_is_at_most_160_characters(self):
        self.assertLessEqual(len(EXPECTED_LINE), 160)
        result = self.run_main()
        self.assertEqual(result.returncode, 0, result.stderr)
        written_line = self.read_entry().rstrip("\n")
        self.assertLessEqual(len(written_line), 160)

    def test_second_run_overwrites_file_cleanly(self):
        first = self.run_main()
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assert_exact_entry()

        with open(self.entry_path, "a", encoding="utf-8", newline="\n") as file:
            file.write("stale leftover content\n")

        second = self.run_main()
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assert_exact_entry()
        self.assertEqual(self.read_entry().count("\n"), 1)

    def test_output_dir_argument_overrides_environment(self):
        env_dir = Path(self._temp_dir.name) / "from-env"
        argument_dir = Path(self._temp_dir.name) / "from-argument"
        run_env = os.environ.copy()
        run_env["MAKEFUN_OUTPUT_DIR"] = str(env_dir)
        result = subprocess.run(
            [sys.executable, str(MAIN_PY), "--output-dir", str(argument_dir)],
            cwd=str(ROOT),
            env=run_env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        with open(argument_dir / "entry.txt", encoding="utf-8", newline="") as file:
            self.assertEqual(file.read(), EXPECTED_LINE + "\n")
        self.assertFalse((env_dir / "entry.txt").exists())


if __name__ == "__main__":
    unittest.main()
