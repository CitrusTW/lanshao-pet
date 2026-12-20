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
    rows = [line.split("|") for line in readme.splitlines() if line.startswith("| <img ")]
    states = ["idle", "running-right", "running-left", "waving", "jumping", "failed", "waiting", "running", "review"]
    if ([row[3].strip(" `") for row in rows] != states
            or [int(row[4]) for row in rows] != manifest["frames_per_row"]
            or "Sharingan" not in rows[3][2] or "Wave" not in rows[4][2]):
        raise ValueError("README animation table disagrees with ChatGPT slot mapping")
    if base == root:
        return
    files = {"README.md", "pet/pet.json", "pet/spritesheet.png", "preview/index.html"}
    files.update(re.findall(r'preview/[\w./-]+[.](?:gif|png)', readme))
    for name in files:
        if not (root / name).is_file():
            raise FileNotFoundError(name)
    if (root / "source/harness").is_dir():
        with ZipFile(root / "lanshao-deepseek.zip") as browser:
            for name in ("README.md", "manifest.json", "pet.js"):
                if browser.read(name) != (root / "source/deepseek" / name).read_bytes():
                    raise ValueError(f"Stale Chrome file: {name}")
            if browser.read("spritesheet.png") != (root / "source/harness/spritesheet.png").read_bytes():
                raise ValueError("Stale Chrome sprite sheet")
        with ZipFile(root / "lanshao-harness.zip") as launcher:
            guide = (root / "README-DeepSeek.md").read_text(encoding="utf-8")
            if "README-DeepSeek.md" not in readme or launcher.read("README-DeepSeek.md") != guide.encode():
                raise ValueError("Missing or outdated DeepSeek guide")
            pictures = re.findall(r'src="(preview/stills/[\w-]+[.]png)"', guide)
            if len(set(pictures)) != 9:
                raise ValueError("Expected nine Harness previews")
            for name in pictures:
                if launcher.read(name) != (root / name).read_bytes():
                    raise ValueError(f"Stale Harness preview: {name}")
            for name in ("README.md", "Launch.command", "Launch.cmd", "local.patch.yml", "windows.js", "Pet.cs", "index.js", "Pet.swift", "package.json", "cordis.patch.yml"):
                if launcher.read(name) != (root / "source/harness" / name).read_bytes():
                    raise ValueError(f"Stale Harness file: {name}")
            if launcher.read("spritesheet.png") != (root / "source/harness/spritesheet.png").read_bytes():
                raise ValueError("Stale Harness sprite sheet")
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
