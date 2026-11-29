"""Run a short version of the timeout experiment without waiting 25 minutes."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class TrainingTest(unittest.TestCase):
    def test_short_run_writes_completed_artifacts(self):
        script = Path(__file__).resolve().parents[1] / 'kaggle' / 'train.py'
        with tempfile.TemporaryDirectory() as directory:
            subprocess.run(
                [sys.executable, str(script), '--minutes', '0.001'],
                cwd=directory, check=True, timeout=120,
            )
            output = Path(directory) / 'outputs'
            metrics = json.loads((output / 'metrics.json').read_text())
            self.assertTrue(metrics['completed'])
            self.assertGreaterEqual(metrics['elapsed_seconds'], 0.06)
            self.assertGreaterEqual(metrics['training_rounds'], 1)
            self.assertGreaterEqual(metrics['accuracy'], 0.8)
            self.assertGreater((output / 'model.joblib').stat().st_size, 0)


if __name__ == '__main__':
    unittest.main()
