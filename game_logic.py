import random


GREEN = "\033[42m\033[30m"
YELLOW = "\033[43m\033[30m"
GRAY = "\033[47m\033[30m"
RESET = "\033[0m"


def load_words(file_path="data/words.txt", length=5):
    """Load a list of words of a specific length."""
    with open(file_path, "r") as f:
        words = [w.strip().lower() for w in f.readlines()]
    return [w for w in words if len(w) == length]


def choose_word(word_list):
    """Pick a random target word."""
    return random.choice(word_list)


def evaluate_guess(guess, target):
    """Return list of statuses: 'green', 'yellow', 'gray'."""
    guess = guess.lower()
    target = target.lower()

    result = ["gray"] * len(guess)
    remaining = list(target)

    for i, (g, t) in enumerate(zip(guess, target)):
        if g == t:
            result[i] = "green"
            remaining[i] = None

    for i, g in enumerate(guess):
        if result[i] == "gray" and g in remaining:
            result[i] = "yellow"
            remaining[remaining.index(g)] = None

    return result


def colorize_guess(guess, result):
    """Return colored feedback string."""
    output = []
    for ch, status in zip(guess, result):
        if status == "green":
            output.append(f"{GREEN}{ch.upper()}{RESET}")
        elif status == "yellow":
            output.append(f"{YELLOW}{ch.upper()}{RESET}")
        else:
            output.append(f"{GRAY}{ch.upper()}{RESET}")
    return " ".join(output)
