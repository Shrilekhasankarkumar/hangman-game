import random


stages = [
    """
       +---+
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """
]

categories = {
    "Animals": ["tiger", "elephant", "kangaroo", "giraffe", "zebra"],
    "Fruits": ["apple", "banana", "cherry", "grapes", "orange"],
    "Tech": ["python", "java", "kotlin", "server", "cloud"]
}

def hangman():
    print(" Welcome to Hangman!")
    category = random.choice(list(categories.keys()))
    word = random.choice(categories[category])
    guessed = ["_"] * len(word)
    attempts = 6
    guessed_letters = []

    print(f"\n Category: {category}")
    
    while attempts > 0 and "_" in guessed:
        print(stages[6 - attempts])
        print("Word:", " ".join(guessed))
        print("Guessed letters:", ", ".join(guessed_letters))
        print("Attempts left:", attempts)
        
        guess = input(" Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print(" Please enter a single valid letter.")
            continue

        if guess in guessed_letters:
            print(" You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Good guess!")
            for i, letter in enumerate(word):
                if letter == guess:
                    guessed[i] = guess
        else:
            print(" Wrong guess!")
            attempts -= 1

    
    if "_" not in guessed:
        print("\n Congratulations! You guessed the word:", word)
    else:
        print(stages[6])
        print("\n Game Over! The word was:", word)

hangman()
