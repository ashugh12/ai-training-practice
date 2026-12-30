#!/bin/bash
# The same result without Python: sort -u drops the double row, awk does the sums.
set -euo pipefail
tail -n +2 /app/shifts.csv | sort -u | awk -F'[,:]' '
  { m = ($5 * 60 + $6) - ($3 * 60 + $4); if (m < 0) m += 1440; if (m > 360) m -= 30; paid[$1] += m }
  END { printf "{"; for (n in paid) { printf "%s\"%s\": %d", sep, n, paid[n]; sep = ", " } print "}" }
' > /app/paid_minutes.json
