import random
def deal_card():
    """Returns a random card from the deck"""
    cards=[11,2,3,4,5,6,7,8,9,10,10,10,10]
    card = random.choice(cards)
    return card

def calculate_score(cards):
    """"Take a list of cards and return the calculated score from the cards"""
    if sum(cards) == 21 and len(cards) == 2:
        return 0

    if 11 in cards and sum(cards)>21:
        cards.remove(11)
        cards.append(1)

    return sum(cards)

def compare(u_score, c_score):
    if u_score == c_score:
        return "Draw"
    elif c_score == 0:
        return "You Lose,the opponent has a blackjack"
    elif u_score == 0:
        return "You win with a blackjack"
    elif u_score > 21:
        return "You went over.You lose"
    elif c_score > 21:
        return "User won"
    elif u_score > c_score:
        return "User win"
    else:
        return "You loose"
def play_game():
    user_cards = []
    computer_cards = []
    computer_score = -1
    user_score = -1
    is_game_over = False

    for _ in range(2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())

    while not is_game_over:
        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)
        print(f"Your cards :{user_cards} and your score is {user_score}")
        print(f"Computers first card :{computer_cards[0]}")
        if user_score == 0 or computer_score == 0 or user_score > 21:
            is_game_over=True
        else:
            user_should_deal = input("type 'y' to get another card and type 'n' to pass")
            if user_should_deal == 'y':
                user_cards.append(deal_card())
            else:
                is_game_over = True

    while computer_score!=0 and computer_score < 17:
        computer_cards.append(deal_card())
        computer_score = calculate_score(computer_cards)

    print(compare(user_score,computer_score))

while input("Do you want to play the game of blackjack ?Type 'yes' or 'no'") == 'yes':
    print("\n"*20)
    play_game()





