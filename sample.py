"""
Project 02: Number Guessing Game & Word Counter
Part 1: Number Guessing Game
Part 2: Word Counter
Part 3: Main Menu
"""

import random
import string
from collections import Counter

# ---------- Settings ----------
MAX_ATTEMPTS = 10        # how many guesses the player gets
STARTING_SCORE = 100     # score before any wrong guess
PENALTY_PER_WRONG = 10   # points lost for every wrong guess
FILE_NAME = "sample.txt"

# Part 1 (11): the best score is stored in a variable.
# None means no game has been finished yet.
best_score = None


# ---------- Part 1: Number Guessing Game ----------
def play_game():
    """Play rounds of the guessing game until the player stops."""
    global best_score

    play_again = "y"
    while play_again == "y":
        # Pick a secret number between 1 and 100
        secret_number = random.randint(1, 100)
        valid_guesses = 0     # counts every valid guess
        wrong_guesses = 0     # used for the score
        won = False

        print("\nI am thinking of a number between 1 and 100.")
        print(f"You have {MAX_ATTEMPTS} attempts.")

        # Keep going until the player wins or uses all attempts
        while valid_guesses < MAX_ATTEMPTS and not won:
            user_input = input(f"Attempt {valid_guesses + 1}/{MAX_ATTEMPTS} - Your guess: ")

            # Validate that the input is a whole number
            try:
                guess = int(user_input)
            except ValueError:
                print("Invalid input. Please enter a whole number.")
                continue  # invalid guesses are not counted

            valid_guesses += 1  # count this valid guess

            if guess > secret_number:
                print("Too high")
                wrong_guesses += 1
            elif guess < secret_number:
                print("Too low")
                wrong_guesses += 1
            else:
                print("Correct")
                won = True

        # Scoring: 100 points minus 10 points for every wrong guess
        score = STARTING_SCORE - PENALTY_PER_WRONG * wrong_guesses
        if score < 0:
            score = 0

        if won:
            print(f"You won in {valid_guesses} guess(es)!")
        else:
            print(f"Out of attempts! The number was {secret_number}.")
        print(f"Final score: {score}")

        # Update the best score
        if best_score is None or score > best_score:
            best_score = score
        print(f"Best score: {best_score}")

        # Ask the player whether to play again
        play_again = input("\nPlay again? (y/n): ").strip().lower()


# ---------- Part 2: Word Counter ----------
def count_words():
    """Read sample.txt and show word statistics."""
    try:
        # Open the file with a with block and utf-8 encoding
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            text = file.read()
    except FileNotFoundError:
        print(f"\nError: '{FILE_NAME}' was not found.")
        print("Please put it in the same folder as this program and try again.")
        return

    # Convert all text to lowercase
    text = text.lower()

    # Remove punctuation using str.translate() and string.punctuation
    text = text.translate(str.maketrans("", "", string.punctuation))

    # Split the text into individual words
    words = text.split()

    # Count word frequencies
    word_counts = Counter(words)

    # Display the 10 most common words in aligned columns
    print("\nTop 10 most common words")
    print(f"{'Word':<15}{'Count':>5}")
    print("-" * 20)
    for word, count in word_counts.most_common(10):
        print(f"{word:<15}{count:>5}")

    # Display total and unique word counts
    print(f"\nTotal words : {len(words)}")
    print(f"Unique words: {len(word_counts)}")


# ---------- Part 3: Main Menu ----------
def main():
    """Show the menu and run the chosen option."""
    while True:
        print("\n===== Main Menu =====")
        print("1. Play the Game")
        print("2. Count Words in a File")
        print("3. Quit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            play_game()
        elif choice == "2":
            count_words()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()