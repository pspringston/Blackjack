"""
Game module for Blackjack.
Defines the Game class that controls the flow of a Blackjack game.
"""

from deck import Deck
from hand import Hand


class Game:
    """
    Controls the flow of a Blackjack game.

    Attributes:
        deck (Deck): The deck of cards used in the game
        player_hand (Hand): The player's hand
        dealer_hand (Hand): The dealer's hand
    """

    def __init__(self):
        """
        Initialize a new Blackjack game.
        """
        self.deck = Deck()
        self.player_hand = Hand("Player")
        self.dealer_hand = Hand("Dealer")

    def deal_initial_cards(self):
        """
        Deal the initial two cards to both player and dealer.
        """
        # Clear any existing cards
        self.player_hand.clear()
        self.dealer_hand.clear()

        # Deal two cards to each
        for _ in range(2):
            self.player_hand.add_card(self.deck.deal_card())
            self.dealer_hand.add_card(self.deck.deal_card())

    def show_initial_hands(self):
        """
        Display the initial hands (dealer shows only one card).
        """
        print("\n" + "="*50)
        print(self.dealer_hand.show_partial())
        print(self.player_hand)
        print("="*50)

    def show_all_hands(self):
        """
        Display both hands completely.
        """
        print("\n" + "="*50)
        print(self.dealer_hand)
        print(self.player_hand)
        print("="*50)

    def player_turn(self):
        """
        Handle the player's turn.

        Returns:
            bool: True if player didn't bust, False if player busted
        """
        while True:
            # Check for blackjack
            if self.player_hand.is_blackjack():
                print("\n🎉 BLACKJACK! You got 21!")
                return True

            # Check for bust
            if self.player_hand.is_busted():
                print("\n💥 BUST! You went over 21!")
                return False

            # Ask player for action
            choice = input("\nWould you like to [H]it or [S]tand? ").strip().upper()

            if choice == 'H':
                card = self.deck.deal_card()
                self.player_hand.add_card(card)
                print(f"\nYou drew: {card}")
                print(self.player_hand)
            elif choice == 'S':
                print("\nYou chose to stand.")
                return True
            else:
                print("Invalid choice. Please enter 'H' to hit or 'S' to stand.")

    def dealer_turn(self):
        """
        Handle the dealer's turn.
        Dealer must hit until reaching 17 or higher.

        Returns:
            bool: True if dealer didn't bust, False if dealer busted
        """
        print("\n" + "-"*50)
        print("Dealer's turn...")
        print("-"*50)

        # Reveal dealer's full hand
        print(self.dealer_hand)

        # Dealer hits until 17 or higher
        while self.dealer_hand.get_value() < 17:
            card = self.deck.deal_card()
            self.dealer_hand.add_card(card)
            print(f"\nDealer drew: {card}")
            print(self.dealer_hand)

        # Check for bust
        if self.dealer_hand.is_busted():
            print("\n💥 Dealer BUSTS!")
            return False

        print(f"\nDealer stands with {self.dealer_hand.get_value()}")
        return True

    def determine_winner(self):
        """
        Determine and announce the winner.
        """
        player_value = self.player_hand.get_value()
        dealer_value = self.dealer_hand.get_value()

        print("\n" + "="*50)
        print("FINAL RESULTS")
        print("="*50)
        self.show_all_hands()

        if self.player_hand.is_blackjack() and not self.dealer_hand.is_blackjack():
            print("\n🎉 BLACKJACK! YOU WIN! 🎉")
        elif self.dealer_hand.is_blackjack() and not self.player_hand.is_blackjack():
            print("\n😞 Dealer has Blackjack. You lose.")
        elif player_value > dealer_value:
            print(f"\n🎉 YOU WIN! ({player_value} vs {dealer_value}) 🎉")
        elif dealer_value > player_value:
            print(f"\n😞 You lose. ({player_value} vs {dealer_value})")
        else:
            print(f"\n🤝 PUSH! It's a tie! ({player_value} vs {dealer_value})")

    def play_round(self):
        """
        Play a complete round of Blackjack.

        Returns:
            bool: True to continue playing, False to quit
        """
        # Deal initial cards
        self.deal_initial_cards()
        self.show_initial_hands()

        # Check for immediate blackjack
        if self.player_hand.is_blackjack():
            print("\n🎉 BLACKJACK! You got 21!")
            if not self.dealer_hand.is_blackjack():
                print("Checking dealer's hand...")
                self.show_all_hands()
                if not self.dealer_hand.is_blackjack():
                    print("\n🎉 YOU WIN WITH BLACKJACK! 🎉")
                else:
                    print("\n🤝 PUSH! Dealer also has Blackjack!")
            else:
                self.show_all_hands()
                print("\n🤝 PUSH! Both have Blackjack!")
            return self.ask_play_again()

        # Player's turn
        if not self.player_turn():
            # Player busted
            self.show_all_hands()
            print("\n😞 You lose!")
            return self.ask_play_again()

        # Dealer's turn
        if not self.dealer_turn():
            # Dealer busted, player wins
            self.show_all_hands()
            print("\n🎉 YOU WIN! Dealer busted! 🎉")
            return self.ask_play_again()

        # Determine winner
        self.determine_winner()

        return self.ask_play_again()

    def ask_play_again(self):
        """
        Ask the player if they want to play another round.

        Returns:
            bool: True to play again, False to quit
        """
        while True:
            choice = input("\nWould you like to play again? [Y/N] ").strip().upper()
            if choice == 'Y':
                # Create a new deck if running low on cards
                if self.deck.cards_remaining() < 15:
                    print("\nShuffling a new deck...")
                    self.deck = Deck()
                return True
            elif choice == 'N':
                return False
            else:
                print("Invalid choice. Please enter 'Y' for yes or 'N' for no.")

    def start(self):
        """
        Start the Blackjack game and handle multiple rounds.
        """
        print("="*50)
        print(" "*15 + "BLACKJACK")
        print("="*50)
        print("\nWelcome to Blackjack!")
        print("Try to get as close to 21 as possible without going over.")
        print("Face cards are worth 10, Aces are worth 1 or 11.")
        print("Dealer must hit until reaching 17 or higher.")

        # Play rounds until player quits
        while self.play_round():
            pass

        print("\n" + "="*50)
        print("Thanks for playing Blackjack!")
        print("="*50)
