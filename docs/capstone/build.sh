#!/usr/bin/env bash
# Rebuild the CSET400C Milestone 1 and final report PDFs. Usage from the project root: bash docs/capstone/build.sh
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --disable-gpu --no-sandbox \
  --no-pdf-header-footer --virtual-time-budget=15000 \
  --print-to-pdf="$HERE/Workbench_CSET400C_Milestone_1.pdf" "file://$HERE/milestone1.html" 2>/dev/null
echo "wrote $HERE/Workbench_CSET400C_Milestone_1.pdf"

"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --disable-gpu --no-sandbox \
  --no-pdf-header-footer --virtual-time-budget=15000 \
  --print-to-pdf="$HERE/Workbench_CSET400C_Final_Report.pdf" "file://$HERE/final_report.html" 2>/dev/null
echo "wrote $HERE/Workbench_CSET400C_Final_Report.pdf"
