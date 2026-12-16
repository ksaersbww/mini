import unittest

from rules import average_score, is_admitted, parse_score, validate_score, worksheet_score

class ValidateScoreTests(unittest.TestCase):
    def test_zero_score(self):
        self.assertEqual(validate_score(0), 0)
    def test_max_score(self):
        self.assertEqual(validate_score(100), 100)
    def test_negative_score(self):
        with self.assertRaises(ValueError):
            validate_score(-1)
    def test_score_above_max(self):
        with self.assertRaises(ValueError):
            validate_score(101)
    def test_float_score(self):
        with self.assertRaises(TypeError):
            validate_score(50.5)
    def test_bool_score(self):
        with self.assertRaises(TypeError):
            validate_score(True)
class ParseScoreTests(unittest.TestCase):
    def test_valid_integer_string(self):
        self.assertEqual(parse_score("85"), 85)
    def test_invalid_integer_string(self):
        with self.assertRaises(ValueError):
            parse_score("abc")
    def test_integer_above_max_string(self):
        with self.assertRaises(ValueError):
            parse_score("101")
class WorksheetScoreTests(unittest.TestCase):
    def test_score_below_pass_is_not_passed(self):
        self.assertEqual(worksheet_score(59), "не зараховано")
    def test_pass_boundary_is_passed(self):
        self.assertEqual(worksheet_score(60), "зараховано")
class AverageScoreTests(unittest.TestCase):
    def test_average_of_scores(self):
        self.assertEqual(average_score([80, 90, 100]), 90)
    def test_empty_scores_list(self):
        with self.assertRaises(ValueError):
            average_score([])
    def test_invalid_score_in_list(self):
        with self.assertRaises(ValueError):
            average_score([80, 90, 101])
class IsAdmittedTests(unittest.TestCase):
    def test_average_below_admission_is_not_admitted(self):
        self.assertEqual(is_admitted([60, 65, 70]), "не допущено")
    def test_average_at_admission_is_admitted(self):
        self.assertEqual(is_admitted([70, 70, 70]), "допущено")
    def test_maximum_average_is_admitted(self):
        self.assertEqual(is_admitted([100, 100, 100]), "допущено")
    def test_empty_scores_list_is_not_admitted(self):
        self.assertEqual(is_admitted([]), "не допущено")
        if __name__ == "__main__":
            unittest.main()
        