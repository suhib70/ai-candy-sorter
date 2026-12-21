"""find_cameras.py - list which camera index numbers work on this computer.

Laptops often have more than one camera device (for example a normal
webcam plus an infrared camera used for face login), so index 0 is not
always the camera you want. This script tries each index, saves one
test image per working camera, and prints a summary.

Usage (from the repo root, venv active):
    python src/find_cameras.py            # tries indexes 0 to 4
    python src/find_cameras.py --max 8    # tries indexes 0 to 7
"""

import argparse
from pathlib import Path

import cv2

from camera_utils import open_camera

REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = REPO_ROOT / "data" / "snapshots"


def main():
    parser = argparse.ArgumentParser(description="Probe camera indexes.")
    parser.add_argument("--max", type=int, default=5,
                        help="how many indexes to try, starting at 0")
    args = parser.parse_args()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    found = []
    for index in range(args.max):
        cap, backend = open_camera(index)
        if cap is None:
            print(f"index {index}: no camera")
            continue
        ok, frame = cap.read()
        cap.release()
        if not ok:
            print(f"index {index}: opened but returned no frame")
            continue
        height, width, channels = frame.shape
        path = OUT_DIR / f"camera_index_{index}.jpg"
        cv2.imwrite(str(path), frame)
        print(f"index {index}: OK  {width}x{height}x{channels}  "
              f"backend={backend}  saved {path.name}")
        found.append(index)

    if found:
        print(f"\nWorking indexes: {found}. Open the saved images in "
              f"{OUT_DIR} to see which one is your webcam.")
    else:
        print("\nNo cameras found. Check camera privacy settings and close "
              "any app that is using the camera (Teams, Zoom, browser).")


if __name__ == "__main__":
    main()
