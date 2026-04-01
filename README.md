# Blackjack Python Game

A simple command-line Blackjack game built with Python.

This project was created to practice Python fundamentals such as:

-functions
-loops
-conditionals
-list
-user input
-basic game logic

## Features 

- Deals random cards to the player and computer
- calculates scores automatically
- Handles Blackjack correctly
- Adjusts Ace value from 11 to 1 when needed
- Lets the player choose to hit or pass
- Computer draws until it reaches 17
- Allows multiple rounds

## How the Game Works

- Both the player and computer start with 2 cards
- The player can choose to:
	- type 'y' to draw another card
	- type 'n' to pass
- A Blackjack is represented by a score of '0'
- If a player goes over 21, they lose
- The computer keeps drawing until its score is at least 17
- Final score are compared and the winner is displayed

##Project Files

- 'main.py' - main game logic
- 'art.py' - contains the game logo used in the program

## How to Run

1. Make sure Python is installed
2. Download or clone this repository
3. open the project folder in your terminal
4. Run: 

'''bash
python main.py

Example Output:

Do you want to play a game of BlackJack? Type 'y' or 'n': y


.------.            _     _            _    _            _
|A_  _ |.          | |   | |          | |  (_)          | |
|( \/ ).-----.     | |__ | | __ _  ___| | ___  __ _  ___| | __
| \  /|K /\  |     | '_ \| |/ _` |/ __| |/ / |/ _` |/ __| |/ /
|  \/ | /  \ |     | |_) | | (_| | (__|   <| | (_| | (__|   <
`-----| \  / |     |_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\_\\
      |  \/ K|                            _/ |
      `------'                           |__/

Your cards: [2, 11], current score: 13
Computer's first card: 9
Type 'y' to get another card or 'n' to pass: y
Your cards: [2, 11, 1], current score: 14
Computer's first card: 9
Type 'y' to get another card or 'n' to pass: y
Your cards: [2, 11, 1, 2], current score: 16
Computer's first card: 9
Type 'y' to get another card or 'n' to pass: y
Your cards: [2, 1, 2, 11, 1], current score: 17
Computer's first card: 9
Type 'y' to get another card or 'n' to pass: n
Your final hand: [2, 1, 2, 11, 1], final score: 17
Computer's final hand: [9, 10], final score: 19
You lose!
Do you want to play a game of BlackJack? Type 'y' or 'n':