import unittest
from model import Period, PERIODS, BAC, analyze

class TestControls(unittest.TestCase):
    def test_known_metrics(self):
        r=analyze([Period(1,100,80,160)],1000)[0]
        self.assertAlmostEqual(r["cpi"],0.5)
        self.assertAlmostEqual(r["spi"],0.8)
        self.assertAlmostEqual(r["eac"],2000)
        self.assertEqual(r["cv"],-80)
        self.assertEqual(r["sv"],-20)
    def test_zero(self):
        r=analyze([Period(1,0,0,0)],100)[0]
        self.assertIsNone(r["cpi"])
        self.assertIsNone(r["spi"])
        self.assertIsNone(r["eac"])
    def test_invalid(self):
        with self.assertRaises(ValueError):
            analyze([Period(1,100,80,160),Period(2,90,85,180)],1000)
    def test_demo(self):
        r=analyze(PERIODS,BAC)[-1]
        self.assertLess(r["spi"],1)
        self.assertGreater(r["eac"],BAC)

if __name__=="__main__": unittest.main()
