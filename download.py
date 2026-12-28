"""Download or join the SIR2 release archives. Requires Python 3.8 or newer."""
import argparse
import hashlib
from pathlib import Path
import shutil
import time
from urllib.request import urlopen

BASE = "https://github.com/wanrenjie/SIR2/releases/download/datasets-v1/"
DATASETS = {
    "sir2": "SIR2.zip",
    "sir2plus": "SIR2plus_V1.zip",
    "rid": "RID.zip",
    "cid": "ColoredDataset.zip",
    "supplement": "supplementarymaterial.pdf",
}
CHECKSUMS = Path(__file__).with_name("SHA256SUMS")
HASHES = {name: digest for digest, name in
          (line.split() for line in CHECKSUMS.read_text().splitlines() if line)}


def verify(path, name):
    sha = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            sha.update(chunk)
    if sha.hexdigest() != HASHES[name]:
        raise ValueError(f"SHA-256 mismatch for {path}. Check the file before retrying.")


def fetch(name, offline):
    path = Path(name)
    if path.exists():
        verify(path, name)
        return path
    if offline:
        raise FileNotFoundError(f"Missing {name} in {Path.cwd()}")
    temp = path.with_name(name + ".download")
    for attempt in range(3):
        try:
            print(f"Downloading {name}", flush=True)
            with urlopen(BASE + name, timeout=120) as source, temp.open("wb") as dest:
                shutil.copyfileobj(source, dest, 1024 * 1024)
            verify(temp, name)
            temp.rename(path)
            return path
        except (OSError, ValueError):
            if attempt == 2:
                raise
            time.sleep(3)


def prepare(name, offline):
    output = Path(name)
    parts = sorted(key for key in HASHES if key.startswith(name + "."))
    if output.exists() or not parts:
        fetch(name, offline)
    else:
        inputs = [fetch(part, offline) for part in parts]
        print(f"Joining {len(inputs)} parts into {name}", flush=True)
        temp = output.with_name(name + ".joining")
        with temp.open("wb") as dest:
            for part in inputs:
                with part.open("rb") as source:
                    shutil.copyfileobj(source, dest, 1024 * 1024)
        verify(temp, name)
        temp.rename(output)
    print(f"Verified {name}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datasets", nargs="+", choices=DATASETS)
    parser.add_argument("--offline", action="store_true", help="Use only local files")
    args = parser.parse_args()
    for dataset in args.datasets:
        prepare(DATASETS[dataset], args.offline)
