"""Portable nearest-neighbor classifier with numeric-only saved artifacts."""
import json
from pathlib import Path

import numpy as np

from .features import describe


def distances(queries, training):
    return np.maximum((queries ** 2).sum(axis=1)[:, None] + (training ** 2).sum(axis=1)
                      - 2 * queries @ training.T, 0) / training.shape[1]


def rank(distance, classes, count, k):
    neighbors = np.argsort(distance, axis=1, kind="stable")[:, :k]
    near = np.take_along_axis(distance, neighbors, axis=1)
    votes = np.zeros((len(distance), count), dtype=np.float32)
    row = np.broadcast_to(np.arange(len(distance))[:, None], neighbors.shape)
    np.add.at(votes, (row, classes[neighbors]), 1.0 / (0.005 + near))
    probability = votes / votes.sum(axis=1, keepdims=True)
    order = np.argsort(-probability, axis=1, kind="stable")
    best, second = order[:, 0], order[:, 1]
    return best, probability[np.arange(len(best)), best], (
        probability[np.arange(len(best)), best] - probability[np.arange(len(best)), second]
    ), near[:, 0]


def certainty(vote, nearest, scale):
    return vote * scale / (scale + nearest)


class Classifier:
    def __init__(self, directory):
        directory = Path(directory)
        self.config = json.loads((directory / "classifier.json").read_text(encoding="utf-8"))
        self.labels = self.config["labels"]
        with np.load(directory / "classifier.npz", allow_pickle=False) as saved:
            self.mean, self.std, self.train, self.classes = (saved[key] for key in ("mean", "std", "train", "classes"))
        with np.load(directory / "replay.npz", allow_pickle=False) as replay:
            self.replay, self.replay_label = replay["sequence"], self.labels[int(replay["label"])]

    def predict(self, sequence):
        features = (describe(sequence, self.config["phases"]) - self.mean) / self.std
        index, votes, margin, nearest = rank(distances(features[None, :], self.train),
                                              self.classes, len(self.labels), self.config["k"])
        score = float(certainty(votes[0], nearest[0], self.config["scale"]))
        return {"word": self.labels[int(index[0])], "score": round(score, 3),
                "uncertain": score < self.config["threshold"] or float(margin[0]) < 0.15}
