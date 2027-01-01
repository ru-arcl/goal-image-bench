import unittest
from unittest.mock import patch

from scipy.spatial.transform import Rotation

import score


def pose(mm=0, angle=0, axis="x"):
    return [0, 0, mm / 1000, *Rotation.from_euler(axis, angle, degrees=True).as_quat()]


class Record(list):
    first = property(lambda self: self[0])
    last = property(lambda self: self[-1])


class TestScore(unittest.TestCase):
    def test_quality(self):
        for d, a, q in [(0, 0, 1), (5, 5, 1), (15, 5, .84), (4, 10, 8/9),
                        (15, 10, .84 * 8/9), (30, 0, 0), (0, 20, 0),
                        (31, 0, 0), (0, 21, 0), (0, 90, 0), (0, 180, 0)]:
            with self.subTest(d=d, a=a):
                self.assertAlmostEqual(score.quality("a", pose(d, a), pose()), q)
        self.assertGreater(score.quality("a", pose(29.999, 19.999), pose()), 0)

    def test_symmetry(self):
        for name, rule in score.SYMMETRY.items():
            with self.subTest(name=name):
                axis = "y" if rule.endswith("_y") else "z"
                angle = 180 if rule.startswith(("C", "D")) else 71
                self.assertEqual(score.quality(name, pose(0, angle, axis), pose()), 1)
                self.assertEqual(score.quality(name, pose(0, 90), pose()), 0)
                flip = int(rule in ("line_z", "D2_z"))
                self.assertEqual(score.quality(name, pose(0, 180), pose()), flip)
                if rule == "C2_y":
                    self.assertEqual(score.quality(name, pose(0, 180, "z"), pose()), 0)
                if rule == "D2_z":
                    self.assertEqual(score.quality(name, pose(0, 180, "y"), pose()), 1)

    def test_same_assets(self):
        names = score.INTERCHANGEABLE
        if names:
            goal = {k: pose(i * 70) for i, k in enumerate(names)}
            rotated = dict(zip(names, (goal[k] for k in names[1:] + names[:1])))
            self.assertEqual(score.layout(rotated, goal, set(names))[0], 1)
            q, _ = score.layout(rotated, goal, set(names[1:]))
            self.assertEqual(q, (len(names) - 1) / len(names))

    def test_assignment(self):
        with patch.object(score, "INTERCHANGEABLE", ("a", "b")):
            goal = {"a": pose(), "b": pose(28)}
            self.assertEqual(score.layout({"a": pose(28), "b": pose()}, goal, set(goal))[0], 1)
            # Two in tolerance beat one perfect placement.
            q, points = score.layout({"a": pose(), "b": pose(-28)}, goal, set(goal))
            self.assertTrue(all(x > 0 for x in points.values()))
            self.assertLess(q, 0.5)

    def test_release_and_normalization(self):
        goal = {k: pose() for k in "abc"}
        history = Record([dict(seconds=0, poses=dict(goal, a=pose(50), b=pose(50)), contacts=[])])
        goals = {"goal": goal}
        self.assertEqual(score.score(history, goals)["progress"], 0)
        for i in range(13):
            history.append(dict(seconds=1 + i/30, poses=goal.copy(), contacts=[]))
        self.assertEqual(score.score(history, goals)["progress"], 1)
        history[-1]["contacts"] = [{"bodies": ("panda_hand", "a")}]
        self.assertEqual(score.score(history, goals)["objects"]["a"], 0)
        history[-1]["contacts"] = []
        history[1]["contacts"] = [{"bodies": ("a", "panda_panda_leftfinger")}]
        self.assertAlmostEqual(score.score(history, goals)["progress"], .5)
        history[5]["poses"]["b"] = pose(1.6)
        self.assertEqual(score.score(history, goals)["progress"], 0)
        history[5]["poses"]["b"] = pose(0, 3)
        self.assertEqual(score.score(history, goals)["progress"], 0)
        history[5]["poses"]["b"] = pose(0, 360)
        self.assertAlmostEqual(score.score(history, goals)["progress"], .5)


if __name__ == "__main__":
    unittest.main()
