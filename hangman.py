import random

words = ["python", "apple", "banana", "grapes", "orange"]

word = random.choice(words)

guessed_letters = []
incorrect_guesses = 0
max_guesses = 6

display = ["_"] * len(word)

print("Welcome to Hangman Game")

while incorrect_guesses < max_guesses and "_" in display:
    print("\nWord:", " ".join(display))
    print("Incorrect guesses left:", max_guesses - incorrect_guesses)

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Enter only one letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed this letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
        print("Correct guess!")
    else:
        incorrect_guesses += 1
        print("Wrong guess!")

if "_" not in display:
    print("\nCongratulations! You guessed the word:", word)
else:
    print("\nGame Over! The word was:", word)
