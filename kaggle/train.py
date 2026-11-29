"""Train YOLOv8n for one epoch on the attached Kaggle COCO128 dataset."""

import json
from pathlib import Path
import subprocess
import sys
import time


def find_dataset(input_root):
    candidates = [
        path.parent.parent
        for path in input_root.rglob('images/train2017')
        if path.is_dir() and any(path.glob('*.jpg'))
        and any((path.parent.parent / 'labels/train2017').glob('*.txt'))
    ]
    if len(candidates) != 1:
        raise RuntimeError(
            f'Expected one extracted COCO128 dataset with images and YOLO labels '
            f'under {input_root}, found {len(candidates)}. '
            'Attach https://www.kaggle.com/datasets/ultralytics/coco128'
        )
    return candidates[0]


def main():
    started = time.monotonic()
    dataset = find_dataset(Path('/kaggle/input'))
    # Install on Kaggle, not on the GitHub runner.
    subprocess.run(
        [sys.executable, '-m', 'pip', 'install', 'ultralytics>=8.3,<9'], check=True
    )
    import torch
    import yaml
    from ultralytics import YOLO
    from ultralytics.utils import ROOT

    if not torch.cuda.is_available():
        raise RuntimeError('GPU unavailable. Enable Kaggle GPU and check account access/quota.')

    output = Path('/kaggle/working')
    config = yaml.safe_load((ROOT / 'cfg/datasets/coco128.yaml').read_text())
    config['path'] = str(dataset)
    config.pop('download', None)
    data_yaml = output / 'data.yaml'
    data_yaml.write_text(yaml.safe_dump(config))
    print(f'Dataset: {dataset}; GPU: {torch.cuda.get_device_name(0)}', flush=True)

    model = YOLO('yolov8n.pt')
    model.train(
        data=str(data_yaml), epochs=1, imgsz=640, batch=8, device=0,
        workers=2, project=str(output / 'runs'), name='yolov8n-coco128',
        exist_ok=True, seed=42, save=True, plots=True,
    )
    save_dir = Path(model.trainer.save_dir)
    best = save_dir / 'weights/best.pt'
    if not best.is_file():
        raise RuntimeError(f'Training did not produce {best}')
    metrics = {
        'completed': True,
        'model': 'yolov8n.pt',
        'dataset': 'ultralytics/coco128',
        'epochs': 1,
        'elapsed_seconds': time.monotonic() - started,
        'gpu': torch.cuda.get_device_name(0),
        'best_weights': str(best),
        'results_csv': str(save_dir / 'results.csv'),
    }
    (output / 'metrics.json').write_text(json.dumps(metrics, indent=2))
    print(json.dumps(metrics, indent=2), flush=True)


if __name__ == '__main__':
    main()
