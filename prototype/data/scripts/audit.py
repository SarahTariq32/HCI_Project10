"""Audit publisher archives without extracting files or enabling NumPy pickles."""
import argparse
import csv
from collections import Counter, defaultdict
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import re
import zipfile

import numpy as np

FRAME_COUNT = 60
FEATURE_COUNT = 126
MIN_VISIBLE = 30


def file_hash(path):
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def audit(path, expected):
    digest = file_hash(path)
    if digest != expected["lfs"]["sha256"] or path.stat().st_size != expected["size"]:
        raise ValueError(f"Publisher archive verification failed for {path.name}")

    arrays, roots, metadata, samples = Counter(), Counter(), {}, defaultdict(dict)
    issues, observed, rows = Counter(), defaultdict(Counter), []
    with zipfile.ZipFile(path) as archive:
        for entry in archive.infolist():
            if entry.is_dir():
                continue
            parts = PurePosixPath(entry.filename).parts
            if parts[0] == "PakistanSignLanguageDatasetV2":
                parts = parts[1:]
            name = parts[-1]
            if name.endswith((".json", ".txt", ".csv", ".md")) and entry.file_size <= 65536:
                metadata[entry.filename] = archive.read(entry).decode("utf-8-sig", errors="replace")
            if not name.endswith(".npy"):
                continue
            if len(parts) != 4 or not parts[2].isdigit() or not name[:-4].isdigit():
                issues["unrecognized_array_paths"] += 1
                continue
            group = parts[:3]
            frame = int(name[:-4])
            if frame in samples[group]:
                issues["duplicate_frame_entries"] += 1
            samples[group][frame] = entry
        for (source, label, sequence), entries in samples.items():
            tally = observed[(source, label)]
            roots[source] += 1
            tally["recorded"] += 1
            tally[f"frames_{len(entries)}"] += 1
            if entries.keys() != set(range(FRAME_COUNT)):
                issues["incomplete_or_extra_frames"] += 1
                tally["incomplete"] += 1

            frames = []
            for index in sorted(entries):
                entry = entries[index]
                if entry.file_size > 4096:
                    issues["oversized_arrays"] += 1
                    continue
                array = np.load(io.BytesIO(archive.read(entry)), allow_pickle=False)
                arrays[f"{array.shape} {array.dtype}"] += 1
                if array.shape != (FEATURE_COUNT,) or array.dtype.kind != "f" or not np.isfinite(array).all():
                    issues["invalid_array_frames"] += 1
                    continue
                frames.append(array)
            if len(frames) != FRAME_COUNT or entries.keys() != set(range(FRAME_COUNT)):
                continue
            data = np.asarray(frames, dtype="<f8").reshape(FRAME_COUNT, 2, 63)
            absent = ~np.any(data, axis=2)
            tally["left_absent_frames"] += int(absent[:, 0].sum())
            tally["right_absent_frames"] += int(absent[:, 1].sum())
            tally["empty_frames"] += int(absent.all(axis=1).sum())
            visible = int((~absent.all(axis=1)).sum())
            if visible < MIN_VISIBLE:
                issues["insufficient_visible_frames"] += 1
                tally["too_few_visible"] += 1
                continue
            tally["usable"] += 1
            rows.append({"archive": path.name, "source": source, "label": label, "sequence": sequence,
                         "visible_frames": visible, "sha256": hashlib.sha256(data.tobytes()).hexdigest()})
    stats = {"archive": path.name, "sha256": digest, "size": path.stat().st_size, "arrays": dict(arrays),
             "sources": dict(roots), "metadata": metadata, "issues": dict(issues),
             "labels": [{"source": source, "label": label, **tally} for (source, label), tally in sorted(observed.items())]}
    return stats, rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw", type=Path, default=Path("data/raw"))
    args = parser.parse_args()
    provenance = json.loads((args.raw / "source.json").read_text(encoding="utf-8"))
    reports, manifest, hashes = [], [], []
    for file in provenance["files"]:
        report, rows = audit(args.raw / file["rfilename"], file)
        reports.append(report)
        manifest.extend(rows)
        keys = {row["sha256"] for row in rows}
        hashes.append(keys)
        print(report["archive"], dict(report["sources"]), report["arrays"], report["issues"],
              len({row["label"] for row in rows}), len(rows), len(keys), flush=True)
    if len(hashes) != 2:
        raise ValueError("The comparison expects both publisher archives.")
    comparison = {"identical_sequences": len(hashes[0] & hashes[1]),
                  "unique_to_first": len(hashes[0] - hashes[1]), "unique_to_second": len(hashes[1] - hashes[0])}
    print(comparison, flush=True)
    (args.raw.parent / "archive-audit.json").write_text(json.dumps(
        {"provenance": provenance, "archives": reports, "comparison": comparison}, indent=2, ensure_ascii=False
    ) + "\n", encoding="utf-8")
    with (args.raw / "sequences.csv").open("w", encoding="utf-8", newline="") as handle:
        rows = csv.DictWriter(handle, fieldnames=list(manifest[0]))
        rows.writeheader()
        rows.writerows(manifest)


if __name__ == "__main__":
    main()
