"""Fit and evaluate isolated PSL recognition using the verified first archive."""
import csv
import io
import json
from pathlib import Path
from time import perf_counter
from zipfile import ZipFile

import numpy as np

from .classifier import Classifier, certainty, distances, rank
from .features import SHAPE, describe

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw"
ARTIFACTS = ROOT / "model/artifacts"
ARCHIVE = "PakistanSignLanguageDataset.zip"
DESKTOP, MOBILE = "MP_Data", "MP_Data_mobile"
SEED = 20261126
DISPLAY = {"assalam-o-alaikum": "Assalam-o-alaikum", "atm": "ATM", "excuseme": "excuse me",
           "goodbye": "goodbye", "goodmorning": "good morning", "lifejacket": "life jacket",
           "mobile_phone": "mobile phone", "nailcutter": "nail cutter", "policecar": "police car",
           "thankyou": "thank you", "welldone": "well done"}


def write_csv(path, items):
    with path.open("w", encoding="utf-8", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=list(items[0]))
        writer.writeheader()
        writer.writerows(items)


def split():
    with (RAW / "sequences.csv").open(encoding="utf-8", newline="") as handle:
        rows = [row for row in csv.DictReader(handle) if row["archive"] == ARCHIVE]
    desktop, mobile = {}, {}
    for row in rows:
        bucket = {DESKTOP: desktop, MOBILE: mobile}[row["source"]]
        bucket.setdefault(row["label"], []).append(row)
    qualified = [label for label in desktop.keys() & mobile.keys()
                 if len(desktop[label]) >= 35 and len(mobile[label]) >= 10]
    selected = sorted(sorted(qualified, key=lambda label: (-(len(desktop[label]) + len(mobile[label])), label))[:40])
    if len(selected) < 30:
        raise ValueError("Fewer than 30 labels meet coverage criteria")
    training, validation, testing, counts = [], [], [], []
    rng = np.random.default_rng(SEED)
    for index, label in enumerate(selected):
        candidates = sorted(desktop[label], key=lambda row: int(row["sequence"]))
        permutation = rng.permutation(len(candidates))
        val_count = round(len(candidates) * .2)
        train = [dict(candidates[i], class_index=index, split="train") for i in permutation[val_count:]]
        val = [dict(candidates[i], class_index=index, split="validation") for i in permutation[:val_count]]
        test = [dict(row, class_index=index, split="test") for row in sorted(mobile[label], key=lambda row: int(row["sequence"]))]
        counts.append({"index": index, "source_label": label, "display_word": DISPLAY.get(label, label.replace("_", " ")),
                       "training": len(train), "validation": len(val), "test": len(test)})
        training.extend(train)
        validation.extend(val)
        testing.extend(test)
    expected = training + validation + testing
    if len({row["sha256"] for row in expected}) != len(expected):
        raise ValueError("Exact sequence duplicated. Fix duplicate grouping before training.")
    return counts, training, validation, testing


def read(archive, row):
    prefix = "{source}/{label}/{sequence}".format(**row)
    data = np.asarray([np.load(io.BytesIO(archive.read(f"{prefix}/{frame}.npy")), allow_pickle=False)
                       for frame in range(SHAPE[0])], dtype=np.float32)
    if data.shape != SHAPE or not np.isfinite(data).all():
        raise ValueError("Previously audited sequence changed")
    return data


def load(archive, rows):
    return np.stack([read(archive, row) for row in rows]), np.asarray([r["class_index"] for r in rows])


def make_features(sequences, phases):
    return np.stack([describe(item, phases) for item in sequences])


def calibrate(scores, margin, correct):
    options = []
    for threshold in np.linspace(.05, .90, 86):
        used = (scores >= threshold) & (margin >= .15)
        if used.sum() >= max(1, len(used) * .1):
            precision, coverage = float(correct[used].mean()), float(used.mean())
            options.append((precision >= .90, coverage if precision >= .90 else precision, coverage,
                            float(threshold), precision))
    if not options:
        return .45, 0.0, None
    _, _, coverage, threshold, precision = max(options)
    return threshold, coverage, precision


