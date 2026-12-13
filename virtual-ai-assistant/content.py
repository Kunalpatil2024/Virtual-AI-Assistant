"""Offline collections of quotes, jokes, and facts."""

import random


QUOTES = (
    "Great things are done by a series of small things brought together. - Vincent van Gogh",
    "It always seems impossible until it's done. - Nelson Mandela",
    "The secret of getting ahead is getting started. - Mark Twain",
    "Believe you can and you're halfway there. - Theodore Roosevelt",
)

JOKES = (
    "Why did the computer go to the doctor? It had a virus!",
    "Why was the math book sad? It had too many problems.",
    "What do you call a computer that sings? A-Dell!",
    "Why did the developer go broke? Because they used up all their cache.",
)

FACTS = (
    "A day on Venus is longer than its year.",
    "Octopuses have three hearts.",
    "Honey can remain edible for a very long time when stored properly.",
    "The shortest war in recorded history lasted less than an hour.",
)


def get_random_quote():
    """Return one motivational quote selected at random."""
    return random.choice(QUOTES)


def get_random_joke():
    """Return one joke selected at random."""
    return random.choice(JOKES)


def get_random_fact():
    """Return one fact selected at random."""
    return random.choice(FACTS)


def display_random_quote():
    """Print one randomly selected motivational quote."""
    print("Motivational quote: {}".format(get_random_quote()))


def display_random_joke():
    """Print one randomly selected joke."""
    print("Here's a joke: {}".format(get_random_joke()))


def display_random_fact():
    """Print one randomly selected fact."""
    print("Did you know? {}".format(get_random_fact()))
