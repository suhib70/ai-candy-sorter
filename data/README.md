# data/

Images and labels for the candy and block detector live here.

Git ignores everything in this folder except this README, because image
datasets are large (hundreds of megabytes) and Git is built for text.
The dataset itself will be stored in Roboflow or a shared drive (decided in
Phase 5), and this README will say where.

Planned layout:

- `snapshots/` - quick test images from `webcam_live.py` and `find_cameras.py`
- `raw/` - photos captured under the real exhibit lighting (Phase 5)
- `labeled/` - YOLO format images and label files (Phase 5)
