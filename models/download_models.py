"""Download the public IFC models used in the TechGarden #2 tasks into models/.

Usage:
    python models/download_models.py            # all models
    python models/download_models.py --list     # show available models
    python models/download_models.py tuwien_custom bingk_einfamilienhaus

Only the Python standard library is used. Files that already exist are skipped.
Sources, licences and required attributions: see SOURCES.md.
"""

import argparse
import hashlib
import io
import json
import sys
import urllib.request
import zipfile
from dataclasses import dataclass
from pathlib import Path

MODELS_DIR = Path(__file__).resolve().parent
USER_AGENT = "techgarden-ai-in-construction/0.1 (model download script)"
TUWIEN_API = "https://researchdata.tuwien.ac.at/api/records"
BINGK_UPLOADS = "https://bingk.de/wp-content/uploads/2022/09"


@dataclass(frozen=True)
class Model:
    key: str  # also the local file name: models/<key>.ifc
    title: str
    source: str  # "tuwien" (record API) or "bingk" (zip file)
    ref: str  # TU Wien record id, or BIngK zip file name
    sha256: str = ""  # expected hash of the .ifc file (BIngK only; TU Wien uses the API md5)


MODELS = [
    Model("tuwien_real_world", "TU Wien Real-World Test Model (IFC4)", "tuwien", "wzp90-dmf60"),
    Model("tuwien_custom", "TU Wien Custom Test Model (IFC4)", "tuwien", "a185k-86v39"),
    Model(
        "bingk_einfamilienhaus",
        "BIngK Einfamilienhaus (IFC2X3)",
        "bingk",
        "Einfamilienhaus.zip",
        "7925679976506a7dbaf398bd5af4bde121e57ae3682ec2f1b50734160dad7013",
    ),
    Model(
        "bingk_wohn_geschaeftshaus",
        "BIngK Wohn- und Geschäftshaus (IFC2X3)",
        "bingk",
        "Wohn-Geschaeftshaus.zip",
        "c5b3fb1739945a65a3850d48877c52432cf8f8489939f4b90dd72500317ef88e",
    ),
    Model(
        "bingk_denkmal",
        "BIngK Denkmal",
        "bingk",
        "Denkmal.zip",
        "ef80fc8851f750a52e47bd34ea22f237eac25d44116520d0607fb6bc699fcedc",
    ),
    Model(
        "bingk_hochhaus",
        "BIngK Hochhaus",
        "bingk",
        "Hochhaus.zip",
        "090799a8f3546d4e97f2663af753ab5c430bb043930556de57b973307f4d0dba",
    ),
    Model(
        "bingk_holzhaus",
        "BIngK Holzhaus",
        "bingk",
        "Holzhaus.zip",
        "237f0f3283f7ff8c6bb1b139b69c30844fdee95f7a7dc444346e6d294b5cdb76",
    ),
]


def fetch(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=120) as response:
        return response.read()


def download_tuwien(model: Model) -> bytes:
    """Ask the TU Wien repository (InvenioRDM) for the record's file list, then fetch the .ifc."""
    record = json.loads(fetch(f"{TUWIEN_API}/{model.ref}"))
    entries = record["files"]["entries"]
    ifc_entries = [e for name, e in entries.items() if name.lower().endswith(".ifc")]
    if len(ifc_entries) != 1:
        found = len(ifc_entries)
        raise RuntimeError(f"Expected one .ifc file in record {model.ref}, found {found}")
    entry = ifc_entries[0]
    data = fetch(entry["links"]["content"])
    algorithm, expected = entry["checksum"].split(":", 1)
    actual = hashlib.new(algorithm, data).hexdigest()
    if actual != expected:
        raise RuntimeError(f"Checksum mismatch for {entry['key']}: {actual} != {expected}")
    return data


def download_bingk(model: Model) -> bytes:
    """Fetch the zip from the BIngK website and return the single .ifc inside."""
    archive = zipfile.ZipFile(io.BytesIO(fetch(f"{BINGK_UPLOADS}/{model.ref}")))
    ifc_names = [n for n in archive.namelist() if n.lower().endswith(".ifc")]
    if len(ifc_names) != 1:
        raise RuntimeError(f"Expected one .ifc file in {model.ref}, found {ifc_names}")
    data = archive.read(ifc_names[0])
    actual = hashlib.sha256(data).hexdigest()
    if model.sha256 and actual != model.sha256:
        # The publisher may update a file. Keep it, but say so.
        print(f"  note: {model.key} differs from the version this repo was tested with")
    return data


def download(model: Model, force: bool = False) -> Path:
    target = MODELS_DIR / f"{model.key}.ifc"
    if target.exists() and not force:
        print(f"  skip  {target.name} (already there)")
        return target
    print(f"  get   {model.title} ...", flush=True)
    data = download_tuwien(model) if model.source == "tuwien" else download_bingk(model)
    target.write_bytes(data)
    print(f"  ok    {target.name} ({len(data) / 1e6:.1f} MB)")
    return target


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("keys", nargs="*", help="models to download (default: all)")
    parser.add_argument("--list", action="store_true", help="list available models and exit")
    parser.add_argument("--force", action="store_true", help="download again even if present")
    args = parser.parse_args()

    if args.list:
        for m in MODELS:
            print(f"{m.key:28} {m.title}")
        return 0

    unknown = set(args.keys) - {m.key for m in MODELS}
    if unknown:
        parser.error(f"unknown model(s): {', '.join(sorted(unknown))} (see --list)")
    selected = [m for m in MODELS if not args.keys or m.key in args.keys]

    failed = []
    for model in selected:
        try:
            download(model, force=args.force)
        except Exception as exc:  # keep going with the other models
            print(f"  FAIL  {model.key}: {exc}")
            failed.append(model.key)

    if failed:
        print(f"\n{len(failed)} download(s) failed: {', '.join(failed)}")
        print("Manual download instructions: see SOURCES.md")
        return 1
    print(f"\nDone. Models are in {MODELS_DIR}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
