"""测试执行器：统一生成 Allure/HTML/JUnit 报告。"""

from __future__ import annotations

import os
from pathlib import Path

import pytest


def main() -> int:
    root = Path(__file__).resolve().parent
    reports = root / "reports"
    reports.mkdir(parents=True, exist_ok=True)
    allure_results = reports / "allure-results"

    args = [
        "-ra",
        f"--alluredir={allure_results}",
        f"--junitxml={reports / 'junit.xml'}",
        f"--html={reports / 'report.html'}",
        "--self-contained-html",
    ]

    return pytest.main(args)


if __name__ == "__main__":
    raise SystemExit(main())
