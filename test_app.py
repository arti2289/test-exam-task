import unittest
import app


class TestExamApp(unittest.TestCase):

    def setUp(self):
        self.app = app

    def test_sum_positive(self):
        self.assertEqual(self.app.calculate_sum(1), 2)
        self.assertEqual(self.app.calculate_sum(3), 12)
        self.assertEqual(self.app.calculate_sum(5), 30)

    def test_sum_boundary_zero(self):
        self.assertEqual(self.app.calculate_sum(0), 0)

    @unittest.expectedFailure
    def test_sum_expected_failure(self):
        self.assertEqual(self.app.calculate_sum(3), 99)

    def test_sum_exceptions(self):
        with self.assertRaises(ValueError):
            self.app.calculate_sum(-3)

    def tearDown(self):
        pass


if __name__ == "__main__":
    unittest.main()