def main():
    ARTIFACTS.mkdir(exist_ok=True, parents=True)
    counts, split_train, split_val, split_test = split()
    labels = [row["display_word"] for row in counts]
    write_csv(ROOT / "data/selected-classes.csv", counts)
    write_csv(ARTIFACTS / "split.csv", split_train + split_val + split_test)
    candidates = []
    with ZipFile(RAW / ARCHIVE) as archive:
        train, y_train = load(archive, split_train)
        val, y_val = load(archive, split_val)
        for phases in (1, 12):
            x = make_features(train, phases)
            avg = x.mean(axis=0)
            std = np.maximum(x.std(axis=0), .025)
            x = (x - avg) / std
            val_distance = distances((make_features(val, phases) - avg) / std, x)
            for k in (1, 3, 5, 7):
                predicted, vote, margin, nearest = rank(val_distance, y_train, len(labels), k)
                correct = predicted == y_val
                result = {"phases": phases, "k": k, "top1": float(correct.mean())}
                candidates.append((result, avg, std, x, vote, margin, nearest, correct))
        selection, avg, std, x, vote, margin, nearest, correct = max(
            candidates, key=lambda item: (item[0]["top1"], -item[0]["phases"], -item[0]["k"]))
        scale = max(float(np.median(nearest)), .001)
        threshold, val_coverage, val_precision = calibrate(certainty(vote, nearest, scale), margin, correct)
        config = {"labels": labels, "phases": selection["phases"], "k": selection["k"],
                  "scale": scale, "threshold": threshold, "margin": .15, "normalization_floor": .025,
                  "shape": list(SHAPE), "seed": SEED, "source": ARCHIVE}
        (ARTIFACTS / "classifier.json").write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
        np.savez_compressed(ARTIFACTS / "classifier.npz", mean=avg, std=std, train=x, classes=y_train)
        test, y_test = load(archive, split_test)
        np.savez_compressed(ARTIFACTS / "replay.npz", sequence=test[0], label=y_test[0])

    # Only after model and thresholds are frozen, evaluate the held-out camera-source subset.
    model = Classifier(ARTIFACTS)
    timings, predicted, retained = [], [], []
    for sequence in test:
        start = perf_counter()
        answer = model.predict(sequence)
        timings.append((perf_counter() - start) * 1000)
        predicted.append(labels.index(answer["word"]))
        retained.append(not answer["uncertain"])
    predicted, retained = np.asarray(predicted), np.asarray(retained, dtype=bool)
    correct = predicted == y_test
    matrix = np.zeros((len(labels), len(labels)), dtype=int)
    np.add.at(matrix, (y_test, predicted), 1)
    per_class = [{"word": label, "test_count": int(matrix[i].sum()), "correct": int(matrix[i, i]),
                  "accuracy": float(matrix[i, i] / matrix[i].sum())} for i, label in enumerate(labels)]
    (ROOT.parent / "evaluation/model").mkdir(parents=True, exist_ok=True)
    np.savetxt(ROOT.parent / "evaluation/model/confusion-matrix.csv", matrix, delimiter=",", fmt="%d",
               header=",".join(labels), comments="")
    write_csv(ROOT.parent / "evaluation/model/per-class.csv", per_class)
    results = {"classes": len(labels), "train": len(train), "validation": len(val), "test": len(test),
               "seed": SEED, "numpy": np.__version__, "split": "desktop train/validation; mobile source held out",
               "selected": selection, "validation_candidates": [candidate[0] for candidate in candidates],
               "threshold": threshold, "validation_coverage": val_coverage, "validation_accepted_accuracy": val_precision,
               "test_top1": float(correct.mean()), "test_coverage": float(retained.mean()),
               "test_accepted_accuracy": float(correct[retained].mean()) if retained.any() else None,
               "inference_ms_p50": float(np.median(timings)), "inference_ms_p95": float(np.percentile(timings, 95))}
    (ROOT.parent / "evaluation/model/model-results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(results, indent=2), flush=True)


if __name__ == "__main__":
    main()
