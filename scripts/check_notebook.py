#!/usr/bin/env python3
"""Validate the main notebook: valid JSON, compile every code cell, no outputs."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOTEBOOK = ROOT / "Attendance_System_Project.ipynb"


def main() -> int:
    if not NOTEBOOK.exists():
        print(f"[ERROR] Notebook not found: {NOTEBOOK}")
        return 1

    try:
        notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        print(f"[ERROR] Invalid notebook JSON: {error}")
        return 1

    if notebook.get("nbformat") != 4:
        print(f"[ERROR] Expected nbformat 4, got {notebook.get('nbformat')}")
        return 1

    cells = notebook.get("cells", [])
    if not cells:
        print("[ERROR] Notebook has no cells")
        return 1

    errors: list[str] = []
    code_cells = 0

    for index, cell in enumerate(cells):
        if cell.get("cell_type") != "code":
            continue
        code_cells += 1
        source = "".join(cell.get("source", []))
        if not source.strip():
            continue
        try:
            compile(source, f"{NOTEBOOK.name}:cell[{index}]", "exec")
        except SyntaxError as error:
            errors.append(f"cell[{index}]: {error}")

        if any(cell.get("outputs", [])):
            errors.append(f"cell[{index}]: contains saved outputs (personal data risk)")

    if errors:
        print("[ERROR] Notebook validation failed:")
        for error in errors:
            print(f"  - {error}")
        return 1

    print(
        f"[OK] {NOTEBOOK.name}: {len(cells)} cells "
        f"({code_cells} code) validated, outputs clean."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
