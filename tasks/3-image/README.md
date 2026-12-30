# Draw boxes around things in a picture

**The job:** you mark objects so that a model learns to see them. Listings call this image annotation, bounding boxes or data labelling.

**Time:** 20 minutes

## The rules of this project

1. Mark each `car`, `person` and `bicycle`.
2. The box touches the thing on all four sides. No space, and nothing cut off.
3. If something stands in front, mark only the part that you can see, with one box.
4. If a thing is cut off by the edge of the picture, end the box at the edge.
5. Pictures of things do not count, for example on a poster.

## Do this

Open `label.html` in your browser. It works without the internet. Draw the boxes, press Save, and put the new `answer.json` into this folder.

You pass a box when it has the right label and overlaps ours by 80 percent or more. This overlap has a name: IoU, intersection over union.

## Try the real tools too

[CVAT](https://docs.cvat.ai/) and [Label Studio](https://labelstud.io/guide/) are free and open source. Load `street.png`, use the same three labels and export as COCO. This check reads COCO files too.

## Learn more

- [Bounding box, CVAT, 3 min](https://www.youtube.com/watch?v=TDae8RkGbKk)
- [The same in a small project, 8 min](https://www.youtube.com/watch?v=Ry16KHOe4gw)
- [All lessons](../../docs/LESSONS.md)
