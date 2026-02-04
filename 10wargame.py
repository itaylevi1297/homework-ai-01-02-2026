import random

cards = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

card_values = {
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
    "10": 10,
    "J": 11,
    "Q": 12,
    "K": 13,
    "A": 14
}

player_score = 0
computer_score = 0

while player_score < 10 and computer_score < 10:
    player_card = random.choice(cards)
    computer_card = random.choice(cards)

    print("Player card:", player_card)
    print("Computer card:", computer_card)

    if card_values[player_card] > card_values[computer_card]:
        player_score += 1
        print("Player wins the round (+1 point)")
    elif card_values[computer_card] > card_values[player_card]:
        computer_score += 1
        print("Computer wins the round (+1 point)")
    else:
        print("Draw – no points awarded")

    print("Score:")
    print("Player:", player_score)
    print("Computer:", computer_score)
    print("-" * 20)

if player_score == 10:
    print("Player wins the game!")
else:
    print("Computer wins the game!")
