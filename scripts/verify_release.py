from __future__ import annotations
import hashlib, json, sys
from pathlib import Path
import zipfile

ROOT=Path(__file__).resolve().parents[1]

def sha(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda:f.read(1024*1024),b""): h.update(block)
    return h.hexdigest()

def main():
    manifest=ROOT/"MANIFEST.sha256"
    if not manifest.exists():
        raise SystemExit("MANIFEST.sha256 is missing")
    failures=[]; count=0
    for line in manifest.read_text(encoding="utf-8").splitlines():
        if not line.strip(): continue
        expected, rel=line.split("  ",1)
        path=ROOT/rel
        count+=1
        if not path.is_file(): failures.append(f"MISSING {rel}"); continue
        got=sha(path)
        if got!=expected: failures.append(f"HASH {rel} expected={expected} got={got}")
    release=json.loads((ROOT/"release_manifest.json").read_text(encoding="utf-8"))
    listed=set(release["files"])
    checked={line.split("  ",1)[1] for line in manifest.read_text().splitlines() if line.strip()}
    if listed-checked: failures.append("manifest mismatch: "+", ".join(sorted(listed-checked)[:10]))
    # Data split identity and separation.
    split=json.loads((ROOT/"data/splits.json").read_text(encoding="utf-8"))
    assert split["fit_documents"]==125 and split["internal_holdout_documents"]==22
    assert split["source_train_documents"]==147 and split["source_validation_documents"]==33
    assert not (set(split["fit_source_hashes"]) & set(split["holdout_source_hashes"]))
    assert not (set(split["fit_source_hashes"]) & set(split["validation_source_hashes"]))
    assert not (set(split["holdout_source_hashes"]) & set(split["validation_source_hashes"]))
    # Check all release archives provided in the project are valid ZIPs.
    for zpath in ROOT.rglob("*.zip"):
        with zipfile.ZipFile(zpath) as z:
            bad=z.testzip()
            if bad: failures.append(f"ZIP CRC failure {zpath.relative_to(ROOT)}:{bad}")
    if failures:
        print("\n".join(failures)); raise SystemExit(1)
    print(f"OK: {count} SHA-256 entries, split separation, and ZIP CRC checks passed.")
    print(f"Model checkpoint bytes: {(ROOT/'artifacts/arch_model.pt').stat().st_size}")
if __name__=="__main__": main()
