"""Check dataset discovery without downloads or GPU packages."""

import importlib.util
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location(
    'train', Path(__file__).resolve().parents[1] / 'kaggle/train.py'
)
train = importlib.util.module_from_spec(spec)
spec.loader.exec_module(train)


class DatasetTest(unittest.TestCase):
    def test_nested_mount_and_missing_labels(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            dataset = root / 'datasets/ultralytics/coco128/coco128'
            images = dataset / 'images/train2017'
            labels = dataset / 'labels/train2017'
            images.mkdir(parents=True)
            labels.mkdir(parents=True)
            (images / 'example.jpg').touch()
            with self.assertRaises(RuntimeError):
                train.find_dataset(root)
            (labels / 'example.txt').touch()
            self.assertEqual(train.find_dataset(root), dataset)

    def test_missing_dataset(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaisesRegex(RuntimeError, 'found 0'):
                train.find_dataset(Path(directory))


if __name__ == '__main__':
    unittest.main()
