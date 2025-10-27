# 🎯 Guess the Word (Terminal Edition)

A simple Wordle-style guessing game for your terminal.

## How it works
- The game chooses a random 5-letter word.
- You have 6 tries to guess it.
- Each guess gives you color-coded feedback:
  - 🟩 Green: Correct letter and position
  - 🟨 Yellow: Letter in the word but wrong spot
  - ⬜ Gray: Letter not in the word

## Run the game
python3 main.py


## File structure
Wordle-game/
├── main.py
├── game_logic.py
├── utils.py
├── data/
│ └── words.txt