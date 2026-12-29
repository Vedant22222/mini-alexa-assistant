# content.py
import random

QUOTES = [
    "The only way to do great work is to love what you do.",
    "It always seems impossible until it's done.",
    "Dream big and dare to fail.",
    "First, solve the problem. Then, write the code.",
    "Experience is the name everyone gives to their mistakes.",
    "Code is like humor. When you have to explain it, it’s bad.",
    "Fix the cause, not the symptom.",
    "Make it work, make it right, make it fast.",
    "Simplicity is the soul of efficiency.",
    "Before software can be reusable it first has to be usable."
]

JOKES = [
    "Why did the developer go broke? Because they used up all their cache.",
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "How many programmers does it take to change a light bulb? None, that's a hardware problem.",
    "I would tell you a UDP joke, but you might not get it.",
    "There are 10 types of people in the world: those who understand binary, and those who don't.",
    "A SQL query goes into a bar, walks up to two tables and asks: 'Can I join you?'",
    "Why did the programmer quit his job? Because he didn't get arrays.",
    "Real programmers count from 0.",
    "Algorithm: Word used by programmers when they do not want to explain what they did.",
    "Hardware: The part of a computer that you can kick."
]

FACTS = [
    "Python was named after the British comedy group Monty Python.",
    "The first computer bug was an actual real-life moth found inside a computer.",
    "A single byte of data contains 8 bits.",
    "The first hard drive was created in 1956 and held just 5MB of data.",
    "The original name of Windows was Interface Manager.",
    "The first webcam was invented at Cambridge University to check the status of a coffee pot.",
    "More than 80% of daily emails are spam.",
    "The QWERTY keyboard layout was designed to slow typists down to prevent typewriter jams.",
    "NASA's computers from the 1960s Apollo missions had less processing power than a basic smartphone.",
    "The first domain name ever registered was Symbolics.com."
]

def get_random_quote():
    """Returns a random motivational quote."""
    return random.choice(QUOTES)

def get_random_joke():
    """Returns a random joke."""
    return random.choice(JOKES)

def get_random_fact():
    """Returns a random fact."""
    return random.choice(FACTS)