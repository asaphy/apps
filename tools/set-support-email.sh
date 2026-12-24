#!/bin/sh
# Puts the real support address in every page: sh tools/set-support-email.sh help@example.org
set -eu
[ $# -eq 1 ] || { echo "usage: sh tools/set-support-email.sh ADDRESS" >&2; exit 1; }
cd "$(dirname "$0")/.."
grep -rl --exclude-dir=.git SUPPORT-EMAIL-TBD . | while read -r f; do sed -i.bak "s/SUPPORT-EMAIL-TBD/$1/g" "$f" && rm -f "$f.bak"; done
echo "Done. Check: grep -r SUPPORT-EMAIL-TBD . should print nothing."
