"""Train/evaluate the small demonstration classifier without import-time side effects."""
from __future__ import annotations
import argparse
import csv
from pathlib import Path
import joblib
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from feature_extraction import extract_features


def load_dataset(path: str | Path):
    rows = []
    with Path(path).open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        if not {"url", "label"}.issubset(reader.fieldnames or []):
            raise ValueError("Dataset CSV must contain url,label columns")
        for line, row in enumerate(reader, 2):
            url = (row.get("url") or "").strip()
            try:
                label = int(row["label"])
            except (TypeError, ValueError) as exc:
                raise ValueError(f"Invalid label on CSV line {line}") from exc
            if label not in (0, 1):
                raise ValueError(f"Label on CSV line {line} must be 0 or 1")
            rows.append((extract_features(url), label))
    if len(rows) < 4 or {label for _, label in rows} != {0, 1}:
        raise ValueError("Need at least four valid rows containing both labels")
    return rows


def train_model(dataset_path: str | Path, model_path: str | Path, random_state: int = 42):
    rows = load_dataset(dataset_path)
    features = [row[0] for row in rows]
    labels = [row[1] for row in rows]
    counts = {label: labels.count(label) for label in (0, 1)}
    stratify = labels if min(counts.values()) >= 2 else None
    x_train, x_test, y_train, y_test = train_test_split(
        features, labels, test_size=0.25, random_state=random_state, stratify=stratify
    )
    classifier = LogisticRegression(max_iter=1000, random_state=random_state)
    classifier.fit(x_train, y_train)
    predictions = classifier.predict(x_test)
    output = Path(model_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(classifier, output)
    return {"rows": len(rows), "train_rows": len(x_train), "test_rows": len(x_test),
            "accuracy": float(accuracy_score(y_test, predictions)),
            "classification_report": classification_report(y_test, predictions, zero_division=0, output_dict=True),
            "model_path": str(output)}


def load_model(path: str | Path):
    model_path = Path(path)
    if not model_path.is_file():
        raise FileNotFoundError(f"Model is missing: {model_path}. Train it with `python model.py` first.")
    return joblib.load(model_path)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Train a lexical phishing-URL demo model")
    parser.add_argument("--dataset", type=Path, default=Path(__file__).with_name("dataset.csv"))
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("model.joblib"))
    args = parser.parse_args(argv)
    print(__import__("json").dumps(train_model(args.dataset, args.output), indent=2))


if __name__ == "__main__":
    main()
