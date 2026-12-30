#!/bin/bash
# Mistake: writes hours, not minutes.
sed 's/json.dump(paid/json.dump({k: v \/ 60 for k, v in paid.items()}/' /solution/first.py | python3 -
