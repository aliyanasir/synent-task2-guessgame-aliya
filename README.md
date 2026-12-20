# Number Guessing Game

An interactive command-line game developed using Python as part of the Python Development Internship at Synent Technologies.

The computer randomly selects a number between 1 and 100, and the player attempts to guess it using feedback provided after each incorrect guess.

## Features

- Random number generation between 1 and 100
- Multiple guessing attempts
- Too high and too low hints
- Attempt tracking
- Input validation and exception handling
- Replay functionality
- Automated unit testing

## Technologies Used

- Python 3
- random
- unittest
- unittest.mock
- Git and GitHub

## Project Structure

```text
synent-task2-guessgame-aliya/
├── guess_game.py
├── test_guess_game.py
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

Python 3 must be installed. No external dependencies are required.

### Clone the Repository

```bash
git clone https://github.com/aliyanasir/synent-task2-guessgame-aliya.git
cd synent-task2-guessgame-aliya
```

### Run the Game

```bash
python guess_game.py
```

## How to Play

1. Enter a whole number between 1 and 100.
2. Follow the hints to adjust your guesses.
3. Continue until you guess the correct number.
4. View your total number of valid attempts.
5. Enter `y` to play again or `n` to exit.

## Example Gameplay

```text
Welcome to the Number Guessing Game!
I have selected a number between 1 and 100.
Can you guess it?

Enter your guess: 50
Too low! Try again.

Enter your guess: 75
Too high! Try again.

Enter your guess: 65

Congratulations! You guessed correctly!
The secret number was 65.
Total attempts: 3

Would you like to play again? (y/n): n
Thank you for playing!
```

## Input Validation

The application handles invalid inputs, including:

- Non-numeric values
- Decimal numbers
- Numbers outside the allowed range
- Invalid replay choices

Invalid guesses do not increase the attempt counter.

## Automated Testing

The project uses Python's built-in unittest framework and
mocking techniques to test game functionality under
controlled conditions.

Run the test suite using:

```bash
python -m unittest -v
```

The test suite covers seven scenarios:

- Correct guess detection
- Too low hints
- Too high hints
- Invalid input handling
- Out-of-range input handling
- Attempt counting
- Replay functionality

## Author

**Aliya Nasir**

GitHub: [aliyanasir](https://github.com/aliyanasir)

## Internship

- Organization: Synent Technologies
- Domain: Python Development
- Task 2: Number Guessing Game