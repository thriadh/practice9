import unittest
from functions import square, greet
from unittest.mock import patch
import io

class TestFunctions(unittest.TestCase):

    def test_square_valid(self):
        self.assertEqual(square(4), 16)
        self.assertEqual(square(2.5), 6.25)

    def test_square_error(self):
        with self.assertRaises(TypeError):
            square("abc")

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_greet_output(self, mock_out):
        greet("Riad")
        self.assertEqual(mock_out.getvalue().strip(), "Hello, Riad!")


if __name__ == "__main__":
    unittest.main()
