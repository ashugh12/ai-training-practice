The café on Mill Street pays its staff by the minute. Read this week's shifts in `/app/shifts.csv` and work out how many minutes each person is paid for.

- If a shift ends at an earlier time than it starts, it ends on the next day.
- A shift of more than six hours has an unpaid break of 30 minutes.
- If exactly the same row is there twice, somebody typed it twice. Count it once.

Write the result to `/app/paid_minutes.json`: one JSON object with each name as a key and the total paid minutes as a whole number, for example `{"Sam": 480}`. Everybody in the file must be in it.
