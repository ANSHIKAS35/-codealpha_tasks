import random

def hangman():
    
    word_list = ["random", "whileloop", "ifelse", "strings", "lists"]
    
    
    word = random.choice(word_list)
    word_letters = set(word)
    guessed_letters = set()
    
    max_attempts = 6
    attempts = 0

    print("Welcome to Hangman!")
    print("Guess the word one letter at a time.")
    print("_ " * len(word))

    while attempts < max_attempts and word_letters:
        guess = input("\nEnter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print(" Please enter a single valid letter.")
            continue

        if guess in guessed_letters:
            print(f" You already guessed '{guess}'. Try a different letter.")
            continue

        guessed_letters.add(guess)

        if guess in word_letters:
            word_letters.remove(guess)
            print(f"Good guess!")
        else:
            attempts += 1
            print(f" Wrong guess! Attempts left: {max_attempts - attempts}")

        # Display the current word state
        display_word = [letter if letter in guessed_letters else "_" for letter in word]
        print(" ".join(display_word))

    if not word_letters:
        print("\n Congratulations! You guessed the word correctly:", word)
    else:
        print("\n Game Over! The correct word was:", word)

# Run the game
if __name__ == "__main__":
    hangman()
