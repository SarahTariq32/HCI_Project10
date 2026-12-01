"""Common input contract and identical offline/live feature construction."""
import numpy as np

SHAPE = (60, 126)
MIN_VISIBLE = 30


def vectors(left, right):
    """Pack publisher order with exact zero padding for each absent hand."""
    return np.asarray([
        xyz for hand in (left, right)
        for xyz in (
            [item for point in hand.landmark for item in (point.x, point.y, point.z)]
            if hand is not None else [0.0] * 63
        )
    ], dtype=np.float32)


def visible_frames(sequence):
    if sequence.shape != SHAPE or not np.isfinite(sequence).all():
        raise ValueError("Invalid landmark sequence")
    return int(np.any(sequence, axis=1).sum())


def describe(sequence, phases):
    if visible_frames(sequence) < MIN_VISIBLE:
        raise ValueError("Too few tracked frames")
    hands = np.asarray(sequence, dtype=np.float32).reshape(60, 2, 21, 3)
    present = np.any(hands, axis=(2, 3))
    wrist = hands[:, :, 0, :]
    shape = hands - wrist[:, :, None, :]
    scale = np.maximum(np.linalg.norm(shape[:, :, 9, :2], axis=2), 0.025)
    shape = np.clip(shape / scale[:, :, None, None], -3, 3)
    starting_wrist = np.asarray([wrist[np.flatnonzero(present[:, h])[0], h]
                                 if present[:, h].any() else (0, 0, 0) for h in range(2)])
    movement = np.clip(wrist - starting_wrist, -1, 1) * present[:, :, None]
    relative = (wrist[:, 1] - wrist[:, 0]) * present.all(axis=1)[:, None]
    per_frame = np.concatenate((shape.reshape(60, -1), movement.reshape(60, -1),
                                relative, wrist[:, :, :2].reshape(60, -1), present), axis=1)
    return per_frame.reshape(phases, 60 // phases, -1).mean(axis=1).astype(np.float32).ravel()
