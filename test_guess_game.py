import unittest
from unittest.mock import patch
from io import StringIO

from guess_game import play_game, main


class TestGuessGame(unittest.TestCase):

    def run_game(self, guesses):
        with patch("random.randint", return_value=50):
            with patch("builtins.input", side_effect=guesses):
                with patch("sys.stdout", new_callable=StringIO) as output:
                    play_game()
                    return output.getvalue()

    def test_correct_guess(self):
        output = self.run_game(["50"])
        self.assertIn("Congratulations!", output)
        self.assertIn("Total attempts: 1", output)

    def test_too_low(self):
        output = self.run_game(["25", "50"])
        self.assertIn("Too low!", output)

    def test_too_high(self):
        output = self.run_game(["75", "50"])
        self.assertIn("Too high!", output)

    def test_invalid_input(self):
        output = self.run_game(["abc", "50"])
        self.assertIn("Invalid input.", output)
        self.assertIn("Total attempts: 1", output)

    def test_out_of_range(self):
        output = self.run_game(["0", "101", "50"])
        self.assertIn("between 1 and 100.", output)
        self.assertIn("Total attempts: 1", output)

    def test_attempt_counter(self):
        output = self.run_game(["20", "80", "50"])
        self.assertIn("Total attempts: 3", output)

    def test_replay(self):
        with patch("random.randint", side_effect=[50, 75]):
            with patch("builtins.input", side_effect=["50", "y", "75", "n"]):
                with patch("sys.stdout", new_callable=StringIO) as output:
                    main()
                    result = output.getvalue()
                    self.assertEqual(result.count("Congratulations!"), 2)
                    self.assertIn("Thank you for playing!", result)


if __name__ == "__main__":
    unittest.main()