import csv
import json


def minutes(clock):
    hours, mins = clock.split(":")
    return int(hours) * 60 + int(mins)


with open("/app/shifts.csv", newline="") as f:
    rows = {tuple(row.values()) for row in csv.DictReader(f)}

paid = {}
for name, _date, start, end in rows:
    length = (minutes(end) - minutes(start)) % (24 * 60)
    if length > 6 * 60:
        length -= 30
    paid[name] = paid.get(name, 0) + length

with open("/app/paid_minutes.json", "w") as f:
    json.dump(paid, f, indent=2)
