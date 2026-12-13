"""Verify or download only the named public experimental inputs. No fetched code runs."""

import argparse
import concurrent.futures
import hashlib
import json
import tempfile
import os
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
HOSTS = {
    "www.research-collection.ethz.ch",
    "static-content.springer.com",
    "files.cie.co.at",
    "zenodo.org",
}


def valid(path, item):
    if not path.is_file() or path.stat().st_size != item["bytes"]:
        return False
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest() == item["sha256"]


def load(item, offline):
    dest = (ROOT / item["path"]).resolve()
    if not dest.is_relative_to(ROOT):
        raise ValueError("outside study directory")
    if valid(dest, item):
        return "checked"
    if dest.exists():
        raise ValueError("existing input failed integrity check, refusing to overwrite")
    if offline:
        raise FileNotFoundError("missing input")
    dest.parent.mkdir(exist_ok=True, parents=True)
    errors = []
    for url in item["urls"]:
        target = urlsplit(url)
        if target.scheme != "https" or target.hostname not in HOSTS:
            raise ValueError("unrecognized data host")
        with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
            path = Path(tmp) / "download"
            try:
                with (
                    urlopen(
                        Request(url, headers={"User-Agent": "ZeroHourReplay/1.0"}),
                        timeout=150,
                    ) as response,
                    path.open("wb") as out,
                ):
                    while chunk := response.read(1024 * 1024):
                        if out.tell() + len(chunk) > item["bytes"]:
                            raise ValueError("unexpected size")
                        out.write(chunk)
                if not valid(path, item):
                    raise ValueError("unexpected size or digest")
                os.link(path, dest)
                return "fetched"
            except Exception as exc:
                errors.append(str(exc))
    raise OSError(" | ".join(errors))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--group", choices=("field", "lab"))
    args = parser.parse_args()
    entries = json.loads((ROOT / "sources.json").read_text())
    if args.group:
        entries = [e for e in entries if e["path"].startswith(args.group + "/")]
    if not entries or len(set(e["path"] for e in entries)) != len(entries):
        raise ValueError("empty list or duplicate file")
    failed = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        jobs = {pool.submit(load, e, args.offline): e["path"] for e in entries}
        for job in concurrent.futures.as_completed(jobs):
            try:
                print(job.result(), jobs[job], flush=True)
            except Exception as exc:
                print("FAILED", jobs[job], exc, flush=True)
                failed += 1
    if failed:
        raise SystemExit(f"{failed} missing or invalid inputs")
    print(
        "Verified", len(entries), "inputs,", sum(e["bytes"] for e in entries), "bytes"
    )


if __name__ == "__main__":
    main()
