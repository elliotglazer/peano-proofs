#!/bin/sh
set -eu
export LANG=C LC_ALL=C PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")/.."
mkdir -p build
python3 --version
for p in finite interpolation cubic fourth; do
  python3 "checks/$p.py" > "build/$p.txt"
  cmp "checks/$p.txt" "build/$p.txt"
  echo "$p output matches"
done
tectonic --version
export TECTONIC_CACHE_DIR="${TECTONIC_CACHE_DIR:-$PWD/../../../erh/tectonic-cache}"
tectonic -C --keep-logs -o build --chatter minimal checks/reader.tex >build/reader.txt 2>&1
if grep -Ei 'warning:|underfull|overfull|error:|undefined' build/reader.log; then exit 1; fi
grep -E 'Output written' build/reader.log
