# Blackjack Python Game

A simple command-line Blackjack game built with Python.

This project was created to practice Python fundamentals such as:

- functions
- loops
- conditionals
- lists
- user input
- basic game logic

## Features

- Deals random cards to the player and computer
- Calculates scores automatically
- Handles Blackjack correctly
- Adjusts Ace value from 11 to 1 when needed
- Lets the player choose to hit or pass
- Computer draws until it reaches 17
- Allows multiple rounds

## How the Game Works

- Both the player and computer start with 2 cards
- The player can choose to:
  - type `y` to draw another card
  - type `n` to pass
- A Blackjack is represented by a score of `0`
- If a player goes over 21, they lose
- The computer keeps drawing until its score is at least 17
- Final scores are compared and the winner is displayed

## Project Files

- `main.py` - main game logic
- `art.py` - contains the game logo used in the program

## How to Run

1. Make sure Python is installed
2. Download or clone this repository
3. Open the project folder in your terminal
4. Run:

```bash
python main.py
```

## Example Output:

```text
Do you want to play a game of Blackjack? Type 'y' or 'n': y

Your cards: [10, 7], current score: 17
Computer's first card: 9
Type 'y' to get another card or 'n' to pass: n

Your final hand: [10, 7], final score: 17
Computer's final hand: [9, 8], final score: 17
It's a draw.
Do you want to play a game of Blackjack? Type 'y' or 'n':
```

## What I Learned

Through this project, I practiced:

- writing reusable functions
- building game logic step by step
- using loops and conditionals
- handling special cases like Blackjack and Aces
- improving code readability with docstrings

## Future Improvements

Possible future improvements include:

- input validation for invalid user entries
- better screen clearing
- score tracking across rounds
- using a full deck simulation

## Author

Fatuma Ibrahim
