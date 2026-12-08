"""Run unit tests with coverage and refresh README metrics."""

from __future__ import annotations

import csv
import re
import sys
import unittest
from io import StringIO
from pathlib import Path

from coverage import Coverage

ROOT = Path(__file__).resolve().parent.parent
SOURCE_DIR = ROOT / "src"
PACKAGE_DIR = SOURCE_DIR / "legalsuffix"
TESTS_DIR = ROOT / "tests"
TEST_CASES_DIR = TESTS_DIR / "data"
README_PATH = ROOT / "README.md"
BADGE_PATTERN = re.compile(r"!\[Coverage\]\(https://img\.shields\.io/badge/coverage-\d+%25-[a-z]+\)")
BADGE_TEMPLATE = "![Coverage](https://img.shields.io/badge/coverage-{percentage}%25-{color})"
TEST_CASES_BADGE_PATTERN = re.compile(r"!\[Test cases\]\(https://img\.shields\.io/badge/test%20cases-\d+-[a-z]+\)")
TEST_CASES_BADGE_TEMPLATE = "![Test cases](https://img.shields.io/badge/test%20cases-{count}-blue)"


def coverage_color(percentage: int) -> str:
    if percentage >= 80:
        return "brightgreen"
    if percentage >= 60:
        return "yellow"
    return "red"


def count_test_cases() -> int:
    """Count CSV records stored under tests/data, excluding each header row."""
    count = 0
    for cases_path in TEST_CASES_DIR.rglob("*.csv"):
        with cases_path.open(encoding="utf-8-sig", newline="") as cases_file:
            count += sum(1 for _ in csv.DictReader(cases_file))
    return count


def run_tests_with_coverage() -> int | None:
    coverage = Coverage(source=[str(PACKAGE_DIR)], data_file=str(ROOT / ".coverage"))
    coverage.erase()
    sys.path.insert(0, str(SOURCE_DIR))

    coverage.start()
    try:
        suite = unittest.defaultTestLoader.discover(
            start_dir=str(TESTS_DIR),
            top_level_dir=str(ROOT),
        )
        result = unittest.TextTestRunner(verbosity=1).run(suite)
    finally:
        coverage.stop()
        coverage.save()

    if not result.wasSuccessful():
        return None

    return round(coverage.report(file=StringIO()))


def update_readme_badges(percentage: int, test_case_count: int) -> bool:
    readme = README_PATH.read_text(encoding="utf-8")
    coverage_badge = BADGE_TEMPLATE.format(
        percentage=percentage,
        color=coverage_color(percentage),
    )
    updated_readme, replacements = BADGE_PATTERN.subn(coverage_badge, readme, count=1)
    if replacements != 1:
        raise RuntimeError("Expected exactly one coverage badge in README.md")

    test_cases_badge = TEST_CASES_BADGE_TEMPLATE.format(count=test_case_count)
    updated_readme, replacements = TEST_CASES_BADGE_PATTERN.subn(
        test_cases_badge,
        updated_readme,
        count=1,
    )
    if replacements != 1:
        raise RuntimeError("Expected exactly one test cases badge in README.md")

    if updated_readme == readme:
        return False

    README_PATH.write_text(updated_readme, encoding="utf-8", newline="")
    return True


def main() -> int:
    percentage = run_tests_with_coverage()
    if percentage is None:
        print("Coverage badge was not updated because the unit tests failed.", file=sys.stderr)
        return 1

    test_case_count = count_test_cases()
    changed = update_readme_badges(percentage, test_case_count)
    status = "Updated" if changed else "Already current"
    print(f"{status} README badges: coverage {percentage}%, {test_case_count} test cases")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
