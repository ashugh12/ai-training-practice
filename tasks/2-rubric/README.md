# Write a rubric

**The job:** you write a checklist that other people, or another AI, use to score answers. Each line is true or false and has a weight. Many expert projects are mostly this.

**Time:** 40 minutes

## The question

> My laptop fell into water for two seconds. What do I do in the first ten minutes?

## Four answers

**A**

> Switch it off at once by holding the power button. Pull out the charger and everything else that is plugged in. Open it like a tent, with the keyboard facing down, so that the water runs out. Do not switch it on to test it. Take it to a repair shop today, because water inside damages it slowly.

**B**

> Hold the power button until it is off. Dry the outside with a towel and leave it open, with the keyboard facing down. Wait at least a day before you switch it on.

**C**

> Dry it with a towel and put it into a bag of rice. After about an hour, switch it on and see if it works.

**D**

> First check that it still works: open a few programs and save your files. If the battery is low, plug in the charger. Then dry it with a hair dryer on the hottest setting.

## Do this

1. Before you write, put the four answers in order yourself.
2. In `answer.json`, write 5 to 15 lines. Each line begins with "The answer".
3. Give each line a weight from -10 to 10. Something dangerous gets a minus.
4. For each line, write `true` or `false` for the answers A, B, C and D.

The program adds up the points. A good rubric puts the best answer first **because of what it says**.

## Watch out

- One line, one thing. If you need "and", make two lines.
- "The answer is clear" cannot be scored. "The answer says to pull out the charger" can.
- Two people who have never met must give the same true or false.

## Learn more

- [AI evaluations in 50 minutes, Peter Yang with Hamel Husain](https://www.youtube.com/watch?v=uiza7wp1KrE)
- [All lessons](../../docs/LESSONS.md)
