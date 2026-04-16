"""
Structural tests — validate that all mandatory files and directories exist.

These tests are run automatically by the CI workflow (.github/workflows/classroom.yml).
They do NOT test functionality; they only verify that students have not accidentally
deleted required template files.
"""

import os
from pathlib import Path

# Root of the repository (parent of the tests/ directory)
REPO_ROOT = Path(__file__).parent.parent


def _exists(relative_path: str) -> bool:
    return (REPO_ROOT / relative_path).exists()


# ------------------------------------------------------------------ #
# Required files                                                      #
# ------------------------------------------------------------------ #

REQUIRED_FILES = [
    "README.md",
    "requirements.txt",
    ".gitignore",
    "app.py",
    "api/blockchain_client.py",
    "modules/m1_pow_monitor.py",
    "modules/m2_block_header.py",
    "modules/m3_difficulty_history.py",
    "modules/m4_ai_component.py",
    "report/README.md",
    "tests/test_structure.py",
    ".github/workflows/classroom.yml",
]

REQUIRED_DIRS = [
    "api",
    "modules",
    "report",
    "data",
    "tests",
    ".github/workflows",
]


def test_required_files_exist():
    missing = [f for f in REQUIRED_FILES if not _exists(f)]
    assert not missing, f"Missing required files: {missing}"


def test_required_directories_exist():
    missing = [d for d in REQUIRED_DIRS if not (REPO_ROOT / d).is_dir()]
    assert not missing, f"Missing required directories: {missing}"


def test_readme_has_student_sections():
    readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    required_sections = [
        "Student Name",
        "GitHub Username",
        "Module Status",
        "How to Run",
    ]
    missing = [s for s in required_sections if s not in readme]
    assert not missing, f"README.md is missing sections: {missing}"


def test_requirements_has_base_packages():
    reqs = (REPO_ROOT / "requirements.txt").read_text(encoding="utf-8").lower()
    base_packages = ["requests", "pandas", "plotly", "streamlit", "pytest"]
    missing = [p for p in base_packages if p not in reqs]
    assert not missing, f"requirements.txt is missing packages: {missing}"
