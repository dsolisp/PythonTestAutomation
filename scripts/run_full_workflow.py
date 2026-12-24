#!/usr/bin/env python3
"""
Integrated QA Automation Workflow Script

- Prepares environment (cleans old results, sets up directories)
- Runs all web and API tests
- Exports results for reporting
- Runs flaky test detection via pytest-history
- Prints clear output/report locations
"""

import csv
import json
import shutil
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path

# --- VIRTUAL ENVIRONMENT DETECTION ---
PROJECT_ROOT = Path(__file__).resolve().parent.parent
VENV_DIR = PROJECT_ROOT / "venv-enhanced"
VENV_PYTHON = VENV_DIR / "bin" / "python"
SETUP_SCRIPT = PROJECT_ROOT / "setup_env.sh"


def ensure_venv():
    if not VENV_PYTHON.exists():
        print(
            f"[WARN] Virtual environment not found at {VENV_PYTHON}. "
            "Running setup_env.sh...",
        )
        if not SETUP_SCRIPT.exists():
            print("[ERROR] setup_env.sh not found! Please create it.")
            sys.exit(1)
        # Run the setup script
        result = subprocess.run(
            ["bash", str(SETUP_SCRIPT)],
            check=False,
            cwd=str(PROJECT_ROOT),
        )
        if result.returncode != 0 or not VENV_PYTHON.exists():
            print("[ERROR] Failed to create virtual environment. Exiting.")
            sys.exit(1)
        print("[INFO] Virtual environment created.")


ensure_venv()

# --- CONFIGURATION ---
RESULTS_DIR = PROJECT_ROOT / "var" / "data" / "results"
REPORTS_DIR = PROJECT_ROOT / "var" / "reports"
WEB_TESTS = PROJECT_ROOT / "tests" / "web"
API_TESTS = PROJECT_ROOT / "tests" / "api"


# --- PRE-TEST: CLEANUP & SETUP ---
def clean_results():
    print("[PRE] Cleaning old reports (not results)...")
    # Do NOT delete var/data/results/ (preserve historical data)
    if not RESULTS_DIR.exists():
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    if REPORTS_DIR.exists():
        for f in REPORTS_DIR.glob("*.html"):
            f.unlink()
        for f in REPORTS_DIR.glob("*.csv"):
            f.unlink()
        for f in REPORTS_DIR.glob("*.json"):
            f.unlink()
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    print(f"[PRE] Results dir: {RESULTS_DIR}")
    print(f"[PRE] Reports dir: {REPORTS_DIR}")


def validate_environment():
    """Validate required packages are installed."""
    print("[PRE] Validating environment...")
    required_packages = [
        "selenium",
        "pytest",
        "hamcrest",
        "yaml",
        "requests",
    ]
    missing = []
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing.append(package)

    if missing:
        print(f"[ERROR] Missing packages: {', '.join(missing)}")
        print("Please sync deps: uv sync --frozen")
        sys.exit(1)
    print(f"[PRE] All {len(required_packages)} required packages found.")


# --- TEST EXECUTION ---
def run_pytest(test_path, label):
    print(f"[TEST] Running {label} tests: {test_path}")
    # Ensure results dir exists and create a timestamped json-report
    # directly in data/results
    timestamp = datetime.now(UTC).strftime("%Y%m%d_%H%M%S")
    json_file = RESULTS_DIR / f"test_results_{label}_{timestamp}.json"
    result = subprocess.run(
        [
            str(VENV_PYTHON),
            "-m",
            "pytest",
            str(test_path),
            "-v",
            "--json-report",
            f"--json-report-file={json_file}",
        ],
        check=False,
        cwd=str(PROJECT_ROOT),
    )
    if result.returncode != 0:
        print(f"[TEST] {label} tests failed. See output above.")
    else:
        print(f"[TEST] {label} tests completed successfully.")


def export_results():
    print("[POST] Exporting test results for reporting...")
    # If any json reports were created in reports/, copy them to
    # data/results for completeness.
    for f in REPORTS_DIR.glob("test_results_*.json"):
        dest = RESULTS_DIR / f.name
        shutil.copy2(f, dest)
        print(f"[POST] Exported: {dest}")

    # Also list json reports already in data/results (pytest now writes there directly)
    for f in RESULTS_DIR.glob("test_results_*.json"):
        print(f"[POST] Found result: {f}")


# --- POST-TEST: ANALYTICS & REPORTING ---
def run_analytics():
    """Export test results to CSV using stdlib csv module."""
    print("[POST] Running analytics (CSV export)...")
    try:
        # Load all results from JSON files in data/results/
        all_results = []
        for f in RESULTS_DIR.glob("*.json"):
            with open(f) as fp:
                data = json.load(fp)
                tests = data.get("tests", data.get("test_results", []))
                all_results.extend(tests)

        if all_results:
            csv_path = REPORTS_DIR / "analytics_summary.csv"
            # Get all unique keys across all results for CSV headers
            fieldnames = set()
            for result in all_results:
                if isinstance(result, dict):
                    fieldnames.update(result.keys())
            fieldnames = sorted(fieldnames)

            with open(csv_path, "w", newline="") as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                for result in all_results:
                    if isinstance(result, dict):
                        writer.writerow(result)

            print(f"[POST] Analytics CSV: {csv_path}")
        else:
            print("[POST] No test results found to analyze.")
    except (OSError, ValueError, RuntimeError) as e:
        print(f"[ERROR] Analytics failed: {e}")


def run_flaky_detection():
    # pytest-history pins pytest<8; this project targets pytest 8+.
    print(
        "[POST] Skipping pytest-history flaky detection (incompatible with pytest 8+)."
    )


def archive_old_results(max_reports=30):
    print(f"[ARCHIVE] Checking for more than {max_reports} result files to keep...")
    result_files = sorted(RESULTS_DIR.glob("*.json"), key=lambda f: f.stat().st_mtime)
    if len(result_files) > max_reports:
        to_remove = result_files[:-max_reports]
        for f in to_remove:
            f.unlink()
            print(f"[ARCHIVE] Removed old result: {f}")
    else:
        print("[ARCHIVE] No removal needed.")


# --- MAIN WORKFLOW ---
def main():
    clean_results()
    validate_environment()
    run_pytest(WEB_TESTS, "web")
    run_pytest(API_TESTS, "api")
    export_results()
    run_analytics()
    run_flaky_detection()
    archive_old_results(max_reports=30)
    print(
        "\n[COMPLETE] Full workflow finished. See var/reports/ and "
        "var/data/results/ for outputs.",
    )


if __name__ == "__main__":
    main()
