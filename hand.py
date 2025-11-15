"""
Hand module for Blackjack game.
Defines the Hand class representing a player's or dealer's hand.
"""


class Hand:
    """
    Represents a hand of cards in Blackjack.

    Attributes:
        cards (list): List of Card objects in the hand
        owner (str): Name of the hand owner (e.g., "Player", "Dealer")
    """

    def __init__(self, owner="Player"):
        """
        Initialize an empty hand.

        Args:
            owner (str): The owner of this hand (default: "Player")
        """
        self.cards = []
        self.owner = owner

    def add_card(self, card):
        """
        Add a card to the hand.

        Args:
            card (Card): The card to add to the hand
        """
        self.cards.append(card)

    def get_value(self):
        """
        Calculate the total value of the hand.
        Handles Aces intelligently (counts as 11 or 1 to avoid busting).

        Returns:
            int: The total value of the hand
        """
        value = 0
        aces = 0

        # First pass: count all cards, treating Aces as 11
        for card in self.cards:
            value += card.get_value()
            if card.is_ace():
                aces += 1

        # Second pass: convert Aces from 11 to 1 if needed to avoid busting
        while value > 21 and aces > 0:
            value -= 10  # Convert an Ace from 11 to 1
            aces -= 1

        return value

    def is_blackjack(self):
        """
        Check if the hand is a Blackjack (21 with exactly 2 cards).

        Returns:
            bool: True if the hand is a Blackjack, False otherwise
        """
        return len(self.cards) == 2 and self.get_value() == 21

    def is_busted(self):
        """
        Check if the hand is busted (value over 21).

        Returns:
            bool: True if busted, False otherwise
        """
        return self.get_value() > 21

    def clear(self):
        """
        Remove all cards from the hand.
        """
        self.cards = []

    def __str__(self):
        """
        String representation of the hand.

        Returns:
            str: A readable string showing all cards and total value
        """
        cards_str = ", ".join(str(card) for card in self.cards)
        return f"{self.owner}'s hand: [{cards_str}] (Value: {self.get_value()})"

    def show_partial(self):
        """
        Show only the first card (used for dealer's initial hand).

        Returns:
            str: String showing only the first card
        """
        if len(self.cards) == 0:
            return f"{self.owner}'s hand: [Empty]"
        return f"{self.owner}'s hand: [{self.cards[0]}, Hidden]"

    def __repr__(self):
        """
        Developer-friendly representation of the hand.

        Returns:
            str: Representation useful for debugging
        """
        return f"Hand(owner='{self.owner}', cards={len(self.cards)}, value={self.get_value()})"
