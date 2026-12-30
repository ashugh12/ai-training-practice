#!/bin/bash
# Mistake: thinks that every shift ends on the same day.
sed 's/ % (24 \* 60)//' /solution/first.py | python3 -
