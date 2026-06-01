import random
import os
from colorama import Fore, init

init()

easy_words = {
    "apple": "Fruit",
    "house": "Building",
    "table": "Furniture",
    "chair": "Used for sitting",
    "bread": "Food item",
    "river": "Natural water flow",
    "beach": "Sandy place near water",
    "clock": "Shows time",
    "pencil": "Used for writing",
    "school": "Place for learning",
    "window": "Part of a house",
    "garden": "Place with plants",
    "rabbit": "Small animal",
    "banana": "Yellow fruit",
    "orange": "Citrus fruit"
}

medium_words = {
    "python": "Programming Language",
    "teacher": "Educates students",
    "library": "Place with books",
    "airport": "Place for airplanes",
    "diamond": "Precious stone",
    "hospital": "Medical facility",
    "journey": "A trip or travel",
    "weather": "Condition of atmosphere",
    "kingdom": "Area ruled by a king",
    "science": "Study of nature",
    "network": "Connected systems",
    "college": "Higher education institution",
    "battery": "Stores electrical energy",
    "football": "Popular sport",
    "capture": "To take control"
}

hard_words = {
    "algorithm": "Step-by-step procedure",
    "database": "Stores information",
    "developer": "Builds software",
    "artificial": "Not natural",
    "cybersecurity": "Protection of computer systems",
    "architecture": "Design of structures",
    "engineering": "Application of science",
    "programming": "Writing computer code",
    "application": "Software program",
    "innovation": "New idea or method",
    "technology": "Use of scientific knowledge",
    "communication": "Exchange of information",
    "intelligence": "Ability to learn and reason",
    "automation": "Operation without human help",
    "entrepreneur": "Person who starts a business"
}


stages = [
'''
 -----
 |   |
 |
 |
 |
 |
=========
''',

'''
 -----
 |   |
 |   O
 |
 |
 |
=========
''',

'''
 -----
 |   |
 |   O
 |   |
 |
 |
=========
''',

'''
 -----
 |   |
 |   O
 |  /|
 |
 |
=========
''',

'''
 -----
 |   |
 |   O
 |  /|\\
 |
 |
=========
''',

'''
 -----
 |   |
 |   O
 |  /|\\
 |  /
 |
=========
''',

'''
 -----
 |   |
 |   O
 |  /|\\
 |  / \\
 |
=========
'''
]
def load_highscore():

    try:
        with open("highscore.txt", "r") as file:
            return int(file.read())

    except:
        return 0


def save_highscore(score):

    with open("highscore.txt", "w") as file:
        file.write(str(score))


def choose_difficulty():

    print("\nChoose Difficulty")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    choice = input("Enter choice: ")

    if choice == "1":
        return easy_words

    elif choice == "2":
        return medium_words

    elif choice == "3":
        return hard_words

    else:
        print("Invalid Choice!")
        return choose_difficulty()

def start_game():
    words = choose_difficulty()

    secret_word = random.choice(list(words.keys()))
    hint = words[secret_word]
    score = 0
    guessed_letters = []
    attempts = 6
    print("\nCurrent High Score:", load_highscore())
    print("\nHint:", hint)
    while attempts > 0:

        display_word = ""

        for letter in secret_word:

            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\nWord:", display_word)
        print("Attempts Left:", attempts)

        print(stages[6 - attempts])
    
        if "_" not in display_word:
            score += 50
            print("\nCongratulations! You Won!")
            print("Score:", score)
            break

        guess = input("Enter a letter: ").lower().strip()
    

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only ONE letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print(Fore.GREEN + "Correct Guess!")
            score += 10
        else:
            print(Fore.RED + "Wrong Guess!")
            attempts -= 1
    if attempts == 0:
        print(stages[6])

        print("\nGame Over!")
        print("The word was:", secret_word)
        highscore = load_highscore()

    highscore = load_highscore()

    if score > highscore:

        save_highscore(score)
        print(Fore.YELLOW + "🎉 New High Score!")
while True:

    print("\n========================")
    print("      🎮HANGMAN GAME🎮")
    print("========================")

    print("1. Start Game")
    print("2. View High Score")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        start_game()

    elif choice == "2":

        print("\nHigh Score:", load_highscore())

    elif choice == "3":

        print("Goodbye!")
        break

    else:

        print("Invalid Choice!")