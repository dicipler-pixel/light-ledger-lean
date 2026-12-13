"""Validate deterministic run products, including uncompressed quantile arrays."""

import argparse
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parent


def verify(group):
    expected = json.loads((ROOT / "expected.json").read_text())
    misses = []
    count = 0
    for kind, entries in expected.items():
        for name, digest in entries.items():
            if group and not name.startswith(group + "/"):
                continue
            count += 1
            path = ROOT / name
            if not path.is_file():
                misses.append("missing " + name)
                continue
            if kind == "arrays":
                import numpy as np

                with np.load(path, allow_pickle=False) as data:
                    q = data["q"]
                    if (
                        q.dtype.kind != "i"
                        or q.dtype.itemsize != 2
                        or q.shape != (293, 10001, 5)
                    ):
                        misses.append("array shape or type " + name)
                        continue
                    actual = hashlib.sha256(q.astype("<i2").tobytes()).hexdigest()
            else:
                with path.open("rb") as f:
                    actual = hashlib.file_digest(f, "sha256").hexdigest()
            if actual != digest:
                misses.append("different " + name)
    wanted = {None: 63, "field": 27, "lab": 36}[group]
    if count != wanted:
        raise SystemExit("Invalid receipt length")
    if misses:
        raise SystemExit("\n".join(misses))
    print(count, "output digests matched")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--group", choices=["field", "lab"])
    verify(parser.parse_args().group)
