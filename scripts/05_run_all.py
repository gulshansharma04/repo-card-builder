#!/usr/bin/env python3
"""
Step 5: Run the whole Repo Card pipeline.

This script runs the first four scripts in order.
"""

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = ROOT / "scripts"


PIPELINE = [
    "01_collect_repo_metadata.py",
    "02_clone_repos.py",
    "03_scan_repo.py",
    "04_generate_repo_card.py",
    "06_generate_quality_report.py",
]


def main():
    """Run each pipeline step with the same Python executable."""
    for script_name in PIPELINE:
        script_path = SCRIPTS_DIR / script_name
        print("")
        print(f"Running {script_name}...")

        result = subprocess.run([sys.executable, str(script_path)], cwd=str(ROOT), check=False)
        if result.returncode != 0:
            print("")
            print(f"Stopped because {script_name} failed.")
            sys.exit(result.returncode)

    print("")
    print("Done. Repo Cards are in:")
    print(str(ROOT / "output" / "repo-cards-json"))
    print(str(ROOT / "output" / "repo-cards-md"))
    print(str(ROOT / "output" / "repo-card-quality-report.md"))


if __name__ == "__main__":
    main()
