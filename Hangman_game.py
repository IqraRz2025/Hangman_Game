import random

def hangman():
    # Predefined word list
    words = ["python", "apple", "chair", "school", "guitar"]
    word = random.choice(words)  # Randomly choose a word
    guessed = ["_"] * len(word)  # Display word as underscores
    attempts = 6  # Limit incorrect guesses
    guessed_letters = []  # Track guessed letters

    print("Welcome to Hangman!")
    print("You have 6 incorrect guesses. Good luck!")

    while attempts > 0 and "_" in guessed:
        print("\nWord:", " ".join(guessed))
        print("Guessed letters:", " ".join(guessed_letters))
        guess = input("Guess a letter: ").lower()

        if not guess.isalpha() or len(guess) != 1:
            print("Please enter a single valid letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print(f"Good job! '{guess}' is in the word.")
            for i, letter in enumerate(word):
                if letter == guess:
                    guessed[i] = guess
        else:
            attempts -= 1
            print(f"Wrong guess! '{guess}' is not in the word.")
            print(f"Attempts left: {attempts}")

    # Game Over
    if "_" not in guessed:
        print("\nCongratulations! You guessed the word:", word)
    else:
        print("\nGame Over! The word was:", word)

# Run the game
hangman()
