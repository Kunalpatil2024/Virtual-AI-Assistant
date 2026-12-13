"""Entry point for the offline Mini Alexa virtual assistant."""

import ai_concepts
import calculator
import content
import datetime_utils
import game
import greetings
import help_menu


COMMAND_ALIASES = {
    "date": ("date", "today", "current date", "what is the date", "what's the date"),
    "time": ("time", "current time", "what time is it", "what is the time"),
    "calculator": ("calculator", "calculate", "math"),
    "quote": ("quote", "quotes", "motivation", "motivational quote"),
    "joke": ("joke", "jokes"),
    "fact": ("fact", "facts", "random fact"),
    "game": ("game", "guess", "number game", "number guessing game"),
    "recommend": ("recommend", "activity", "recommend activity"),
    "perceptron": ("perceptron", "perceptron demo", "ai demo"),
    "help": ("help", "commands", "menu"),
    "exit": ("exit", "quit", "bye", "stop"),
}


def normalize_command(command):
    """Return a known command name, accepting common aliases."""
    cleaned_command = command.strip().lower()
    for command_name, aliases in COMMAND_ALIASES.items():
        if cleaned_command in aliases:
            return command_name
    return cleaned_command


def handle_command(command, user_name):
    """Run one command and return False when the assistant should exit."""
    command_name = normalize_command(command)

    if command_name == "date":
        datetime_utils.display_date()
    elif command_name == "time":
        datetime_utils.display_time()
    elif command_name == "calculator":
        calculator.run_calculator()
    elif command_name == "quote":
        content.display_random_quote()
    elif command_name == "joke":
        content.display_random_joke()
    elif command_name == "fact":
        content.display_random_fact()
    elif command_name == "game":
        game.play_game()
    elif command_name == "recommend":
        ai_concepts.run_activity_recommendation()
    elif command_name == "perceptron":
        ai_concepts.run_perceptron_demo()
    elif command_name == "help":
        help_menu.show_help()
    elif command_name == "exit":
        print("Goodbye, {}! Have a great day.".format(user_name))
        return False
    else:
        print(
            "Sorry, {}, I didn't understand that command. "
            "Type 'help' to see what I can do.".format(user_name)
        )
    return True


def main():
    """Welcome the user and process commands until they choose to exit."""
    user_name = greetings.get_user_name()
    greetings.welcome_user(user_name)
    help_menu.show_help()

    while True:
        try:
            command = input("\n{} > ".format(user_name))
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye, {}!".format(user_name))
            break

        if not command.strip():
            print("Please enter a command, or type 'help' for the menu.")
            continue
        if not handle_command(command, user_name):
            break


if __name__ == "__main__":
    main()
