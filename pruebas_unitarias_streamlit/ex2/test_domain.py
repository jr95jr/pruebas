import unittest
from domain import reorder_point

class TestROP(unittest.TestCase):

    def test_typical(self):
        # expected per problem statement: 124 for (50,2,10,1.65)
        self.assertEqual(reorder_point(50, 2, 10, 1.65), 124)

    def test_lead_time_decimal(self):
        # per statement: (40,2.2,8,1.65) -> 143
        self.assertEqual(reorder_point(40, 2.2, 8, 1.65), 143)

    def test_zero_demand(self):
        # (0,3.5,12,1.96) -> 48
        self.assertEqual(reorder_point(0, 3.5, 12, 1.96), 48)

    def test_sigma_zero(self):
        # (30,1.2,0,1.65) -> 60
        self.assertEqual(reorder_point(30, 1.2, 0, 1.65), 60)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            reorder_point(-1, 2, 3, 1.65)

if __name__ == '__main__':
    unittest.main()
