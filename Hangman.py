import random
words = ["apple", "mango", "grape", "peach", "lemon"]

word = random.choice(words)

guessed_word = ["_"] * len(word)

guessed_letters = []
max_guesses = 6
wrong_guesses = 0

print("🎯 Welcome to Hangman!")
print("Guess the word letter by letter.")
print("You have", max_guesses, "wrong guesses allowed.\n")

# Game loop
while wrong_guesses < max_guesses and "_" in guessed_word:
    print("Word:", " ".join(guessed_word))
    print("Guessed letters:", " ".join(guessed_letters))
    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter a single valid letter.\n")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("✅ Correct guess!\n")
        # Reveal all occurrences of guessed letter
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
    else:
        wrong_guesses += 1
        print("❌ Wrong guess! Remaining chances:", max_guesses - wrong_guesses, "\n")

# End of game
if "_" not in guessed_word:
    print("🎉 Congratulations! You guessed the word:", word)
else:
    print("😢 You ran out of chances! The word was:", word)
