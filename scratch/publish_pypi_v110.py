import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    for folder in ("dist", "build", "it_solutions_suite.egg-info"):
        p = ROOT / folder
        if p.exists():
            shutil.rmtree(p, ignore_errors=True)

    print("1. Building sdist and wheel for it-solutions-suite v1.1.0...")
    proc_build = subprocess.run(
        [sys.executable, "-m", "build"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    if proc_build.returncode != 0:
        print("`python -m build` unavailable or failed, falling back to pip/setuptools:", proc_build.stderr)
        (ROOT / "dist").mkdir(exist_ok=True)
        subprocess.run([sys.executable, "-m", "pip", "wheel", "--no-deps", "-w", "dist", "."], cwd=str(ROOT), check=True)
    else:
        print(proc_build.stdout[-600:])

    dist_files = [str(p) for p in sorted((ROOT / "dist").glob("*"))]
    print("Built artifacts:", [Path(x).name for x in dist_files])

    print("2. Running twine check...")
    subprocess.run([sys.executable, "-m", "twine", "check", *dist_files], cwd=str(ROOT), check=True)

    vault = json.loads((ROOT / "data" / "vault" / "credentials.json").read_text(encoding="utf-8"))
    pypi_token = vault["pypi"]["token"]

    env = os.environ.copy()
    env["TWINE_USERNAME"] = "__token__"
    env["TWINE_PASSWORD"] = pypi_token

    print("3. Uploading to PyPI...")
    proc_up = subprocess.run(
        [sys.executable, "-m", "twine", "upload", "--non-interactive", *dist_files],
        cwd=str(ROOT),
        env=env,
        capture_output=True,
        text=True,
    )
    print(proc_up.stdout)
    if proc_up.returncode != 0:
        print("Upload error:", proc_up.stderr)
        sys.exit(proc_up.returncode)
    print("SUCCESS: Published it-solutions-suite v1.1.0 to PyPI!")


if __name__ == "__main__":
    main()
