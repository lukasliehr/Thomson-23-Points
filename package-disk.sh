#!/bin/bash
# Export the tracked proof and its checks from a Git checkout.
set -euo pipefail
cd "$(dirname "$0")"
if [[ "$(git rev-parse --show-toplevel 2>/dev/null || true)" != "$PWD" ]]; then
  echo 'Run this helper in the root of a Git checkout. An extracted source archive can be verified directly with bash check.sh.' >&2
  exit 1
fi
out=${1:-"$PWD/.."}
mkdir -p "$out"
out=$(realpath "$out")
rev=$(git rev-parse HEAD)
name=Thomson-23-Points
tmp=$(mktemp "$out/$name.XXXXXXXX")
trap 'rm -f -- "$tmp"' EXIT
git archive --prefix="$name/" "$rev" |gzip -n -1 > "$tmp"
mv -- "$tmp" "$out/$name.tar.gz"
(cd "$out" && sha256sum "$name.tar.gz" >"$name.sha256" && sha256sum -c "$name.sha256")
echo "Revision $rev exported to $out/$name.tar.gz"
