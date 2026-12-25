#!/bin/sh
# Check every collection, or only the named ones:   ./check.sh   |   ./check.sh ihtp minlplib
# Needs python3 (3.8 or newer; 3.11 for mamut-lera2026), git, g++ and an internet connection. Nothing is sent.
# Each folder's check.py fetches the instances, and the keepers' own checker where there is a public one, from their
# own sites into downloads/ (up to 400 MB in all; delete these folders afterwards if you like).
cd "$(dirname "$0")" || exit 2
[ $# -gt 0 ] || set -- ihtp ihtp-2 mamut-lera2026 minlplib cvrplib-xtw sorting-networks matsp-bounds
failed=""
for folder in "$@"; do
  echo "== $folder"
  (cd "$folder" && python3 check.py) || failed="$failed $folder"
done
echo
if [ -z "$failed" ]; then echo "PASS: $*"; else echo "FAIL:$failed"; exit 1; fi
