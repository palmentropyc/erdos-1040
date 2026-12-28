#!/bin/sh
# Runs the sanity check. Usage: sh run_all.sh [python]   or   PYTHON=... sh run_all.sh  (needs numpy and mpmath)
cd "$(dirname "$0")" || exit 1
PY=${1:-${PYTHON:-python3}}
mkdir -p logs
"$PY" -c 'import numpy, mpmath' || { echo "numpy and mpmath are needed"; exit 1; }
"$PY" -c "
import subprocess, sys
try:
    r = subprocess.run([sys.executable, 'code/check.py'], stdout=open('logs/check.log', 'w'), stderr=subprocess.STDOUT, timeout=900)
except subprocess.TimeoutExpired:
    sys.exit('time limit')
sys.exit(r.returncode)"
code=$?
cat logs/check.log
if [ $code -ne 0 ] || ! grep -q '^check OK$' logs/check.log; then echo "FAILED"; exit 1; fi
echo "ALL OK"
