import random

# Predefined list of words
words = ["python", "django", "coding", "laptop", "github"]

# Choose a random word
word = random.choice(words)
guessed_letters = []
wrong_guesses = 0
max_wrong = 6

print("🎯 Welcome to Hangman!")
print("Guess the word, one letter at a time.")

while wrong_guesses < max_wrong:
    # Display current word status
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word.strip())
    print(f"Wrong guesses left: {max_wrong - wrong_guesses}")

    # Check win condition
    if "_" not in display_word:
        print("🎉 Congratulations! You guessed the word correctly.")
        break

    guess = input("Enter a letter: ").lower()

    # Validation
    if len(guess) != 1 or not guess.isalpha():
        print("⚠️ Please enter a single alphabet letter.")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess not in word:
        wrong_guesses += 1
        print("❌ Wrong guess!")

# Loss condition
if wrong_guesses == max_wrong:
    print("\n💀 Game Over!")
    print("The word was:", word)
    