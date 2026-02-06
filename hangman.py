import random

words = ["apple", "mango", "grape", "peach", "melon"]

word = random.choice(words)
display = ["_"] * len(word)

chances = 6

print("Welcome to Hangman Game")

while chances > 0 and "_" in display:

    print("\nWord:", " ".join(display))

    guess = input("Enter a letter: ").lower()

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
    else:
        chances -= 1
        print("Wrong guess!")

    print("Chances left:", chances)

if "_" not in display:
    print("Congratulations! You guessed the word:", word)
else:
    print("Game Over! The word was:", word)
