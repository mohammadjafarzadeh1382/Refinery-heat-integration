#!/usr/bin/env python3
"""Extract a verified public ACCDB member from EPA Component 2 ZIP to a temporary path."""
import argparse, hashlib, shutil, zipfile
from pathlib import Path, PurePosixPath

ZIP_SHA = "92ce3c19872fef0c164e320e8e51f33cf3f0714eae9546601adc46002d7df86f"
MEMBER = "PetRefActualEmissionsHAPCAPotherThru20140131.accdb"
MEMBER_BYTES = 597458944
MEMBER_SHA = "f500be380ce63c50a771ed1b52b6442980c755d5525b8cf1afaa65d25249c8c3"

def digest(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--archive",required=True,type=Path)
    p.add_argument("--output",required=True,type=Path)
    a=p.parse_args()
    if digest(a.archive) != ZIP_SHA:
        raise SystemExit("Parent ZIP SHA-256 mismatch")
    a.output.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(a.archive) as z:
        names=[x.filename for x in z.infolist()]
        if names.count(MEMBER) != 1:
            raise SystemExit("Expected exactly one Component 2 ACCDB member")
        info=z.getinfo(MEMBER)
        pp=PurePosixPath(info.filename)
        if pp.is_absolute() or ".." in pp.parts or info.file_size != MEMBER_BYTES:
            raise SystemExit("Unsafe member path or unexpected uncompressed size")
        with z.open(info) as src, a.output.open("wb") as dst:
            shutil.copyfileobj(src,dst,1024*1024)
    actual_size = a.output.stat().st_size
    actual_hash = digest(a.output)
    print(f"Extracted member actual bytes={actual_size}; actual SHA-256={actual_hash}")
    print(f"Expected member bytes={MEMBER_BYTES}; expected SHA-256={MEMBER_SHA}")
    if actual_size != MEMBER_BYTES or actual_hash != MEMBER_SHA:
        a.output.unlink(missing_ok=True)
        raise SystemExit("Extracted ACCDB size/SHA-256 mismatch")
    a.output.chmod(0o444)
    print("Verified temporary public Component 2 ACCDB extraction; file permissions set read-only.")
    print("Source ZIP untouched; no row values read or exported.")
    print(f"Member bytes={MEMBER_BYTES}; SHA-256={MEMBER_SHA}; no row values read.")

if __name__=="__main__":
    main()
