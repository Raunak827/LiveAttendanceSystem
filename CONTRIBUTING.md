# Contributing

Thanks for considering a contribution to Attendance System!

## Getting started

1. Fork the repository and create a feature branch:
   ```bash
   git checkout -b feature/my-improvement
   ```
2. Set up the environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. Make your changes in `Attendance_System_Project.ipynb` (or supporting files).
4. Validate the notebook before committing:
   ```bash
   python scripts/check_notebook.py
   ```
5. Clear notebook outputs before committing so no personal face images or local paths are published:
   ```bash
   jupyter nbconvert --clear-output --inplace Attendance_System_Project.ipynb
   ```
6. Commit with a clear message and open a pull request.

## Guidelines

- Keep all paths relative to the project root; do not hardcode absolute paths.
- Do not commit personal data: `dataset/`, `test_dataset/`, `trainer/`, `attendance.csv`, and `student_profiles.json` are git-ignored.
- Keep code cells self-contained and runnable from top to bottom.
- Update the README if you change setup steps, settings, or usage.
