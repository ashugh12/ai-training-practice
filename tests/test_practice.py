"""Each perfect answer must score 100, and no untouched task may pass."""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))
from checks import CHECKS, Bad, iou  # noqa: E402

KEY = ROOT / "key"


class Practice(unittest.TestCase):
    def test_every_task_has_a_check_a_guide_and_a_perfect_answer(self):
        names = {p.name for p in (ROOT / "tasks").iterdir() if p.is_dir()}
        self.assertEqual(names, set(CHECKS))
        for n in names:
            self.assertTrue((ROOT / "tasks" / n / "README.md").exists(), n)
            self.assertTrue((ROOT / "tests/good" / n).exists(), n)

    def test_perfect_answers_score_100(self):
        for n, f in CHECKS.items():
            with self.subTest(n):
                self.assertEqual([t for ok, t in f(ROOT / "tests/good" / n, KEY) if not ok], [])

    def test_untouched_tasks_do_not_pass(self):
        for n, f in CHECKS.items():
            with self.subTest(n):
                points = f(ROOT / "tasks" / n, KEY)
                self.assertLess(sum(ok for ok, _ in points) / len(points), 0.7)

    def test_nonsense_gets_a_kind_message(self):
        for n in ("1-compare", "3-image", "4-video", "8-trading"):
            with tempfile.TemporaryDirectory() as d, self.subTest(n):
                Path(d, "answer.json").write_text("{oops", encoding="utf-8")
                with self.assertRaises(Bad):
                    CHECKS[n](Path(d), KEY)

    def test_lazy_answers_do_not_pass(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "answer.json").write_text(json.dumps({str(i): {"pick": "B", "reason": "This one is better written and more detailed than the other one."} for i in range(1, 7)}), encoding="utf-8")
            points = CHECKS["1-compare"](Path(d), KEY)
            self.assertLessEqual(sum(ok for ok, _ in points), 3)

    def test_a_coco_file_works_too(self):
        boxes = json.loads((ROOT / "tests/good/3-image/answer.json").read_text())
        ids = {"car": 1, "person": 2, "bicycle": 3}
        coco = {"categories": [{"id": i, "name": n} for n, i in ids.items()], "annotations": [{"category_id": ids[b["label"]], "bbox": b["box"]} for b in boxes]}
        with tempfile.TemporaryDirectory() as d:
            Path(d, "answer.json").write_text(json.dumps(coco), encoding="utf-8")
            self.assertTrue(all(ok for ok, _ in CHECKS["3-image"](Path(d), KEY)))

    def test_iou(self):
        self.assertEqual(iou([0, 0, 10, 10], [0, 0, 10, 10]), 1)
        self.assertEqual(iou([0, 0, 10, 10], [20, 0, 10, 10]), 0)
        self.assertAlmostEqual(iou([0, 0, 10, 10], [5, 0, 10, 10]), 1 / 3)

    def test_the_program_starts(self):
        out = subprocess.run([sys.executable, str(ROOT / "practise.py")], capture_output=True, text=True, check=True).stdout
        self.assertEqual(len(re.findall(r"^  \d  ", out, re.M)), len(CHECKS))

    def test_links_inside_the_repository_work(self):
        for f in [*ROOT.glob("*.md"), *ROOT.glob("docs/*.md"), *ROOT.glob("tasks/*/README.md")]:
            for link in re.findall(r"\]\((?!https?:)([^)#]+)", f.read_text(encoding="utf-8")):
                self.assertTrue((f.parent / link).exists(), f"{f.name}: {link}")


if __name__ == "__main__":
    unittest.main()
