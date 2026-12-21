"""webcam_live.py - Phase 0 milestone: show the live webcam feed.

Usage (from the repo root, venv active):
    python src/webcam_live.py
    python src/webcam_live.py --camera 1 --width 1280 --height 720

Keys while the window is focused:
    q or Esc   quit
    s          save a snapshot to data/snapshots/
    m          mirror the image on/off
"""

import argparse
import time
from datetime import datetime
from pathlib import Path

import cv2

from camera_utils import BACKENDS, open_camera

WINDOW = "AI Candy Sorter - Phase 0 live feed (q to quit)"
REPO_ROOT = Path(__file__).resolve().parent.parent
SNAPSHOT_DIR = REPO_ROOT / "data" / "snapshots"
MAX_FAILED_READS = 30   # about one second of missing frames at 30 FPS
FPS_ALPHA = 0.1         # smoothing factor for the FPS display (0 < alpha <= 1)


def parse_args():
    parser = argparse.ArgumentParser(description="Show the live webcam feed.")
    parser.add_argument("--camera", type=int, default=0, help="camera index")
    parser.add_argument("--width", type=int, default=640)
    parser.add_argument("--height", type=int, default=480)
    parser.add_argument("--backend", default="auto",
                        choices=["auto"] + list(BACKENDS))
    parser.add_argument("--mirror", action="store_true",
                        help="start with the image mirrored like a selfie")
    return parser.parse_args()


def draw_overlay(frame, fps, mirrored):
    """Write status text on the frame in place (white text, black outline)."""
    height, width = frame.shape[:2]
    lines = [
        f"{width}x{height}  {fps:5.1f} FPS  mirror={'on' if mirrored else 'off'}",
        "q/Esc quit   s snapshot   m mirror",
    ]
    for i, text in enumerate(lines):
        org = (10, 25 + 25 * i)  # (x, y) in pixels, origin at the top left
        cv2.putText(frame, text, org, cv2.FONT_HERSHEY_SIMPLEX, 0.6,
                    (0, 0, 0), 4, cv2.LINE_AA)        # thick black outline
        cv2.putText(frame, text, org, cv2.FONT_HERSHEY_SIMPLEX, 0.6,
                    (255, 255, 255), 1, cv2.LINE_AA)  # thin white text


def save_snapshot(frame):
    SNAPSHOT_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = SNAPSHOT_DIR / f"snap_{stamp}.jpg"
    cv2.imwrite(str(path), frame)
    print(f"saved {path}")


def main():
    args = parse_args()
    cap, backend = open_camera(args.camera, args.width, args.height,
                               args.backend)
    if cap is None:
        print(f"Could not open camera {args.camera}. "
              "Run python src/find_cameras.py to list working indexes.")
        return 1

    actual_w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    actual_h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    print(f"Camera {args.camera} open via {backend}: asked for "
          f"{args.width}x{args.height}, got {actual_w}x{actual_h}")

    cv2.namedWindow(WINDOW, cv2.WINDOW_NORMAL)  # NORMAL = user can resize it
    mirrored = args.mirror
    fps = 0.0
    failed_reads = 0
    last_time = time.perf_counter()

    try:
        while True:
            ok, frame = cap.read()      # frame is a NumPy array (H x W x 3)
            if not ok:
                failed_reads += 1
                if failed_reads >= MAX_FAILED_READS:
                    print("Camera stopped sending frames. Exiting.")
                    break
                continue
            failed_reads = 0

            now = time.perf_counter()
            dt = now - last_time
            last_time = now
            if dt > 0:
                instant_fps = 1.0 / dt
                # Exponential moving average: a first order IIR low pass filter
                # y[n] = alpha * x[n] + (1 - alpha) * y[n - 1]
                fps = instant_fps if fps == 0 else (
                    FPS_ALPHA * instant_fps + (1 - FPS_ALPHA) * fps)

            if mirrored:
                frame = cv2.flip(frame, 1)  # 1 = flip around the vertical axis
            display = frame.copy()      # draw text on a copy, keep frame clean
            draw_overlay(display, fps, mirrored)
            cv2.imshow(WINDOW, display)

            key = cv2.waitKey(1) & 0xFF  # also lets the window redraw itself
            if key in (ord("q"), 27):    # 27 is the Esc key
                break
            if key == ord("s"):
                save_snapshot(frame)     # saves the clean frame, no text
            if key == ord("m"):
                mirrored = not mirrored
            # Stop if the user closed the window with the X button.
            if cv2.getWindowProperty(WINDOW, cv2.WND_PROP_VISIBLE) < 1:
                break
    finally:
        cap.release()            # free the camera so other apps can use it
        cv2.destroyAllWindows()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
