#!/bin/bash
# Mistake: counts the row that was typed twice.
sed 's/{tuple(row.values()) for row in csv.DictReader(f)}/[tuple(row.values()) for row in csv.DictReader(f)]/' /solution/first.py | python3 -
