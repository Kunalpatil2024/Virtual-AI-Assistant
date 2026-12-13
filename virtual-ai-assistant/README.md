# Virtual AI Assistant (Mini Alexa)

## Introduction

Mini Alexa is a small, interactive virtual assistant written in Python. It runs locally in a terminal, remembers the user's name while it is running, and demonstrates simple assistant and AI concepts without internet access, external APIs, or third-party packages.

## Project objectives

- Build a complete, beginner-friendly Python command-line application.
- Organize features into small modules and reusable functions.
- Practice input handling, conditionals, loops, exceptions, and Python's standard library.
- Demonstrate a rule-based recommendation and a simplified perceptron calculation.

## Features

- Greets the user and remembers their name for the current run.
- Displays the local date and time.
- Performs addition, subtraction, multiplication, and division.
- Displays random motivational quotes, jokes, and facts from built-in offline lists.
- Includes a number guessing game with three valid attempts.
- Provides a help menu and friendly responses to unknown commands.
- Recommends activities using explicit `if` / `elif` / `else` rules.
- Calculates a perceptron's weighted sum and step activation.
- Handles empty names, invalid numeric input, division by zero, and interrupted/ended terminal input.

## Technology

- Python 3.x
- Python standard library only (`datetime` and `random`)
- Visual Studio Code (recommended editor)
- No network access or external packages required

## Project structure

```text
virtual-ai-assistant/
├── main.py             # Application entry point and command loop
├── greetings.py        # Name capture and welcome message
├── datetime_utils.py   # Local date and time
├── calculator.py       # Four-operation calculator
├── content.py          # Offline quotes, jokes, and facts
├── game.py             # Number guessing game
├── ai_concepts.py      # Recommendation rules and perceptron demo
├── help_menu.py        # Available command descriptions
└── README.md           # Project and testing documentation
```

## Installation

