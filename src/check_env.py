"""check_env.py - Phase 0 toolkit check for the AI Candy-Sorting Robot.

Run it from the repo root with the virtual environment active:
    python src/check_env.py

It prints what Python you are really running, whether you are inside a
virtual environment, and whether every Phase 0 package is installed.
Exit code 0 means everything passed; 1 means something needs fixing.
"""

import importlib
import importlib.metadata
import platform
import shutil
import subprocess
import sys

TARGET_PYTHON = (3, 13)  # Raspberry Pi OS Trixie ships Python 3.13

# (name you type in "pip install", name you type in "import")
PACKAGES = [
    ("numpy", "numpy"),
    ("opencv-python", "cv2"),
    ("matplotlib", "matplotlib"),
    ("ipykernel", "ipykernel"),
    ("jupyterlab", "jupyterlab"),
]


def report(ok, label, detail=""):
    """Print one aligned PASS/FAIL line and return ok so we can count results."""
    tag = "PASS" if ok else "FAIL"
    print(f"  [{tag}] {label:<26} {detail}")
    return ok


def check_python():
    print("Python interpreter")
    version = sys.version_info
    found = f"{version.major}.{version.minor}.{version.micro}"
    ok_version = (version.major, version.minor) == TARGET_PYTHON
    want = f"{TARGET_PYTHON[0]}.{TARGET_PYTHON[1]}.x"
    results = [report(ok_version, "version", f"found {found}, want {want}")]

    # Inside a venv, sys.prefix points at the venv folder while
    # sys.base_prefix still points at the Python it was created from.
    in_venv = sys.prefix != sys.base_prefix
    results.append(report(in_venv, "virtual environment", sys.prefix))
    print(f"         executable: {sys.executable}")
    print(f"         platform:   {platform.system()} {platform.machine()}")
    return results


def check_packages():
    print("Packages")
    results = []
    for dist_name, import_name in PACKAGES:
        try:
            version = importlib.metadata.version(dist_name)
            importlib.import_module(import_name)
            results.append(report(True, dist_name, version))
        except importlib.metadata.PackageNotFoundError:
            results.append(report(False, dist_name, "not installed"))
        except ImportError as err:
            results.append(report(False, dist_name, f"import failed: {err}"))
    return results


def check_opencv_details():
    print("OpenCV details")
    try:
        import cv2
    except ImportError:
        return [report(False, "cv2 import", "skipped, OpenCV missing")]

    major = int(cv2.__version__.split(".")[0])
    results = [report(major == 4, "major version 4", cv2.__version__)]

    # The headless build has no window support, so cv2.imshow would fail.
    gui = "unknown"
    for line in cv2.getBuildInformation().splitlines():
        if line.strip().startswith("GUI:"):
            gui = line.split(":", 1)[1].strip()
            break
    results.append(report(gui not in ("NONE", "unknown"), "window support", gui))
    return results


def check_git():
    print("Command line tools")
    git_path = shutil.which("git")
    if git_path is None:
        return [report(False, "git", "not found on PATH")]
    out = subprocess.run(["git", "--version"], capture_output=True, text=True)
    return [report(out.returncode == 0, "git", out.stdout.strip())]


def main():
    print("=" * 64)
    print("AI Candy Sorter - Phase 0 environment check")
    print("=" * 64)
    results = []
    results += check_python()
    results += check_packages()
    results += check_opencv_details()
    results += check_git()
    passed = sum(results)
    print("-" * 64)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("Toolkit ready. Next: python src/webcam_live.py")
        return 0
    print("Fix the FAIL lines above (see 'Common errors' in the Phase 0 PDF).")
    return 1


if __name__ == "__main__":
    sys.exit(main())
