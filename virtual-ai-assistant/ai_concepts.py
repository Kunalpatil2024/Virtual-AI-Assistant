"""Beginner-friendly demonstrations of rule-based AI and a perceptron."""


def recommend_activity(energy_level):
    """Recommend an activity using simple if-elif-else rules."""
    level = energy_level.strip().lower()
    if level == "low":
        return "Try reading a book or taking a relaxing break."
    elif level == "medium":
        return "Try going for a walk or working on a small hobby."
    else:
        return "Try a more active task, such as a workout or a bike ride."


def run_activity_recommendation(input_fn=None, output_fn=None):
    """Ask about energy and display a rule-based recommendation."""
    if input_fn is None:
        input_fn = input
    if output_fn is None:
        output_fn = print

    energy_level = input_fn(
        "\nHow is your energy level: low, medium, or high? "
    ).strip().lower()
    if energy_level not in ("low", "medium", "high"):
        output_fn("Please choose low, medium, or high.")
        return
    output_fn("Recommendation: {}".format(recommend_activity(energy_level)))


def step_activation(weighted_sum):
    """Return 1 when the weighted sum is zero or greater; otherwise return 0."""
    return 1 if weighted_sum >= 0 else 0


def perceptron_output(inputs, weights, bias):
    """Calculate a perceptron's weighted sum and return its step activation."""
    if len(inputs) != len(weights):
        raise ValueError("The number of inputs must match the number of weights.")
    weighted_sum = sum(value * weight for value, weight in zip(inputs, weights)) + bias
    return weighted_sum, step_activation(weighted_sum)


def _read_number(prompt, input_fn):
    """Read one numeric value, giving a clear error for invalid input."""
    try:
        return float(input_fn(prompt))
    except ValueError as error:
        raise ValueError("Please enter a valid number.") from error


def run_perceptron_demo(input_fn=None, output_fn=None):
    """Prompt for two inputs, two weights, and a bias, then show the result."""
    if input_fn is None:
        input_fn = input
    if output_fn is None:
        output_fn = print

    output_fn("\nPerceptron demo: enter two numeric inputs, two weights, and a bias.")
    try:
        inputs = [
            _read_number("Input 1: ", input_fn),
            _read_number("Input 2: ", input_fn),
        ]
        weights = [
            _read_number("Weight 1: ", input_fn),
            _read_number("Weight 2: ", input_fn),
        ]
        bias = _read_number("Bias: ", input_fn)
        weighted_sum, output = perceptron_output(inputs, weights, bias)
    except ValueError as error:
        output_fn("Invalid input: {}".format(error))
        return

    output_fn(
        "Weighted sum = ({} x {}) + ({} x {}) + {} = {}".format(
            format(inputs[0], "g"),
            format(weights[0], "g"),
            format(inputs[1], "g"),
            format(weights[1], "g"),
            format(bias, "g"),
            format(weighted_sum, "g"),
        )
    )
    output_fn("Step activation output: {}".format(output))
