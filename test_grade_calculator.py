import unittest

from grade_calculator import calculate_average, letter_grade


class GradeCalculatorTests(unittest.TestCase):
    def test_calculates_average(self):
        self.assertEqual(calculate_average([80, 90, 100]), 90)

    def test_maps_grade_boundaries(self):
        self.assertEqual(letter_grade(90), "A")
        self.assertEqual(letter_grade(80), "B")
        self.assertEqual(letter_grade(70), "C")
        self.assertEqual(letter_grade(60), "D")
        self.assertEqual(letter_grade(59.9), "F")

    def test_rejects_empty_scores(self):
        with self.assertRaises(ValueError):
            calculate_average([])

    def test_rejects_scores_outside_percentage_range(self):
        with self.assertRaises(ValueError):
            calculate_average([75, 101])


if __name__ == "__main__":
    unittest.main()
