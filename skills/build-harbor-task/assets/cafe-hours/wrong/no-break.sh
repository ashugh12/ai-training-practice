#!/bin/bash
# Mistake: forgets the unpaid break.
sed '/6 \* 60/,+1d' /solution/first.py | python3 -
