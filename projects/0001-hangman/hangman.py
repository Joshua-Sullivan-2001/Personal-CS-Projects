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

from pathlib import Path # For handling file paths
import random # For selecting a random word from the list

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

def chooseSecretWord(): # This function randomly selects a secret word from the words list and initializes the display word with underscores

    """Randomly selects a secret word from the words list."""
    
    global secretWord, displayWord # Declare global variables to modify them within the function
    
    secretWord = random.choice(wordsList).lower()  # Choose a random word and convert to lowercase
    displayWord = "_" * len(secretWord)  # Initialize display word with underscores

def updateDisplayWord(guess): # This function updates the display word with the guessed letter if it is in the secret word

    """Updates the display word with the guessed letter if it is in the secret word."""
    
    global displayWord # Declare global variable to modify it within the function
    
    newDisplay = list(displayWord)  # Convert to list for mutability
    
    for index, letter in enumerate(secretWord): # Iterate through the secret word to find matches with the guessed letter
        if letter == guess: # If the guessed letter matches a letter in the secret word
            newDisplay[index] = guess  # Reveal the guessed letter in the display word
            
    displayWord = "".join(newDisplay)  # Convert back to string

def displayGameState(): # This function displays the current state of the game to the player, including the word with guessed letters revealed, remaining lives and guessed letters

    """Displays the current state of the game to the player."""
    
    print(f"\nWord: {' '.join(displayWord)}")  # Show the word with spaces between letters
    
    print(f"Lives left: {livesLeft}")  # Show remaining lives
    
    print(f"Guessed letters: {', '.join(guessedLetters)}")  # Show guessed letters

def checkGameOver(): # This function checks if the game is over by determining if the player has guessed all letters or run out of lives, and updates the gameOver flag accordingly
    
    """Checks if the game is over and updates the gameOver flag."""
    
    global gameOver # Declare global variable to modify it within the function
    
    if "_" not in displayWord: # If there are no underscores left in the display word, the player has guessed all letters
        print("\nCongratulations! You've guessed the word!") # Congratulate the player on winning the game
        gameOver = True  # Player has won
    
    elif livesLeft <= 0: # If the player has no lives left, they have lost the game
        print(f"\nGame Over! The secret word was: {secretWord}") # Reveal the secret word to the player
        gameOver = True  # Player has lost
        playAgain()  # Prompt the player to play again

def quitGame(): # This function allows the player to quit the game at any time, setting the gameOver flag to True

    """Allows the player to quit the game."""
    
    global gameOver # Declare global variable to modify it within the function
    
    choice = input("Are you sure you want to quit? (y/n): ").lower() # Prompt the player for confirmation to quit
    if choice == 'y':
        print("\nThanks for playing! Goodbye!") # Thank the player for playing
        gameOver = True  # Set gameOver flag to True to exit the game loop
        return True  # Return True to indicate that the player has quit
    elif choice == 'n':
        print("\nContinuing the game...") # Inform the player that the game will continue
        return False  # Return False to indicate that the player has not quit

def playAgain(): # This function prompts the player to play again after a game has ended, resetting the game state if they choose to continue

    """Prompts the player to play again after a game has ended."""
    
    global livesLeft, guessedLetters, displayWord, gameOver # Declare global variables to modify them within the function
    
    choice = input("Do you want to play again? (y/n): ").lower() # Prompt the player for input
    
    if choice == 'y':
        livesLeft = 6  # Reset lives
        guessedLetters = []  # Clear guessed letters
        displayWord = ""  # Reset display word
        gameOver = False  # Reset gameOver flag
        chooseSecretWord()  # Choose a new secret word
        main()  # Restart the game loop
        
    elif choice == 'n':
        print("\nThanks for playing! Goodbye!") # Thank the player for playing
        exit()  # Exit the program

def main(): # The main function to run the Hangman game, handling the game loop and player input

    """Main function to run the Hangman game."""
    
    global livesLeft, guessedLetters, gameOver # Declare global variables to modify them within the function

    chooseSecretWord()  # Select a secret word at the start of the game

    while not gameOver: # Continue the game loop until the game is over
        displayGameState()  # Show the current state of the game
        print("Type 'quit' to quit the game.")  # Inform the player how to quit
        guess = input("Guess a letter: ").lower()  # Prompt player for a guess

        # Validate input
        if len(guess) != 1 or not guess.isalpha(): # Check if the input is a single alphabetic character
            print("Invalid input. Please enter a single letter.") # Inform the player of invalid input
            continue  # Skip to the next iteration without losing a life

        if guess in guessedLetters: # Check if the letter has already been guessed
            print(f"You've already guessed '{guess}'. Try again.") # Inform the player that the letter has already been guessed
            continue  # Skip to the next iteration without losing a life

        guessedLetters.append(guess)  # Add the guessed letter to the list

        if guess in secretWord: # Check if the guessed letter is in the secret word
            updateDisplayWord(guess)  # Update display word with correct guess
        elif guess == 'quit': # Check if the player wants to quit
            if quitGame():  # Call quitGame function to handle quitting
                break  # Exit the game loop if the player confirms quitting
        else: # If the guessed letter is not in the secret word
            livesLeft -= 1  # Decrease lives for incorrect guess
            print(f"'{guess}' is not in the word. You lose a life.") # Inform the player of the incorrect guess and lost life
        
        checkGameOver()  # Check if the game has ended

if __name__ == "__main__": # Entry point of the script
    main()  # Start the Hangman game