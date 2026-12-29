# main.py
import greetings
import datetime_utils
import calculator
import content
import help_menu
import game
import ai_concepts

def start_assistant():
    """
    Main entry point for the Virtual AI Assistant.
    Initializes session state and runs the command loop.
    """
    print("===========================================")
    print("        MINI ALEXA - VIRTUAL ASSISTANT")
    print("===========================================")
    
    # Initialize session and capture user name (FR-01, FR-02)
    user_name = greetings.get_user_name()
    print(f"Assistant: {greetings.build_greeting(user_name)}")
    
    # Main Application Loop
    while True:
        raw_input = input("You: ")
        command = raw_input.lower().strip()
        
        # Exit execution (FR-11)
        if command in ['exit', 'quit', 'bye']:
            print(f"Assistant: Goodbye, {user_name}! Have a great day.")
            break
            
        # Help Menu (FR-10)
        elif command == "help":
            print(f"Assistant: {help_menu.print_help()}")
            
        # Time and Date (FR-03, FR-04)
        elif "time" in command:
            print(f"Assistant: {datetime_utils.get_current_time()}")
        elif "date" in command:
            print(f"Assistant: {datetime_utils.get_current_date()}")
            
        # Calculator (FR-05)
        elif "calculate" in command:
            response = calculator.calculate(command)
            print(f"Assistant: {response}")
            
        # Entertainment Content (FR-06, FR-07, FR-08)
        elif "joke" in command:
            print(f"Assistant: {content.get_random_joke()}")
        elif "quote" in command:
            print(f"Assistant: {content.get_random_quote()}")
        elif "fact" in command:
            print(f"Assistant: {content.get_random_fact()}")
            
        # Number Guessing Game (FR-09)
        elif "game" in command:
            response = game.play_guessing_game()
            print(f"Assistant: {response}")
            
        # AI & DL Concept Demonstrations (FR-13, FR-14)
        elif "recommend" in command:
            print(f"Assistant: {ai_concepts.recommend_activity()}")
        elif "perceptron" in command:
            response = ai_concepts.perceptron_demo()
            print(f"Assistant: {response}")
            
        # Fallback for unrecognized input (FR-12)
        else:
            print("Assistant: I'm not sure I understood that — type 'help' to see what I can do.")

if __name__ == "__main__":
    start_assistant()