"""
Bulls and Cows game: Guess 4-digit code (no leading zero, unique digits).
Bulls=correct position, Cows=wrong position. Multi-round with stats.
Usage: python bulls_cows.py
Functions: generate_secret(), play_game(), main()
"""

import random
import time
CODE_LEN = 4


def generate_secret() -> str:
    """
    Generate a 4-digit code with no leading zero and no repeated digits.

    Returns:
        str: The generated 4-digit code.
    """
    digits = list("0123456789")
    random.shuffle(digits)
    if digits[0] == "0":
        for i in range(1, 10):
            if digits[i] != "0":
                digits[0], digits[i] = digits[i], digits[0]
                break
    return "".join(digits[:CODE_LEN])


def validate_guess(guess: str) -> list[str]:
    """
    Validate a 4-digit numeric guess for correct format and
      uniqueness without zero at first place.

    Returns:
        list: A list of error messages. Empty if the guess is valid.
    """
    errors: list[str] = []
    if not guess.isdigit():
        errors.append("Input must contain only digits.")
    if len(guess) != 4:
        errors.append("Input must be exactly 4 digits long.")
    elif guess[0] == "0":
        errors.append("Number cannot start with zero.")
    if len(set(guess)) != len(guess):
        errors.append("Digits must not be repeated.")
    return errors


def count_bulls_and_cows(secret: str, guess: str) -> tuple[int, int]:
    """
    Compare the secret code and a guess to count bulls and cows.

    Returns:
        tuple: A pair (bulls, cows) where bulls are correct digits
               in the correct position,
               and cows are correct digits in the wrong position.
    """
    bulls = sum(s == g for s, g in zip(secret, guess))
    cows = sum(g in secret for g in guess) - bulls
    return bulls, cows


def print_intro() -> None:
    """
    Print the introduction message for the Bulls and Cows game.
    """
    print("Hi there!")
    print("-----------------------------------------------")
    print("I've generated a random 4 digit number for you.")
    print("Let's play a bulls and cows game.")
    print("-----------------------------------------------")
    print("Enter a number:")
    print("-----------------------------------------------")


def format_duration(seconds: float) -> str:
    """
    Format a time duration in seconds into minutes and seconds.

    Returns:
        str: The formatted duration string.
    """
    minutes = int(seconds // 60)
    sec = int(seconds % 60)
    if minutes > 0:
        return f"{minutes} min {sec} sec"
    return f"{sec} sec"


def play_game() -> int:
    """
    Run the main Bulls and Cows game loop until the secret code is guessed.

    Returns:
        int: The number of guesses taken to win.
    """
    secret = generate_secret()
    guesses = 0
    start = time.time()
    while True:
        guess = input(">>> ").strip()
        errors = validate_guess(guess)
        if errors:
            print("Invalid input:")
            for e in errors:
                print(" -", e)
            continue
        guesses += 1
        bulls, cows = count_bulls_and_cows(secret, guess)
        if bulls == 4:
            duration = time.time() - start
            print("Correct, you've guessed the right number")
            print(f"in {guesses} guesses!")
            print(f"Time: {format_duration(duration)}")
            print("-----------------------------------------------")
            print("That's amazing!")
            return guesses

        print(
            f"{bulls} {"bull" if bulls == 1 else "bulls"}, "
            f"{cows} {"cow" if cows == 1 else "cows"}"
        )
        print("-----------------------------------------------")


def main() -> None:
    """
    Run the Bulls and Cows game with multiple rounds and display statistics.
    Tracks guesses per game and prompts to play again after each round.
    """
    stats: list[int] = []

    while True:
        print_intro()
        guesses = play_game()
        stats.append(guesses)
        print("\nGame statistics:")
        for i, g in enumerate(stats, 1):
            print(f" Game {i}: {g} guesses")
        print("-----------------------------------------------")
        again = input("Do you want to play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing! Goodbye")
            break


if __name__ == "__main__":
    main()
