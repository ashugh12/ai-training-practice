def median(numbers):
    s, m = sorted(numbers), len(numbers) // 2
    return s[m] if len(s) % 2 else (s[m - 1] + s[m]) / 2
