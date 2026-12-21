# AI Candy-Sorting Robot

An interactive exhibit for the USF Engineering Expo (K-12 audience). A camera
looks down at a tray of wrapped candy and colored blocks, a YOLO object
detector running on a Raspberry Pi 5 with a Hailo-8L AI accelerator finds
each item, and a Waveshare RoArm-M2-S robot arm picks it up and drops it in
the right bin. Kids choose "Sort by Color" or "Sort by Type" with big arcade
buttons.

```
Camera Module 3 -> Raspberry Pi 5 + AI HAT+ (YOLO) -> pixel to mm (homography)
               -> JSON command over USB serial -> RoArm-M2-S -> 3 bins
Inputs: Start / Sort by Color / Sort by Type buttons, e-stop on the arm's 12 V
Output: monitor with the live camera view and labeled boxes
```

## Repository layout

| Folder       | What goes there                                         |
|--------------|---------------------------------------------------------|
| `src/`       | Python source code (scripts and modules)                |
| `notebooks/` | Jupyter notebooks for experiments and learning          |
| `data/`      | Images and labels (ignored by Git, see `data/README.md`)|
| `models/`    | Trained models (ignored by Git, see `models/README.md`) |
| `docs/`      | Notes, diagrams, test results, write-ups                |

## Laptop setup (Phase 0)

Windows (PowerShell), with Python 3.13 installed:

```powershell
py -V:3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python src/check_env.py
python src/webcam_live.py
```

macOS or Linux:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python src/check_env.py
python src/webcam_live.py
```

## Progress

| Phase | Topic                                   | Status      |
|-------|-----------------------------------------|-------------|
| 0     | Toolkit: Python, Linux, Git, VS Code    | in progress |
| 1     | Images as arrays, OpenCV basics         |             |
| 2     | Classical computer vision               |             |
| 3     | Camera geometry, pixel to mm            |             |
| 4     | Neural networks and YOLO                |             |
| 5     | Training the custom detector            |             |
| 6     | Deployment on Pi 5 + Hailo-8L           |             |
| 7     | Robot arm control                       |             |
| 8     | Camera to arm integration               |             |
| 9     | Exhibit software                        |             |
| 10    | Expo readiness                          |             |
