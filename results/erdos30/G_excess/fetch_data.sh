#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
# Run from this report's directory. URLs are primary/public data sources.
mkdir -p data
curl -L --fail --silent --show-error https://oeis.org/A003022/b003022.txt -o data/b003022.txt
curl -L --fail --silent --show-error https://oeis.org/A106683/b106683.txt -o data/b106683.txt
for i in 00 01 02 03; do
  # Although the first URL lacks .zip, its content is a ZIP archive.
  curl -L --fail --silent --show-error "https://cube20.org/golomb/golomb-all-$i" -o "data/golomb-all-$i.zip"
  curl -L --fail --silent --show-error "https://cube20.org/golomb/rulers-all-$i.zip" -o "data/rulers-all-$i.zip"
done
sha256sum -c data/SHA256SUMS
