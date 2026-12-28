import sys
from pathlib import Path
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from score_learning import summarize

class ScoreTests(unittest.TestCase):
    def row(self, phase="baseline", item="1", correct="1", confidence="0.8", condition="guided", session="S1"):
        return dict(phase=phase,item=item,correct=correct,confidence=confidence,condition=condition,session=session)
    def test_accuracy_and_brier(self):
        v=summarize([self.row(), self.row(item="2",correct="0",confidence="0.2")])["phases"]["guided","baseline"]
        self.assertEqual(v["accuracy"],0.5)
        self.assertAlmostEqual(v["brier"],0.04)
    def test_paired_change(self):
        v=summarize([self.row(correct="0"), self.row(phase="delayed"), self.row(session="S2")])["delayed_changes"]["guided"]
        self.assertEqual(v,dict(paired_sessions=1,incomplete_sessions=1,mean_change=1))
    def test_duplicate(self):
        with self.assertRaises(ValueError): summarize([self.row(),self.row()])
    def test_invalid(self):
        for x in ("nan", "1.5", "-0.2"):
            with self.subTest(x=x), self.assertRaises(ValueError): summarize([self.row(confidence=x)])
    def test_condition_mismatch(self):
        with self.assertRaises(ValueError): summarize([self.row(),self.row(phase="delayed",condition="direct")])
    def test_empty(self):
        with self.assertRaises(ValueError): summarize([])

if __name__ == "__main__": unittest.main()
