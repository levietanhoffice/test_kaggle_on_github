"""Small CPU training demo that also runs locally."""

import argparse
import json
import math
import time
from pathlib import Path

import joblib
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--minutes', type=float, default=25)
    args = parser.parse_args()
    if not math.isfinite(args.minutes) or not 0 < args.minutes <= 30:
        parser.error('--minutes must be greater than 0 and at most 30')
    features, labels = load_iris(return_X_y=True)
    x_train, x_test, y_train, y_test = train_test_split(
        features, labels, test_size=0.2, random_state=42, stratify=labels
    )
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    started = time.monotonic()
    next_log = 0
    rounds = 0
    print(f'Starting CPU training for {args.minutes} minutes', flush=True)
    while True:
        model.fit(x_train, y_train)
        rounds += 1
        elapsed = time.monotonic() - started
        if elapsed >= next_log:
            print(f'Elapsed: {elapsed / 60:.1f} min; training rounds: {rounds}', flush=True)
            next_log = elapsed + 60
        if elapsed >= args.minutes * 60:
            break
    metrics = {
        "accuracy": accuracy_score(y_test, model.predict(x_test)),
        "train_samples": len(y_train),
        "test_samples": len(y_test),
        "requested_minutes": args.minutes,
        "elapsed_seconds": time.monotonic() - started,
        "training_rounds": rounds,
        "completed": True,
    }
    output = Path("/kaggle/working") if Path("/kaggle/working").exists() else Path("outputs")
    output.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, output / "model.joblib")
    (output / "metrics.json").write_text(json.dumps(metrics, indent=2))
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
