# Mark events in a clip

**The job:** you watch short clips and write down what happens, from which moment to which moment. Listings call this video annotation, timestamping or event segmentation.

**Time:** 20 minutes

## The rules of this project

| Label | It begins | It ends |
|---|---|---|
| `pick_up` | when the hand first touches the thing | when the thing stops going up |
| `put_in` | when the hand lets go over the cup | when the thing lies still |
| `drop` | when the hand lets go, and the cup is not below | when the thing lies still |

Carrying something from one place to another is not an event.

## Do this

Open `clip.html` in your browser. It works without the internet. Mark the events, press Save, and put the new `answer.json` into this folder.

You pass an event when the label is right and your times overlap ours by 70 percent or more. With events this short, a few tenths of a second matter.

## Watch out

- Watch the whole clip once before you mark anything.
- Go to the edge of an event one step at a time. Your first guess is usually late.

## Learn more

- [Track mode, CVAT, 15 min](https://www.youtube.com/watch?v=vzaFFfRFbb8)
- [The same in a real video, 17 min](https://www.youtube.com/watch?v=4c6zFssovNY)
- [All lessons](../../docs/LESSONS.md)
