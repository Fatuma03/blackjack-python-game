import random
from art import logo

def deal_card():
    """Return a random card from the deck"""
    cards=[11,2,3,4,5,6,7,8,9,10,10,10]
    return random.choice(cards)
   

def calculate_score(cards):
    """Takes a list of cards and return the score"""
    if sum(cards) == 21 and len(cards)==2:
        return 0
    while sum(cards) >21 and 11 in cards:
        cards.remove(11)
        cards.append(1)
    return sum(cards)


def compare_score(user_score, computer_score):
    """Compare final scores and print the result."""
    if user_score == computer_score:
        print("its a draw")
    elif user_score ==0:
        print("You win with Blackjack")
    elif computer_score ==0:
        print("You lose. Opponent has Blackjack.")
    elif user_score >21:
        print("You went over. You lose")
    elif computer_score >21:
        print("You win! Opponent went over")
    elif user_score > computer_score:
        print("You win!")
    else:
        print("You lose!")

def play_game():
    """Run one Round of Blackjack."""
    print(logo)
    user_cards=[]
    computer_cards=[]
    
    for _ in range(2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())

    is_game_over = False

    while not is_game_over:
        user_score= calculate_score(user_cards)
        computer_score= calculate_score(computer_cards)

        print(f"Your cards: {user_cards}, current score: {user_score}")
        print(f"Computer's first card: {computer_cards[0]}")

        if user_score ==0 or computer_score ==0 or user_score>21:
            is_game_over =  True
        else:
            user_should_deal= input("Type 'y' to get another card or 'n' to pass: ").lower()
            if user_should_deal == "y":
                user_cards.append(deal_card())
            else:
                is_game_over = True

    while computer_score != 0 and computer_score <17:
        computer_cards.append(deal_card())
        computer_score = calculate_score(computer_cards)

    user_score = calculate_score(user_cards)
    computer_score = calculate_score(computer_cards)

    print(f"Your final hand: {user_cards}, final score: {user_score}")
    print(f"Computer's final hand: {computer_cards}, final score: {computer_score}")
    
    compare_score(user_score, computer_score)
    
play_again = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ").lower()

while play_again =="y":   
    print("\n"*20)
    play_game()
    play_again = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ").lower()
    

