import random


def get_word(word_list):
    return random.choice(word_list).upper()


def display_hangman(tries):
    stages = [
        """
                   --------
                   |      |
                   |      O
                   |     \\|/
                   |      |
                   |     / \\
                   -
                """,
        """
                   --------
                   |      |
                   |      O
                   |     \\|/
                   |      |
                   |     / 
                   -
                """,
        """
                   --------
                   |      |
                   |      O
                   |     \\|/
                   |      |
                   |      
                   -
                """,
        """
                   --------
                   |      |
                   |      O
                   |     \\|
                   |      |
                   |     
                   -
                """,
        """
                   --------
                   |      |
                   |      O
                   |      |
                   |      |
                   |     
                   -
                """,
        """
                   --------
                   |      |
                   |      O
                   |    
                   |      
                   |     
                   -
                """,
        """
                   --------
                   |      |
                   |      
                   |    
                   |      
                   |     
                   -
                """,
    ]
    return stages[tries]


def is_valid(letter):
    return letter.isalpha()


def play(word_list):

    while True:

        word = get_word(word_list)
        word_completion = ["_"] * len(word)
        guessed = False
        guessed_letters = []
        guessed_words = []
        tries = 6

        print("\nLet's play Hangman!")

        while True:

            print(display_hangman(tries))
            print("Word: ", *word_completion, end="\n\n")
            print("Attempts remaining: ", tries, end="\n\n")
            print("Used letters:", " ".join(guessed_letters), end="\n\n")
            print("Guessed words:", " ".join(guessed_words), end="\n\n")

            guess = input(
                "Try to guess a letter from the word or the whole word: "
            ).upper()

            while (
                not is_valid(guess)
                or guess in guessed_letters
                or guess in guessed_words
            ):
                guess = input("Enter a new letter or word: ").upper()

            if len(guess) == 1:
                guessed_letters.append(guess)
                if guess in word:
                    for i in range(len(word)):
                        if word[i] == guess:
                            word_completion[i] = guess
                else:
                    tries -= 1

            elif guess == word:
                guessed = True

            else:
                guessed_words.append(guess)
                tries -= 1

            if guessed or word_completion == list(word):
                print("\nWord: ", *list(word))
                print("\nCongratulations, you guessed the word! You win!")
                break

            if tries == 0:
                print(display_hangman(tries))
                print(f"You've run out of attempts! You lose. The word was: {word}.")
                break

        more = input("\nDo you want to play more? Y/N: ")
        if not more.lower() == "y":
            break


WORD_LIST = [
    "CRANE",
    "PYTHON",
    "BRIDGE",
    "STORM",
    "ELEPHANT",
    "JAZZ",
    "PARROT",
    "CLOUD",
    "THUNDER",
    "FROG",
]
play(WORD_LIST)
