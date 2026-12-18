"""Compile the external LHL example without modifying its checkout."""
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

PIN = "1cd8c69c00f9295cbe2bd82861cafbd2684ea480"


def main():
    root = Path(sys.argv[1]).resolve()
    def git(*args):
        return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()
    if git("rev-parse", "HEAD") != PIN or git("status", "--porcelain"):
        raise SystemExit("LHL checkout must be clean at " + PIN)
    pilot = Path(__file__).with_name("Pilot.lean")
    print("LHL revision:", PIN, flush=True)
    print("toolchain:", (root / "lean-toolchain").read_text().strip(), flush=True)
    print("pilot sha256:", hashlib.sha256(pilot.read_bytes()).hexdigest(), flush=True)
    with tempfile.TemporaryDirectory(prefix="lhl-pilot-") as tmp:
        work = Path(tmp) / "LHL"
        shutil.copytree(root, work, ignore=shutil.ignore_patterns(".git", ".lake"))
        shutil.copy2(pilot, work / "Pilot.lean")
        subprocess.run(["lake", "build", "LHL.WP.Example", "LHL.WP.WPSoundAndComplete"], cwd=work, check=True)
        subprocess.run(["lake", "env", "lean", "Pilot.lean"], cwd=work, check=True)


if __name__ == "__main__":
    main()
