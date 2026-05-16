import random

# Card values
card_values = {
    "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9, "10": 10,
    "J": 10, "Q": 10, "K": 10, "A": 11
}


def create_deck():
    deck = []
    for card in card_values:
        deck.extend([card] * 4)  
    random.shuffle(deck)
    return deck


def calculate_hand_value(hand):
    value = sum(card_values[card] for card in hand)
    aces = hand.count('A')
    while value > 21 and aces:
        value -= 10
        aces -= 1
    return value


def print_hands(player_hand, dealer_hand, reveal_dealer=False):
    print("\nYour hand: ", player_hand, " Total value:", calculate_hand_value(player_hand))
    if reveal_dealer:
        print("Dealer's hand: ", dealer_hand, " Total value:", calculate_hand_value(dealer_hand))
    else:
        print("Dealer's hand: ['{}', '?']".format(dealer_hand[0]))

def blackjack():
    
    deck = create_deck()
    player_hand = [deck.pop(), deck.pop()]
    dealer_hand = [deck.pop(), deck.pop()]

    # Gam
    while True:
        print_hands(player_hand, dealer_hand)
        
        player_total = calculate_hand_value(player_hand)
        if player_total == 21:
            print("Blackjack! You win!")
            break
        elif player_total > 21:
            print("You busted! Dealer wins.")
            break
        

        action = input("Do you want to (H)it or (S)tand? ").lower()
        if action == 'h':
            player_hand.append(deck.pop())
        elif action == 's':
            break
        else:
            print("Invalid choice, please choose 'H' for Hit or 'S' for Stand.")

    while calculate_hand_value(dealer_hand) < 17:
        dealer_hand.append(deck.pop())

    print_hands(player_hand, dealer_hand, reveal_dealer=True)

    dealer_total = calculate_hand_value(dealer_hand)
    if dealer_total > 21:
        print("Dealer busted! You win!")
    elif dealer_total > player_total:
        print("Dealer wins!")
    elif dealer_total < player_total:
        print("You win!")
    else:
        print("It's a tie!")

if __name__ == "__main__":
    blackjack()