1. Install Python 3 from [python.org](https://www.python.org/downloads/) if it is not already installed.
2. In VS Code, open the `virtual-ai-assistant` folder.
3. Open the integrated terminal (**Terminal > New Terminal**).
4. Confirm Python is available:

   ```text
   python --version
   ```

   On some Windows installations, use `py --version` if `python` is not recognized.

There are no packages to install.

## How to run

From the project folder, run:

```text
python main.py
```

If your Windows setup uses the Python launcher instead, run:

```text
py main.py
```

Enter your name when prompted. Then type a command from the menu. Use `exit` to close the program. The assistant does not save personal data or remember the name after the process ends.

## Available commands

| Command | What it does |
| --- | --- |
| `date` | Shows today's local date. Also accepts `today` and `current date`. |
| `time` | Shows the current local time. Also accepts `current time`. |
| `calculator` | Prompts for two numbers and an operator (`+`, `-`, `*`, `/`). |
| `quote` | Displays a random motivational quote. |
| `joke` | Displays a random joke. |
| `fact` | Displays a random fact. |
| `game` | Starts a number guessing game (1–10, three valid attempts). |
| `recommend` | Requests an energy level (`low`, `medium`, or `high`) and recommends an activity. |
| `perceptron` | Prompts for two inputs, two weights, and a bias, then shows the calculation. |
| `help` | Displays the command list. |
| `exit` | Ends the application with a personalized goodbye. Also accepts `quit` and `bye`. |

Commands are case-insensitive; surrounding spaces are ignored. Other natural-language aliases are listed in `main.py`.

## AI, ML, and DL concepts demonstrated

- **Rule-based AI:** `recommend_activity` uses manually written `if` / `elif` / `else` rules. This is a simple decision system, not a trained model.
- **Perceptron (introductory ML concept):** `perceptron_output` computes `x1*w1 + x2*w2 + bias`. `step_activation` returns `1` when that sum is at least zero, otherwise `0`.
- **Deep learning:** This project does not implement deep learning. The perceptron is a single simple unit used for learning; it is not a deep neural network.
- **Limitations:** The assistant does not learn from conversations, use speech recognition, or call an online AI service. It is an offline, rule-based learning demonstration.

## Testing instructions

Run the application with `python main.py`, then work through the manual checks below. Each interactive check starts from the running assistant prompt unless noted. Exact date/time values and random content vary.

### Manual testing checklist

| # | Test | Input / action | Expected result |
| ---: | --- | --- | --- |
| 1 | Capture name | Enter `Asha` at the name prompt | Personalized welcome includes Asha. |
| 2 | Reject empty name | Press Enter at the name prompt, then enter `Sam` | Empty-name message appears; Sam is accepted. |
| 3 | Remember name | After entering `Sam`, enter an unknown command | Friendly message addresses Sam. |
| 4 | Help menu | Enter `help` | All supported commands and descriptions are printed. |
| 5 | Date | Enter `date` | A readable current local date is displayed. |
| 6 | Date alias | Enter `WHAT IS THE DATE` | Date is displayed; matching is case-insensitive. |
| 7 | Time | Enter `time` | A readable current local time is displayed. |
| 8 | Addition | Enter `calculator`, then `2`, `+`, `3` | Result is `5`. |
| 9 | Subtraction | Enter `calculator`, then `9`, `-`, `4` | Result is `5`. |
| 10 | Multiplication | Enter `calculator`, then `6`, `*`, `7` | Result is `42`. |
| 11 | Division | Enter `calculator`, then `8`, `/`, `2` | Result is `4`. |
| 12 | Invalid first operand | Enter `calculator`, then `hello` | Clear invalid-input message; assistant returns to its prompt. |
| 13 | Invalid second operand | Enter `calculator`, then `4`, `+`, `nope` | Clear invalid-input message; assistant returns to its prompt. |
| 14 | Invalid operator | Enter `calculator`, then `4`, `%`, `2` | Supported-operator message is shown. |
| 15 | Divide by zero | Enter `calculator`, then `5`, `/`, `0` | Division-by-zero message appears; application remains running. |
| 16 | Random quote | Enter `quote` | One quote from the offline list is displayed. |
| 17 | Random joke | Enter `joke` | One joke from the offline list is displayed. |
| 18 | Random fact | Enter `fact` | One fact from the offline list is displayed. |
| 19 | Guess correctly | Enter `game`; guess `1` through `10` until matching the secret (at most three tries) | Correct-guess message includes number of attempts. |
| 20 | Exhaust game attempts | Enter `game`; enter three in-range guesses that miss | Game ends and reveals the secret number. |
| 21 | Invalid game guess | Enter `game`, then `abc`, then a valid guess | Helpful whole-number message appears; invalid entry does not use an attempt. |
| 22 | Out-of-range game guess | Enter `game`, then `0`, then a valid guess | Range message appears; out-of-range entry does not use an attempt. |
| 23 | Low-energy recommendation | Enter `recommend`, then `low` | Recommendation suggests a relaxing activity. |
| 24 | High-energy recommendation | Enter `recommend`, then `high` | Recommendation suggests an active task. |
| 25 | Invalid energy value | Enter `recommend`, then `tired` | Prompt to choose low, medium, or high is displayed. |
| 26 | Perceptron positive sum | Enter `perceptron`; inputs `1`, `1`; weights `1`, `1`; bias `-1` | Weighted sum is `1`; step activation output is `1`. |
| 27 | Perceptron negative sum | Enter `perceptron`; inputs `1`, `1`; weights `1`, `1`; bias `-3` | Weighted sum is `-1`; step activation output is `0`. |
| 28 | Invalid perceptron value | Enter `perceptron`, then enter `abc` for an input | Clear invalid-number message; assistant remains running. |
| 29 | Unknown command | Enter `launch spaceship` | Friendly unknown-command response recommends `help`. |
| 30 | Graceful exit | Enter `exit` | Personalized goodbye is displayed and the program ends. |
| 31 | Exit alias | Start again and enter `quit` | Goodbye is displayed and the program ends. |
| 32 | Blank command | At the command prompt, press Enter | Assistant asks for a command and continues. |

## Python file explanations

- **`main.py`** — Starts the application, obtains the user's name, normalizes command aliases, dispatches each command to the matching module, and handles exit or terminal interruption.
- **`greetings.py`** — Prompts until a non-empty name is given and prints the personalized welcome.
- **`datetime_utils.py`** — Reads the computer's local date/time through `datetime` and formats it for display.
- **`calculator.py`** — Contains the arithmetic function and an interactive wrapper. Invalid numbers/operators and division by zero are handled with clear messages.
- **`content.py`** — Stores short offline lists and uses `random.choice` to select and display a quote, joke, or fact.
- **`game.py`** — Chooses a secret number using `random.randint`; validates guesses and limits valid attempts to three.
- **`ai_concepts.py`** — Contains rule-based activity recommendations and the perceptron's weighted-sum and step-activation functions.
- **`help_menu.py`** — Prints the command reference used at startup and when `help` is entered.

## Important functions

- `main.main()` — Coordinates the user session and command loop.
- `main.normalize_command(command)` — Converts supported aliases to a common command name.
- `main.handle_command(command, user_name)` — Runs a command and reports whether the main loop should continue.
- `greetings.get_user_name()` — Captures a non-empty user name.
- `calculator.calculate(first_number, operator, second_number)` — Performs arithmetic and raises clear errors for unsupported operations and division by zero.
- `game.play_game()` — Runs the bounded guessing game and returns `True` on a win or `False` when attempts run out.
- `ai_concepts.recommend_activity(energy_level)` — Maps energy levels to a text recommendation through conditional rules.
- `ai_concepts.perceptron_output(inputs, weights, bias)` — Returns the weighted sum and binary step output.
- `ai_concepts.step_activation(weighted_sum)` — Applies the perceptron's threshold rule.

## Possible internship viva / interview questions

1. **What makes this assistant work offline?**  
   All responses are computed locally. Dates use `datetime`; random content and the game use `random`; no request is sent over a network.

2. **How is the user's name remembered?**  
   `main()` stores the returned name in a variable and passes it to command handling for the duration of that process. It is not written to disk.

3. **What is a rule-based system?**  
   It makes decisions from explicit conditions written by a programmer. Here, `recommend_activity` maps an energy level to a recommendation.

4. **How does the calculator avoid crashing on division by zero?**  
   `calculate` raises `ZeroDivisionError` for a zero divisor, and `run_calculator` catches it and displays a helpful message.

5. **What does the perceptron calculate?**  
   It multiplies each input by its matching weight, adds the bias, and passes the result through a step activation.

6. **What is the step activation used here?**  
   It returns `1` for a weighted sum greater than or equal to zero and `0` otherwise.

7. **Is the perceptron in this project a deep-learning model?**  
   No. It is a single simplified unit for demonstration; deep learning uses neural networks with multiple layers.

8. **Why are features separated into modules?**  
   Related code stays together, making it easier to read, explain, test, and maintain.

9. **Why use `try` / `except`?**  
   To handle expected input errors, such as typing text instead of a number, without terminating the assistant.

10. **How could this project be extended?**  
    One could add automated tests, more rule-based commands, or a graphical interface while keeping external services optional. Those are not part of this offline assignment.

## Uploading to GitHub

1. Create a new, empty repository on GitHub (for example, `virtual-ai-assistant`).
2. Open the project folder in VS Code and open its terminal.
3. Initialize Git and add the project files:

   ```text
   git init
   git add main.py greetings.py datetime_utils.py calculator.py content.py game.py ai_concepts.py help_menu.py README.md
   git commit -m "Build offline Mini Alexa assistant"
   ```

4. Add the repository URL provided by GitHub and push the initial branch. For example:

   ```text
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/virtual-ai-assistant.git
   git push -u origin main
   ```

Replace `YOUR-USERNAME` with your GitHub username. Do not upload passwords, access tokens, or other private information.
