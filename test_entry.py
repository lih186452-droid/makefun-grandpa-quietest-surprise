"""Exercise the contest entry point from an unrelated directory."""

import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class EntryTest(unittest.TestCase):
    def test_delivery(self):
        root = Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory() as work:
            output = Path(work) / "output"
            result = subprocess.run(
                [sys.executable, "-P", "-s", str(root / "main.py")],
                cwd=work,
                env={**os.environ, "MAKEFUN_OUTPUT_DIR": str(output)},
                capture_output=True,
                check=True,
            )
            self.assertEqual(result.stdout, b"")
            entry = output / "entry.png"
            self.assertTrue(entry.is_file())
            self.assertEqual(list(output.iterdir()), [entry])
            data = entry.read_bytes()
            self.assertEqual(data, (root / "artwork.jpg").read_bytes())
            self.assertTrue(data.startswith(b"\xff\xd8\xff"))
            self.assertTrue(data.endswith(b"\xff\xd9"))
            self.assertLess(len(data), 1024 * 1024)


if __name__ == "__main__":
    unittest.main()
