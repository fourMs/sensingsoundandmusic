#!/usr/bin/env python3
"""Create the Zenodo drafts for Sensing Sound and Music. Drafts only: this script never publishes.

Zenodo allows a new version only from a published record, so the run is in three stages, one per
edition, and Alexander publishes each draft in the web interface before the next stage:

    export ZENODO_TOKEN='...'                       # his token, scope deposit:write; never stored here
    .venv/bin/python upload_drafts.py --stage 1             # dry run (the default): prints what would happen
    .venv/bin/python upload_drafts.py --stage 1 --run       # creates the draft of 1.0.3 as a new record
    (check the draft at the printed link, then press Publish yourself)
    .venv/bin/python upload_drafts.py --stage 2 --run       # a new-version draft of 2.0.0 from the published 1.0.3
    (check, publish)
    .venv/bin/python upload_drafts.py --stage 3 --run       # a new-version draft of 2.1.0

    --sandbox   use https://sandbox.zenodo.org (token from ZENODO_SANDBOX_TOKEN) to rehearse first

Guards: refuses a missing, empty or unchecked archive (SHA256SUMS.txt must match); refuses a stage
whose draft is already in the ledger `drafts-ledger.json`; for stages 2 and 3 refuses to overwrite a
description that has been edited by hand on the live record (it keeps the live description and
updates the other fields). Standard library only.
"""
import argparse, hashlib, json, os, sys, urllib.error, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEDGER = HERE / "drafts-ledger.json"
TAGS = {1: "v1.0.3", 2: "v2.0.0", 3: "v2.1.0"}
TOKEN_VAR, SANDBOX_TOKEN_VAR = "ZENODO_TOKEN", "ZENODO_SANDBOX_TOKEN"


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def sha_text(t):
    return hashlib.sha256(t.encode("utf-8")).hexdigest()


class Api:
    def __init__(self, base, token):
        self.base, self.token = base, token

    def call(self, method, url, body=None, raw=None, ctype="application/json"):
        data = raw if raw is not None else (json.dumps(body).encode("utf-8") if body is not None else None)
        req = urllib.request.Request(url if url.startswith("http") else self.base + url, data=data, method=method,
                                     headers={"Authorization": f"Bearer {self.token}", "Content-Type": ctype})
        try:
            with urllib.request.urlopen(req, timeout=600) as r:
                txt = r.read()
                return json.loads(txt) if txt else {}
        except urllib.error.HTTPError as e:
            sys.exit(f"HTTP {e.code} on {method} {url}: {e.read()[:400]!r}")


def files_for(tag):
    d = HERE / tag
    zp = d / f"sensingsoundandmusic-{tag}-source.zip"
    files = [zp, d / "README.md"]
    for f in files:
        if not f.exists() or f.stat().st_size == 0:
            sys.exit(f"missing or empty: {f} (run build_deposit.py)")
    sums = dict(reversed(line.split("  ", 1)) for line in (d / "SHA256SUMS.txt").read_text().splitlines())
    for f in files:
        if sums.get(f.name) != sha(f):
            sys.exit(f"{f.name} does not match SHA256SUMS.txt (run build_deposit.py)")
    return files


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", type=int, choices=(1, 2, 3), required=True)
    ap.add_argument("--run", action="store_true", help="act; without it, a dry run")
    ap.add_argument("--sandbox", action="store_true")
    a = ap.parse_args()
    tag = TAGS[a.stage]
    meta = json.loads((HERE / tag / ".zenodo.json").read_text(encoding="utf-8"))
    files = files_for(tag)
    ledger = json.loads(LEDGER.read_text()) if LEDGER.exists() else {}
    base = "https://sandbox.zenodo.org/api" if a.sandbox else "https://zenodo.org/api"
    if tag in ledger.get("drafts", {}):
        sys.exit(f"{tag} already has a draft in {LEDGER.name}: {ledger['drafts'][tag]['edit']}")
    prev = TAGS.get(a.stage - 1)
    if prev and prev not in ledger.get("drafts", {}) and a.run:
        sys.exit(f"stage {a.stage - 1} ({prev}) has no draft in {LEDGER.name}; run it and publish it first")
    print(f"Stage {a.stage}: {tag}, {'sandbox' if a.sandbox else 'zenodo.org'}, {'LIVE' if a.run else 'dry run'}")
    for f in files:
        print(f"  file {f.name}  {f.stat().st_size / 1e6:.1f} MB  sha256 {sha(f)[:16]}")
    print(f"  metadata: {meta['title']} {meta['version']}, {meta['publication_date']}, {len(meta['creators'])} creators, "
          f"licence {meta['license']}, {len(meta['related_identifiers'])} related identifiers")
    print("  action: " + ("create a new deposition, set metadata, upload files; no publish" if a.stage == 1 else
          f"new-version draft from the published {prev}, remove the carried-over files, update metadata, upload files; no publish"))
    if not a.run:
        print("Dry run only. Add --run to create the draft. Nothing was sent.")
        return
    token = os.environ.get(SANDBOX_TOKEN_VAR if a.sandbox else TOKEN_VAR)
    if not token:
        sys.exit(f"{SANDBOX_TOKEN_VAR if a.sandbox else TOKEN_VAR} is not set")
    api = Api(base, token)
    sent = dict(meta)
    if a.stage == 1:
        dep = api.call("POST", "/deposit/depositions", {})
    else:
        prev_id = ledger["drafts"][prev]["id"]
        live = api.call("GET", f"/deposit/depositions/{prev_id}")
        if live.get("state") != "done":
            sys.exit(f"{prev} (deposition {prev_id}) is not published yet; publish it first")
        res = api.call("POST", f"/deposit/depositions/{prev_id}/actions/newversion")
        dep = api.call("GET", res["links"]["latest_draft"])
        # Never replace a description edited by hand: compare the live one with what was sent last time.
        if sha_text(live["metadata"].get("description", "")) != ledger["drafts"][prev]["description_sha256"]:
            print("  the live description of the previous version was edited by hand; keeping the live description")
            sent["description"] = live["metadata"]["description"]
        for old in api.call("GET", f"/deposit/depositions/{dep['id']}/files"):
            api.call("DELETE", f"/deposit/depositions/{dep['id']}/files/{old['id']}")
    dep_id = dep["id"]
    api.call("PUT", f"/deposit/depositions/{dep_id}", {"metadata": sent})
    bucket = api.call("GET", f"/deposit/depositions/{dep_id}")["links"]["bucket"]
    for f in files:
        api.call("PUT", f"{bucket}/{f.name}", raw=f.read_bytes(), ctype="application/octet-stream")
        print(f"  uploaded {f.name}")
    edit = f"{base.replace('/api', '')}/deposit/{dep_id}"
    ledger.setdefault("drafts", {})[tag] = {"id": dep_id, "edit": edit, "description_sha256": sha_text(meta["description"])}
    LEDGER.write_text(json.dumps(ledger, indent=1))
    print(f"DRAFT created, not published: {edit}\nCheck it, then press Publish yourself.")


if __name__ == "__main__":
    main()
