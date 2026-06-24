import random

# List of 5 predefined words
words = ["python", "apple", "tiger", "school", "computer"]

# Randomly select a word
word = random.choice(words)

# Create blanks for the word
display = ["_"] * len(word)

# Store guessed letters
guessed_letters = []

# Maximum incorrect guesses
attempts = 6

print("🎮 Welcome to Hangman Game!")

while attempts > 0 and "_" in display:
    print("\nWord:", " ".join(display))
    print("Guessed Letters:", ", ".join(guessed_letters))
    print("Attempts Left:", attempts)

    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("⚠ Please enter a single alphabet letter.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("⚠ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check guess
    if guess in word:
        print("✅ Correct Guess!")

        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
    else:
        attempts -= 1
        print("❌ Wrong Guess!")

# Result
if "_" not in display:
    print("\n🎉 Congratulations! You guessed the word:", word)
else:
    print("\n💀 Game Over!")
    print("The word was:", word)