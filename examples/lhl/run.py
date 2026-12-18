"""Compile the opt-in LHL pilot using its pinned Lake Git dependency."""
import hashlib
import json
from pathlib import Path
import subprocess

PIN = "1cd8c69c00f9295cbe2bd82861cafbd2684ea480"


def main():
    root = Path(__file__).resolve().parent
    # Lake fetches missing packages from the committed manifest, without a sibling checkout.
    subprocess.run(["lake", "--keep-toolchain", "env", "true"], cwd=root, check=True)
    manifest = json.loads((root / "lake-manifest.json").read_text())
    package = next(p for p in manifest["packages"] if p["name"] == "LHL")
    if package["type"] != "git" or package["rev"] != PIN:
        raise SystemExit("LHL manifest must pin " + PIN)
    dependency = root / manifest["packagesDir"] / package["name"]
    def git(*args):
        return subprocess.check_output(["git", "-C", str(dependency), *args], text=True).strip()
    if git("rev-parse", "HEAD") != PIN or git("status", "--porcelain"):
        raise SystemExit("Lake-managed LHL checkout must be clean at " + PIN)
    print("LHL revision:", PIN, flush=True)
    print("toolchain:", (root / "lean-toolchain").read_text().strip(), flush=True)
    print("pilot sha256:", hashlib.sha256((root / "Pilot.lean").read_bytes()).hexdigest(), flush=True)
    subprocess.run(["lake", "build", "Pilot"], cwd=root, check=True)
    subprocess.run(["lake", "env", "lean", "Pilot.lean"], cwd=root, check=True)


if __name__ == "__main__":
    main()
