from finance import npv, future_value, payment
import unittest
class TestFinance(unittest.TestCase):
    def test_examples(self):
        self.assertAlmostEqual(npv(.1, [-100,110]),0)
        self.assertAlmostEqual(future_value(100,.1,2),121)
        self.assertEqual(payment(100,0,10),10)
