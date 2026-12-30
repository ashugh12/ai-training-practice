#!/bin/bash
APP="${APP:-/app}"
awk '{print $4}' "$APP/app.log" | sort | uniq -c | sort -rn | head -1 | awk '{print $2}' > "$APP/result.txt"
