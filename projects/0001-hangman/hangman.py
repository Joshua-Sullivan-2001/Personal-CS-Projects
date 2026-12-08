# Core Hangman game

# 1. How is the secret word chosen?
# Randomly from a list of words in the file "words.txt"
# 2. What does the player see at the start?
# The player sees a series of underscores representing the letters in the secret word along with the number of lives remaining and any letters that have already been guessed.
# 3. What happens each turn?
# Each turn the player is prompted to guess a letter. If the guessed letter is in the secret word it is revealed in the appropriate positions. If the guessed letter is not in the secret word, the player loses a life. The game continues until the player either guesses all the letters in the secret word or runs out of lives.
# 4. What happens on a right guess?
# The guessed letter is revealed in the appropriate positions in the secret word and the player continues to guess letters until they either guess all the letters in the secret word or run out of lives.
# 5. What happens on a wrong guess?
# The player loses a life and is informed that the guessed letter is not in the secret word. The game continues until the player either guesses all the letters in the secret word or runs out of lives.
# 6. How many lives at the start?
# Default is 6 lives, but this can be adjusted in the game settings.
# 7. How do I win?
# The player wins by correctly guessing all the letters in the secret word before running out of lives. When all letters are revealed the game congratulates the player on their victory.
# 8. How do I lose?
# The player loses by running out of lives before guessing all the letters in the secret word. When the player has no lives remaining the game ends and reveals the secret word, informing the player of their loss.
# 9. Does a repeated letter cost a life?
# No, if the player guesses a letter that has already been guessed they are informed that the letter has already been guessed and are prompted to guess again without losing a life.
# 10. What happens with input that is not a single letter?
# If the player inputs something that is not a single letter (e.g., multiple letters, numbers, or special characters), they are informed that the input is invalid and are prompted to guess again without losing a life.

from pathlib import Path

# Variables:

secretWord = ""  # The word to be guessed
guessedLetters = []  # List of letters that have been guessed
livesLeft = 6  # Number of lives remaining
displayWord = ""  # The current state of the word being displayed to the player (e.g., "_ _ _ _ _")
gameOver = False  # Flag to indicate if the game is over
wordsFile = Path(__file__).parent / "words.txt"  # Path to the words file

# Load the word list
with open(wordsFile, encoding="utf-8") as file:
    wordsList = [line.split("#")[0].strip() for line in file if line.strip()]

print(wordsList[:20]) # Debugging: print the first 20 words from the list to verify loading. Comment this out or remove it in production

