# greetings.py

def get_user_name():
    """
    Prompts the user for their name and returns it cleanly.
    """
    name = input("Assistant: Hi! I'm Mini Alexa. What's your name?\nYou: ")
    return name.strip()

def build_greeting(name):
    """
    Constructs the initial welcome message utilizing the captured name.
    """
    return f"Nice to meet you, {name}! Type 'help' to see what I can do."