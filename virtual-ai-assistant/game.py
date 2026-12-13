"""A limited-attempt number guessing game."""

import random


LOWER_BOUND = 1
UPPER_BOUND = 10
MAX_ATTEMPTS = 3


def play_game(input_fn=None, output_fn=None):
    """Let the user guess a number from 1 to 10 in three valid attempts."""
    if input_fn is None:
        input_fn = input
    if output_fn is None:
        output_fn = print

    secret_number = random.randint(LOWER_BOUND, UPPER_BOUND)
    attempts_used = 0
    output_fn(
        "\nI'm thinking of a number from {} to {}. "
        "You have {} attempts.".format(LOWER_BOUND, UPPER_BOUND, MAX_ATTEMPTS)
    )

    while attempts_used < MAX_ATTEMPTS:
        try:
            guess = int(input_fn("Your guess: "))
        except ValueError:
            output_fn("Please enter a whole number. This does not use an attempt.")
            continue

        if guess < LOWER_BOUND or guess > UPPER_BOUND:
            output_fn(
                "Choose a number from {} to {}. This does not use an attempt.".format(
                    LOWER_BOUND, UPPER_BOUND
                )
            )
            continue

        attempts_used += 1
        if guess == secret_number:
            output_fn("Correct! You guessed it in {} attempt(s).".format(attempts_used))
            return True
        if guess < secret_number:
            output_fn("Too low.")
        else:
            output_fn("Too high.")

    output_fn("Out of attempts! The number was {}.".format(secret_number))
    return False
