"""Small helpers for sharing a bill. All money is in cents, so that nothing gets lost in rounding."""


def split_bill(total, people):
    """Gives back what each person pays, as a list."""
    if people < 1:
        raise ValueError("people must be 1 or more")
    share, left = divmod(total, people)
    return [share + 1] * left + [share] * (people - left)


def as_money(cents):
    """1234 becomes '12.34'."""
    return f"{cents // 100}.{cents % 100:02d}"


def describe(total, people):
    return ", ".join(as_money(c) for c in split_bill(total, people))
