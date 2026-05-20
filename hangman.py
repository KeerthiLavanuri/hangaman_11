import random

words = ["apple", "python", "game", "coding", "computer"]
word = random.choice(words)

guessed = ["_"] * len(word)
wrong = 0

hangman = [
    "",
    " O ",
    " O \n | ",
    " O \n/| ",
    " O \n/|\\",
    " O \n/|\\\n/ ",
    " O \n/|\\\n/ \\"
]

while wrong < 6 and "_" in guessed:

    print("\n", hangman[wrong])
    print("Word:", " ".join(guessed))

    letter = input("Enter a letter: ")

    if letter in word:
        for i in range(len(word)):
            if word[i] == letter:
                guessed[i] = letter
    else:
        wrong += 1
        print("Wrong guess!")

if "_" not in guessed:
    print("\nYou Win👌👌👌! Word is:", word)
else:
    print(hangman[wrong])
    print("\nGame Over😒😒😒! Word is:", word)
