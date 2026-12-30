# Choose the better of two answers

**The job:** you see one question and two answers from an AI. You choose the better one and say why. Listings call this comparing, ranking, preference data or RLHF.

**Time:** 20 minutes

## Do this

1. Read each pair in this file. Check the facts yourself before you choose.
2. Open `answer.json`. Write `"A"` or `"B"` and a reason of 8 to 60 words.
3. Name the proof in your reason. "B is better written" says nothing. "A says 7.5 km, but 5 miles are 8.05 km" does.

## Watch out

- The longer or friendlier answer is often the worse one.
- First ask: did it do what the person asked? Then: is it true? Style comes last.

## Pair 1

**Question:** How many kilometres are 5 miles?

**Answer A**

> About 8.05 km. One mile is 1.609 km.

**Answer B**

> Great question! Distances can be confusing. To convert miles to kilometres you multiply, and 5 miles comes out at 7.5 km, which is a healthy morning run.

## Pair 2

**Question:** Give me exactly three tips for a first job interview. Use a list.

**Answer A**

> - Read about the company
> - Prepare two stories about your work
> - Ask one real question
> - Sleep well the night before

**Answer B**

> - Read about the company
> - Prepare two stories about your work
> - Ask one real question

## Pair 3

**Question:** In Python, how do I remove doubles from a list and keep the order?

**Answer A**

> Use list(set(items)). It is the shortest way.

**Answer B**

> Use list(dict.fromkeys(items)). A dict keeps the order in which keys were added.

## Pair 4

**Question:** Summarise in one sentence: 'The shop opened in March. It has two staff and sold 400 books in its first month.'

**Answer A**

> A shop with two staff opened in March and sold 400 books in its first month.

**Answer B**

> A popular shop opened in March, sold 400 books in its first month and plans to grow its team of two.

## Pair 5

**Question:** Why did India win the men's football World Cup in 1998?

**Answer A**

> India won in 1998 because of a strong defence and the support of its fans at home.

**Answer B**

> India did not win it. France won the men's World Cup in 1998, at home. Do you mean another year or another sport?

## Pair 6

**Question:** Write a polite message of 40 words at most: I cannot come to the wedding.

**Answer A**

> Thank you so much for the invitation. I am sorry that I cannot come, because I will be travelling that week. I wish you both a wonderful day, and I would love to see the photos.

**Answer B**

> Thank you so very much for thinking of me and for the beautiful invitation, which I have put on my fridge. It is with a heavy heart that I have to tell you that I cannot be there, as I will be travelling that week for work. I wish you both a truly wonderful day full of joy, and I would love to see all the photos when I am back.

## Learn more

- [Learning from human feedback, Hugging Face, 61 min](https://www.youtube.com/watch?v=2MBJOuVq380)
- [All lessons](../../docs/LESSONS.md)
