#!/bin/sh
# SPDX-License-Identifier: MIT
set -eu
cd "$(dirname "$0")"
python3 -I -S -c 'import sys
if sys.version_info < (3,10):
    raise SystemExit("Use Python 3.10+")
print("Python", sys.version.split()[0])'
lean_pin=leanprover/lean4:v4.17.0
elan run "$lean_pin" lean --version
python3 -I -S owner_audit.py
python3 -I -S benchmarks/sharing_cases.py
elan run "$lean_pin" lean proofs/ScenarioEdges.lean
cd experiments/memory
python3 -I -S late_choice.py
python3 -I -S two_requests.py
elan run "$lean_pin" lean LateChoice.lean
elan run "$lean_pin" lean TwoRequests.lean
echo "Owner audit, memory checks and three Lean files passed."
