def get_user_guess(length):
    """Prompt user until a valid guess is entered."""
    while True:
        guess = input(f"Enter your {length}-letter guess: ").strip().lower()
        if len(guess) != length or not guess.isalpha():
            print("❌ Invalid guess. Try again!")
        else:
            return guess


def play_again():
    """Ask user if they want to play again."""
    choice = input("Do you want to play again? (y/n): ").strip().lower()
    return choice == "y"
