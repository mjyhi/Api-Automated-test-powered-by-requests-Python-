#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

mkdir -p reports logs reports/allure-results

pytest -ra --alluredir=reports/allure-results --junitxml=reports/junit.xml --html=reports/report.html --self-contained-html

if command -v allure >/dev/null 2>&1; then
  allure generate reports/allure-results -o reports/allure-report --clean
fi
