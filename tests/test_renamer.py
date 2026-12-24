import tempfile
import unittest
from pathlib import Path

from renamer.core import Rules, apply, plan


def _make(files: list[str]) -> Path:
    d = Path(tempfile.mkdtemp())
    for name in files:
        (d / name).write_text("x", encoding="utf-8")
    return d


class TestPlan(unittest.TestCase):
    def test_dry_run_does_not_touch_disk(self):
        d = _make(["a.txt", "b.txt"])
        actions = plan(d, Rules(prefix="img_"))
        self.assertEqual(len(actions), 2)
        self.assertEqual(sorted(p.name for p in d.iterdir()), ["a.txt", "b.txt"])

    def test_rules_applied_to_name(self):
        d = _make(["My Photo.txt"])
        actions = plan(d, Rules(space_to_dash=True, lower=True, prefix="pic-"))
        self.assertEqual(actions[0].dst.name, "pic-my-photo.txt")

    def test_replace_rule(self):
        d = _make(["draft_v1.txt"])
        actions = plan(d, Rules(replacements=[("draft_", "final_")]))
        self.assertEqual(actions[0].dst.name, "final_v1.txt")

    def test_conflict_when_target_exists(self):
        d = _make(["a.txt", "b.txt"])
        # prefix makes both -> "x.txt" would collide; force a real existing target.
        actions = plan(d, Rules(prefix="", suffix=""))
        self.assertTrue(all(a.status == "conflict" for a in actions))

    def test_apply_renames_ok_actions(self):
        d = _make(["a.txt", "b.txt"])
        actions = plan(d, Rules(prefix="z_"))
        renamed = apply(actions)
        self.assertEqual(renamed, 2)
        self.assertEqual(sorted(p.name for p in d.iterdir()), ["z_a.txt", "z_b.txt"])


if __name__ == "__main__":
    unittest.main()
