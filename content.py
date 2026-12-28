
import random

quotes = [
    "Believe in yourself!",
    "Never give up on your dreams!",
    "Consistency is the key to success!",
    "Work hard in silence, let success make the noise!",
    "Success doesn't come from what you do occasionally, it comes from what you do consistently.",
    "Dream big, start small, act now!",
    "Don't stop when you're tired. Stop when you're done.",
    "Your only limit is your mind.",
    "Small progress is still progress!",
    "Every day is a new opportunity!"
]

jokes = [
    "Why did the computer get cold? It left its Windows open!",
    "Why was the math book sad? It had too many problems!",
    "A cloud joke might go right over your head.",
    "Debugging is playing detective in a crime movie where you're also the murderer.",
    "Why did the programmer quit his job? Because he didn't get arrays!",
    "Why do Java developers wear glasses? Because they don't C#!",
    "Why was the computer tired? It had too many bytes!",
    "What is a computer's favourite snack? Microchips!",
    "Why did the smartphone need glasses? It lost its contacts!",
    "Why do programmers prefer dark mode? Because light attracts bugs!"
]

facts = [
    "A day on Venus is longer than its year.",
    "Octopuses have three hearts.",
    "Honey can last for thousands of years.",
    "Bananas are berries, but strawberries are not botanically true berries.",
    "Sharks existed before trees.",
    "An adult human typically has 206 bones.",
    "Lightning is hotter than the surface of the Sun.",
    "Water can exist naturally in three states: solid, liquid and gas.",
    "Some species of bamboo can grow more than 90 centimetres in a single day!",
    "The human brain contains billions of neurons."
]

def get_random_quote():
    return random.choice(quotes)

def get_random_joke():
    return random.choice(jokes)

def get_random_fact():
    return random.choice(facts)

