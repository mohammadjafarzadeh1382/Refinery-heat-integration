#!/usr/bin/env bash
set -euo pipefail

# Download public, non-CBI EPA refinery ICR files into an isolated staging area.
# This script intentionally does NOT git-add, commit, or push anything.
# Review file format, schema, provenance, and redistribution terms before publication.

ROOT="$(git rev-parse --show-toplevel)"
DEST="$ROOT/datasets/external-public/_incoming"
mkdir -p "$DEST"

EPA_C1_URL="https://www.epa.gov/sites/default/files/2016-06/petroleumrefineryicr_component1_non-cbi_master_copy_to_post.accdb"
EPA_C2_URL="https://www.epa.gov/sites/default/files/2016-07/petrefactualemissionshapcapotherthru20140131.zip"

want_c1=1
want_c2=0
for arg in "$@"; do
  case "$arg" in
    --component1) want_c1=1 ;;
    --component2) want_c2=1 ;;
    --component1-only) want_c1=1; want_c2=0 ;;
    --help)
      echo "Usage: $0 [--component1] [--component2] [--component1-only]"
      echo "Default: download EPA Component 1 only. Component 2 is optional and emissions-focused."
      exit 0
      ;;
    *) echo "Unknown argument: $arg" >&2; exit 2 ;;
  esac
done

download() {
  local url="$1"
  local out="$2"
  echo "===== DOWNLOAD: $out ====="
  curl --fail --location --retry 3 --retry-delay 2 --connect-timeout 30 \
    --output "$out.part" "$url"
  mv "$out.part" "$out"
  ls -lh "$out"
  sha256sum "$out"
}

if [[ "$want_c1" -eq 1 ]]; then
  download "$EPA_C1_URL" "$DEST/epa-2011-component1-non-cbi.accdb"
  python3 - "$DEST/epa-2011-component1-non-cbi.accdb" <<'PY'
import pathlib, sys
p = pathlib.Path(sys.argv[1])
head = p.read_bytes()[:32]
if b"Standard ACE DB" not in head and b"Standard Jet DB" not in head:
    raise SystemExit(f"Unexpected Access database signature: {head!r}")
if p.stat().st_size < 1_000_000:
    raise SystemExit("Downloaded Access database is unexpectedly small.")
print("ACCDB signature check: PASS")
PY
fi

if [[ "$want_c2" -eq 1 ]]; then
  download "$EPA_C2_URL" "$DEST/epa-2011-component2-emissions-non-cbi.zip"
  unzip -t "$DEST/epa-2011-component2-emissions-non-cbi.zip" >/dev/null
  echo "Component 2 ZIP integrity check: PASS"
fi

echo
echo "===== STAGING COMPLETE ====="
echo "Files are in: $DEST"
echo "No files were committed or pushed."
echo "Next: inspect tables/columns, facility identifiers, units, missingness and data rights."
