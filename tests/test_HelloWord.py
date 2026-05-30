import io
import unittest
from unittest.mock import patch

import HelloWord


class TestHelloWord(unittest.TestCase):
    def test_add_numbers_integer(self):
        self.assertEqual(HelloWord.add_numbers(2, 3), 5)

    def test_add_numbers_float(self):
        self.assertAlmostEqual(HelloWord.add_numbers(1.5, 2.25), 3.75)

    def test_add_numbers_negative(self):
        self.assertEqual(HelloWord.add_numbers(-5, -2), -7)
        self.assertEqual(HelloWord.add_numbers(-3, 5), 2)

    @patch("builtins.input", side_effect=["4", "6"])
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_main_valid_inputs(self, mock_stdout, mock_input):
        HelloWord.main()
        self.assertIn("The addition is: 10.0", mock_stdout.getvalue().strip())

    @patch("builtins.input", side_effect=["foo", "2"])
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_main_invalid_input(self, mock_stdout, mock_input):
        HelloWord.main()
        self.assertIn("Please enter valid numeric values.", mock_stdout.getvalue().strip())


if __name__ == "__main__":
    unittest.main()