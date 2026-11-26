"""Download the checksummed, revision-pinned publisher archives."""
import json
from datetime import date
from pathlib import Path
import shutil
from urllib.request import Request, urlopen

from audit import file_hash

ROOT = Path(__file__).resolve().parents[1]
REPO = "mohibkhansherwani/DynamicWordLevelPakistanSignLanguageDataset"
REVISION = "1ba8b9fc58ad01431e50031fe3fe31e4d01f689d"


def fetch(url):
    return urlopen(Request(url, headers={"User-Agent": "PSL-HCI-Dataset-Audit/1.0"}), timeout=90)


def main():
    raw = ROOT / "raw"
    raw.mkdir(exist_ok=True)
    with fetch(f"https://huggingface.co/api/datasets/{REPO}/revision/{REVISION}?blobs=true") as response:
        info = json.load(response)
    if info["sha"] != REVISION:
        raise ValueError("Unexpected dataset revision")
    files = [item for item in info["siblings"] if item["rfilename"] in {
        "PakistanSignLanguageDataset.zip", "PakistanSignLanguageDatasetV2.zip"}]
    if len(files) != 2:
        raise ValueError("Both verified archive records are required")
    for item in files:
        name = item["rfilename"]
        path = raw / name
        expected = item["lfs"]["sha256"]
        if path.exists() and path.stat().st_size == item["size"] and file_hash(path) == expected:
            continue
        partial = path.with_suffix(".partial")
        with fetch(f"https://huggingface.co/datasets/{REPO}/resolve/{REVISION}/{name}?download=true") as source:
            with partial.open("wb") as destination:
                shutil.copyfileobj(source, destination, length=1024 * 1024)
        if partial.stat().st_size != item["size"] or file_hash(partial) != expected:
            raise ValueError("Archive verification failed")
        partial.replace(path)
    (raw / "source.json").write_text(json.dumps({
        "repository": REPO, "revision": REVISION, "download_date": date.today().isoformat(),
        "license": info.get("cardData", {}).get("license"), "files": files,
    }, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
