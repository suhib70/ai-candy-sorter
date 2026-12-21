"""camera_utils.py - open a webcam the same way on Windows, macOS and Linux.

Both find_cameras.py and webcam_live.py import this file, so the camera
setup logic lives in exactly one place.
"""

import sys
import time

import cv2

# Hide OpenCV's internal warnings (for example "can't open camera by index"
# while probing). Real errors still print.
cv2.utils.logging.setLogLevel(cv2.utils.logging.LOG_LEVEL_ERROR)

# Friendly names for OpenCV's capture backends (the OS camera APIs).
BACKENDS = {
    "any": cv2.CAP_ANY,                # let OpenCV choose
    "dshow": cv2.CAP_DSHOW,            # Windows DirectShow
    "msmf": cv2.CAP_MSMF,              # Windows Media Foundation
    "avfoundation": cv2.CAP_AVFOUNDATION,  # macOS
    "v4l2": cv2.CAP_V4L2,              # Linux, including the Raspberry Pi
}


def backend_candidates(name="auto"):
    """Return the list of backends to try, best first, for this OS."""
    if name != "auto":
        return [BACKENDS[name]]
    if sys.platform.startswith("win"):
        # DirectShow usually opens in well under a second; MSMF can take longer.
        return [cv2.CAP_DSHOW, cv2.CAP_MSMF, cv2.CAP_ANY]
    if sys.platform == "darwin":
        return [cv2.CAP_AVFOUNDATION, cv2.CAP_ANY]
    return [cv2.CAP_V4L2, cv2.CAP_ANY]


def open_camera(index=0, width=640, height=480, backend="auto", warmup=5):
    """Open camera `index` and return (cap, backend_name), or (None, None).

    The resolution is a request. The camera driver may pick the closest
    size it supports, so always read back what you actually got.
    """
    for api in backend_candidates(backend):
        cap = cv2.VideoCapture(index, api)
        if not cap.isOpened():
            cap.release()
            continue
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
        # Throw away the first few frames: auto exposure needs time to settle,
        # and some cameras return black or partial frames right after opening.
        ok = False
        for _ in range(warmup):
            ok, _frame = cap.read()
            time.sleep(0.02)
        if ok:
            return cap, cap.getBackendName()
        cap.release()
    return None, None
