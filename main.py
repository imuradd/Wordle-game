from game_logic import load_words, choose_word, evaluate_guess, colorize_guess
from utils import get_user_guess, play_again


def main():
    print("🎯 Welcome to Guess the Word (Terminal Edition)!")
    print("Try to guess the hidden word. Each color means:")
    print("🟩 Correct letter, correct spot")
    print("🟨 Correct letter, wrong spot")
    print("⬜ Letter not in word\n")

    while True:
        word_length = 5
        max_tries = 6

        words = load_words("data/words.txt", word_length)
        target = choose_word(words)


        for attempt in range(1, max_tries + 1):
            print(f"\nAttempt {attempt}/{max_tries}")
            guess = get_user_guess(word_length)
            result = evaluate_guess(guess, target)
            print(colorize_guess(guess, result))

            if all(r == "green" for r in result):
                print(f"🎉 You won in {attempt} tries! The word was {target.upper()}.")
                break
        else:
            print(f"💀 Out of tries! The word was {target.upper()}.")

        if not play_again():
            print("👋 Thanks for playing! Goodbye!")
            break


if __name__ == "__main__":
    main()
