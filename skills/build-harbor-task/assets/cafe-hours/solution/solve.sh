#!/bin/bash
# SOLUTION=2 runs the second way. Both must be accepted.
set -euo pipefail
if [ "${SOLUTION:-1}" = "2" ]; then bash /solution/second.sh; else python3 /solution/first.py; fi
