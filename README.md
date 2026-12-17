# Attendance System — Face Recognition Attendance & Interview Verification

An end-to-end computer-vision project in a single Jupyter notebook. The Attendance System registers users, trains an **LBPH (Local Binary Patterns Histograms) face recognizer**, verifies identity with a **live blink check**, and records attendance to a CSV file.

> **Why a blink check?** A static photograph or phone screen can fool face matching. Requiring closed eyes for a couple of consecutive frames adds a simple liveness signal before marking someone present.

---

## Features

- 📸 **Webcam data collection** — captures cropped grayscale faces per user with duplicate-safe file numbering
- 📊 **Exploratory data analysis** — sample crops, class-balance chart, lighting histogram
- 🧠 **LBPH face recognition** — trained locally with OpenCV (`cv2.face`)
- 👁️ **Blink-based verification** — Haar eye detection + configurable frame threshold
- 🗓️ **Daily attendance CSV** — appends one verified record per person per day
- 📈 **Attendance report** — days-present bar chart and text summary
- 🧪 **Two evaluations** — 80/20 hold-out split and unseen real-world test set
- 🛡️ **Clone-ready notebook** — relative paths, missing-file/camera guards, and clear step-by-step instructions

---

## Project Structure

```text
.
├── Attendance_System_Project.ipynb  # Main notebook (run top to bottom)
├── README.md
├── requirements.txt
├── LICENSE
├── CONTRIBUTING.md
├── .gitignore
├── scripts/
│   └── check_notebook.py        # Syntax/JSON validation used by CI
├── .github/workflows/ci.yml     # GitHub Actions validation workflow
├── dataset/                     # Captured training images (git-ignored)
├── test_dataset/                # Captured test images (git-ignored)
├── trainer/                     # Trained trainer.yml model (git-ignored)
├── attendance.csv               # Attendance records (git-ignored)
└── student_profiles.json        # ID → name database (git-ignored)
```

**Runtime data is intentionally excluded from Git.** Face images are biometric data, and the trained model/attendance records are generated locally. A fresh clone starts clean; running the notebook creates these files again.

---

## Requirements

- **Python 3.10 – 3.12** (recommended)
- A working **webcam**
- A **desktop session** — live cells use `cv2.imshow`; headless servers are not supported for the webcam steps
- Internet access for the first `pip install`

> Use **`opencv-contrib-python`**, not `opencv-python`. The `cv2.face` module (LBPH) is only included in the contrib package.

---

## Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate          # Linux / macOS
# .venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# 4. Launch Jupyter from the project root
jupyter notebook Attendance_System_Project.ipynb
```

> **Important:** always start Jupyter from the repository root. The notebook resolves `dataset/`, `trainer/`, `attendance.csv`, and `student_profiles.json` relative to the current working directory.

---

## Usage

Run the notebook cells from top to bottom:

| Step | Section | What it does |
|---|---|---|
| 0 | Setup | Imports, paths, shared helpers, tunable settings |
| 1 | Data Collection | Ask for ID + name, capture 50 training images |
| 2 | Dataset EDA | Visualise samples, class balance, and lighting |
| 3 | Train LBPH Model | Train on `dataset/` and save `trainer/trainer.yml` |
| 4 | Live Attendance | Recognise faces, blink to verify, append to CSV |
| 5 | Attendance Report | Plot days present per person |
| 6 | Hold-Out Evaluation | 80/20 train/test split accuracy |
| 7 | Test Data Collection | Capture 20 fresh images per user |
| 8 | Real-World Accuracy | Evaluate on the unseen `test_dataset/` |

### First run checklist

1. Run **Step 0** — confirms libraries import and webcam helpers load.
2. Run **Step 1** — register at least one user (e.g. ID `1`, name `Alice`) and capture faces.
3. Run **Step 3** — train the model.
4. Run **Step 4** — look at the camera, wait for recognition, then **blink** to verify. Press **q** to stop. Attendance is appended to `attendance.csv`.
5. Run **Step 5** — view the attendance chart.
6. Optionally run **Step 7** (capture test images) and **Step 8** (real-world accuracy).

---

## Configuration

All tunable settings live in the **Setup** cell (Step 0):

| Variable | Default | Description |
|---|---|---|
| `CAMERA_INDEX` | `0` | Webcam index; try `1` or `2` if the default fails |
| `CONFIDENCE_THRESHOLD` | `70` | LBPH distance threshold — lower is stricter |
| `BLINK_FRAMES` | `2` | Consecutive closed-eye frames required to verify |
| `CAPTURE_IMAGES` | `50` | Training images captured per person |
| `TEST_IMAGES` | `20` | Test images captured per person |

The same `CONFIDENCE_THRESHOLD` is used by the live system and the real-world evaluation so both stay consistent.

---

## How Evaluation Works

- **Hold-out evaluation (Step 6):** splits the captured training faces 80/20 and reports how often LBPH predicts the correct user ID.
- **Real-world evaluation (Step 8):** trains only on `dataset/` and tests on fresh, unseen captures in `test_dataset/`, counting a match only when the predicted ID is correct **and** the LBPH distance is below `CONFIDENCE_THRESHOLD`.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `AttributeError: module 'cv2' has no attribute 'face'` | Install `opencv-contrib-python` and uninstall `opencv-python` if both are present. |
| `Could not open webcam at index 0` | Close other apps using the camera, check permissions, or change `CAMERA_INDEX`. |
| `cv2.error: ... The function is not implemented` on `imshow` | You are in a headless environment. Run the notebook on a machine with a desktop session. |
| `FileNotFoundError` for `trainer/trainer.yml` | Run Step 3 (Training) after collecting data. |
| Notebook cannot find `dataset/` | Restart Jupyter from the repository root, not from a subfolder. |
| `ModuleNotFoundError: No module named 'sklearn'` | Run `pip install -r requirements.txt` inside the active environment. |
| Kernel does not start | Select the **Python 3** kernel matching your virtual environment. |
| Poor recognition accuracy | Capture more varied lighting/angles, keep `CONFIDENCE_THRESHOLD` stricter, and ensure good front lighting. |

---

## Privacy & Data

- Face images and profiles are **personal/biometric data** and are git-ignored by default.
- The notebook in this repo ships with **no embedded outputs** to avoid leaking captured face images.
- Before sharing results publicly, review `attendance.csv` and `student_profiles.json` for personal names.
- If you want to publish a demo dataset, use consenting participants or synthetic faces, and update `.gitignore` accordingly.

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). CI validates the notebook JSON and compiles every code cell for syntax errors.

---

## License

This project is licensed under the [MIT License](LICENSE).
