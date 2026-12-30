# Check an AI that talks about trades

**The job:** finance projects ask people who trade to check what an AI says about numbers and decisions. You need exact sums, and you need to keep what you knew **then** apart from what you know **now**.

**Time:** 40 minutes. All companies and prices here are made up. This is practice in checking, not advice about money.

## The file

`trades.csv` holds the trades of one small account. Each symbol was bought once, and most were sold again. The result of a trade is (sell price - buy price) x quantity, minus both fees. A trade that is still open has no result yet, but its fee is already paid.

## What the AI wrote

1. The account made its best single result with VELA.
2. ORLA was a small win, because it was sold for more than it was bought.
3. The loss on KITE is larger than the wins on NIMB and PIKE together.
4. More than half of the closed trades won.
5. MOSS lost money, because it was never sold.
6. Without fees, the closed trades together would have made exactly 12.00 more.

## Do this

In `answer.json`:

1. **numbers:** work them out from the file. Use a sheet, or write a few lines of code. For `fees`, add up every fee in the file.
2. **claims:** write `true` or `false` for each sentence of the AI.
3. **explain:** choose one row of the file. Pretend it was your trade. Write why you did it, **with only what you could know on that day**. Then, apart from that, write what you think today.

## Before you do this for real

Some listings pay for your own full trading history. That is personal data about your money. Read who gets it, for how long and if you can take it back, before you say yes.
