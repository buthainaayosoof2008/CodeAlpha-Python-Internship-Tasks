import random

# List of predefined words
words = ["apple", "tiger", "chair", "water", "plant"]

# Choose a random word
secret_word = random.choice(words)

# Variables
guessed_letters = []
wrong_guesses = 0
max_wrong = 6

print("Welcome to Hangman Game!")
print("Guess the word one letter at a time.")

# Loop until game ends
while wrong_guesses < max_wrong:
    display_word = ""

    # Show guessed letters and blanks
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check if player guessed the word
    if "_" not in display_word:
        print("Congratulations! You guessed the word:", secret_word)
        break

    # Ask user for input
    guess = input("Enter a letter: ").lower()

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check if guess is correct
    if guess in secret_word:
        print("Good guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")
        print("Incorrect guesses left:", max_wrong - wrong_guesses)

# If player loses
if wrong_guesses == max_wrong:
    print("\nGame Over!")
    print("The correct word was:", secret_word)