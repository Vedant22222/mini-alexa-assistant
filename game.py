# game.py
import random

def play_guessing_game():
    """
    Executes a number guessing game where the user has a limited number of attempts
    to guess a randomly generated number between 1 and 20.
    """
    print("Assistant: I'm thinking of a number between 1 and 20. You have 5 tries.")
    target_number = random.randint(1, 20)
    attempts = 5
    
    while attempts > 0:
        guess_str = input("Guess a number: ")
        
        try:
            guess = int(guess_str)
        except ValueError:
            print("Assistant: Please enter a valid whole number.")
            continue
            
        if guess == target_number:
            return f"Congratulations! You guessed it! The number was {target_number}."
        elif guess < target_number:
            print("Assistant: Higher...")
        else:
            print("Assistant: Lower...")
            
        attempts -= 1
        print(f"Assistant: You have {attempts} tries left.")
        
    return f"Game over. You ran out of tries. The number was {target_number}."