#!/usr/bin/env python3
"""Rebuild, without any network access, the Python environment that runs the repository's tiny-model tests.

Why this exists: the test environment lives in a scratch folder that is cleared from time to time. Every wheel it
needs is still in pip's local cache (~/Library/Caches/pip), so the environment can be rebuilt from there offline.

What it does (standard library only, no network):
  1. copies every wheel found in pip's cache into <target>/wheelhouse under its proper wheel file name:
     - ~/Library/Caches/pip/http-v2/: earlier downloads, stored under hashed names as the wheel's zip bytes, possibly
       after a small cache header, or in a separate `.body` file; the name is recovered from the wheel's own
       *.dist-info/WHEEL (Tag lines) and *.dist-info/METADATA (Name, Version);
     - ~/Library/Caches/pip/wheels/: wheels built locally, copied as they are;
  2. runs `python3 -m venv <target>/venv314`;
  3. runs `<target>/venv314/bin/python -m pip install --no-index --find-links <target>/wheelhouse <packages>`
     (transformers pinned to 5.23.0, as on the GPU pods: scripts/runpod_uninstructed_boot.sh);
  4. prints the versions it installed.

Usage (the target folder must not exist yet, or at least hold no wheelhouse/venv314):

  python3 tests/offline_env/rebuild_test_env.py <target folder>

Then run the regression test (about five to ten minutes on the CPU; the work folder must not exist beforehand):

  HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 <target folder>/venv314/bin/python scripts/uninstructed_tiny_e2e.py \\
      --work <scratch folder>/e2e_1

It should end with "ALL PASS".
"""
from __future__ import annotations

import io
import os
import re
import subprocess
import sys
import zipfile
from pathlib import Path

PACKAGES = [
    "torch", "transformers==5.23.0", "accelerate", "tokenizers", "safetensors", "huggingface_hub",
    "sentencepiece", "protobuf", "numpy", "scipy", "scikit-learn>=1.5", "joblib",
]
REPORT = ["torch", "transformers", "accelerate", "tokenizers", "safetensors", "huggingface_hub", "sentencepiece",
          "protobuf", "numpy", "scipy", "scikit-learn", "joblib"]
PIP_CACHE = Path.home() / "Library" / "Caches" / "pip"
ZIP_SIG = b"PK\x03\x04"
EOCD_SIG = b"PK\x05\x06"


def _norm(name: str) -> str:
    return re.sub(r"[-_.]+", "_", name).lower()


def _uniq(seq):
    out = []
    for x in seq:
        if x not in out:
            out.append(x)
    return out


def wheel_name(zf: zipfile.ZipFile) -> str | None:
    """The proper file name of a wheel, from its dist-info, or None if the zip is not a wheel."""
    names = zf.namelist()
    wheel_files = [n for n in names if re.fullmatch(r"[^/]+\.dist-info/WHEEL", n)]
    meta_files = [n for n in names if re.fullmatch(r"[^/]+\.dist-info/METADATA", n)]
    if not wheel_files or not meta_files:
        return None
    wheel_txt = zf.read(wheel_files[0]).decode("utf-8", "replace")
    meta_txt = zf.read(meta_files[0]).decode("utf-8", "replace")
    name = version = None
    for line in meta_txt.splitlines():
        if not line.strip():
            break  # end of the header block
        if line.startswith("Name:") and name is None:
            name = line.split(":", 1)[1].strip()
        elif line.startswith("Version:") and version is None:
            version = line.split(":", 1)[1].strip()
    tags = [line.split(":", 1)[1].strip() for line in wheel_txt.splitlines() if line.startswith("Tag:")]
    if not name or not version or not tags:
        return None
    parts = [t.split("-") for t in tags if t.count("-") == 2]
    if not parts:
        return None
    py = ".".join(_uniq(p[0] for p in parts))
    abi = ".".join(_uniq(p[1] for p in parts))
    plat = ".".join(_uniq(p[2] for p in parts))
    return f"{_norm(name)}-{version}-{py}-{abi}-{plat}.whl"


def zip_bytes(data: bytes) -> bytes | None:
    """The zip archive inside a cache entry: from the first local-file signature to the end of the central directory."""
    start = data.find(ZIP_SIG)
    if start < 0:
        return None
    end_rec = data.rfind(EOCD_SIG)
    if end_rec < start:
        return None
    comment_len = int.from_bytes(data[end_rec + 20:end_rec + 22], "little")
    return data[start:end_rec + 22 + comment_len]


def build_wheelhouse(house: Path) -> int:
    house.mkdir(parents=True, exist_ok=False)
    count = 0
    http = PIP_CACHE / "http-v2"
    for path in sorted(p for p in http.rglob("*") if p.is_file()) if http.is_dir() else []:
        data = path.read_bytes()
        blob = zip_bytes(data)
        if blob is None:
            continue
        try:
            with zipfile.ZipFile(io.BytesIO(blob)) as zf:
                fname = wheel_name(zf)
        except (zipfile.BadZipFile, OSError, ValueError, KeyError):
            continue
        if fname is None or (house / fname).exists():
            continue
        (house / fname).write_bytes(blob)
        count += 1
    built = PIP_CACHE / "wheels"
    for path in sorted(built.rglob("*.whl")) if built.is_dir() else []:
        dest = house / path.name
        if dest.exists():
            continue
        dest.write_bytes(path.read_bytes())
        count += 1
    return count


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    target = Path(sys.argv[1]).expanduser().resolve()
    house, venv = target / "wheelhouse", target / "venv314"
    if house.exists() or venv.exists():
        print(f"refusing: {house} or {venv} already exists; give a fresh target folder")
        return 2
    target.mkdir(parents=True, exist_ok=True)
    n = build_wheelhouse(house)
    print(f"wheelhouse: {n} wheels in {house}", flush=True)
    env = dict(os.environ, PIP_NO_INDEX="1", PIP_DISABLE_PIP_VERSION_CHECK="1")
    subprocess.run([sys.executable, "-m", "venv", str(venv)], check=True)
    py = venv / "bin" / "python"
    subprocess.run([str(py), "-m", "pip", "install", "--no-index", "--find-links", str(house), *PACKAGES],
                   check=True, env=env)
    code = ("import importlib.metadata as m, sys\n"
            f"print('python', sys.version.split()[0], sys.executable)\n"
            f"for p in {REPORT!r}:\n"
            "    print(p, m.version(p))\n")
    subprocess.run([str(py), "-c", code], check=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
