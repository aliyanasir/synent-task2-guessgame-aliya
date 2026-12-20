import random


def play_game():
    secret_number = random.randint(1, 100)
    attempts = 0

    print("Welcome to the Number Guessing Game!")
    print("I have selected a number between 1 and 100.")
    print("Can you guess it?")

    while True:
        try:
            guess = int(input("\nEnter your guess: "))
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if guess < 1 or guess > 100:
            print("Please enter a number between 1 and 100.")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too low! Try again.")

        elif guess > secret_number:
            print("Too high! Try again.")

        else:
            print("\nCongratulations! You guessed correctly!")
            print(f"The secret number was {secret_number}.")
            print(f"Total attempts: {attempts}")
            break


def main():
    while True:
        play_game()

        choice = input("\nWould you like to play again? (y/n): ").strip().lower()

        if choice == "n":
            print("Thank you for playing!")
            break

        while choice != "y":
            choice = input("Please enter y or n: ").strip().lower()

            if choice == "n":
                print("Thank you for playing!")
                return


if __name__ == "__main__":
    main()