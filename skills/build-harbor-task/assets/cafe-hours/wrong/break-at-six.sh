#!/bin/bash
# Mistake: takes the break at exactly six hours too.
sed 's/length > 6/length >= 6/' /solution/first.py | python3 -
