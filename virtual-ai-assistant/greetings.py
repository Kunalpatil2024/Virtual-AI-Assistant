"""Greeting and session name-capture helpers."""


def get_user_name(input_fn=None):
    """Prompt until a non-empty name is provided, then return it."""
    if input_fn is None:
        input_fn = input

    while True:
        name = input_fn("Hello! What is your name? ").strip()
        if name:
            return name
        print("Your name cannot be empty. Please try again.")


def welcome_user(name):
    """Print a personalized welcome message."""
    print("Nice to meet you, {}! I'm your Mini Alexa assistant.".format(name))
