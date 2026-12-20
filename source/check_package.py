"""Check a checkout, extracted package or three loose files. No account access."""
import hashlib
import json
from pathlib import Path
import re
import sys
from zipfile import ZipFile


def check(root):
    base = root / "pet" if (root / "pet").is_dir() else root
    manifest = json.loads((base / "pet.json").read_text(encoding="utf-8"))
    readme = (root / "README.md").read_text(encoding="utf-8")
    if not re.fullmatch(r"https://chatgpt[.]com/s/sharepet_[a-zA-Z0-9_-]+", manifest["share_url"]) or manifest["share_url"] not in readme:
        raise ValueError("Missing or inconsistent ChatGPT adoption link")
    if manifest["spritesheet"] != "spritesheet.png":
        raise ValueError("Unexpected sheet filename")
    data = (base / "spritesheet.png").read_bytes()
    if hashlib.sha256(data).hexdigest() != manifest["sha256"]:
        raise ValueError("Sprite sheet SHA-256 mismatch")
    if base == root:
        return
    files = {"README.md", "pet/pet.json", "pet/spritesheet.png", "preview/index.html"}
    files.update(re.findall(r'preview/[\w./-]+[.](?:gif|png)', readme))
    for name in files:
        if not (root / name).is_file():
            raise FileNotFoundError(name)
    if (root / "source/harness").is_dir():
        with ZipFile(root / "lanshao-harness-mac.zip") as launcher:
            for name in ("README.md", "Launch.command", "index.js", "Pet.swift", "package.json", "cordis.patch.yml"):
                if launcher.read(name) != (root / "source/harness" / name).read_bytes():
                    raise ValueError(f"Stale Harness file: {name}")
            if launcher.read("spritesheet.png") != data:
                raise ValueError("Harness and ChatGPT sprites differ")
    package = root / "lanshao-pet.zip"
    if package.exists() or (root / "source").is_dir():
        with ZipFile(package) as archive:
            if sorted(archive.namelist()) != sorted(files):
                raise ValueError("Unexpected ZIP contents")
            for name in files:
                if archive.read(name) != (root / name).read_bytes():
                    raise ValueError(f"Stale ZIP entry: {name}")


if __name__ == "__main__":
    try:
        check(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1])
    except (OSError, ValueError, KeyError) as error:
        sys.exit(f"FAIL: {error}")
    print("Local package checks passed. Account installation not tested.")
