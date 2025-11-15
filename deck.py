"""
Deck module for Blackjack game.
Defines the Deck class representing a deck of playing cards.
"""

import random
from card import Card


class Deck:
    """
    Represents a deck of 52 playing cards.

    Attributes:
        cards (list): List of Card objects in the deck
    """

    def __init__(self):
        """
        Initialize a standard 52-card deck and shuffle it.
        """
        self.cards = []
        self.build()
        self.shuffle()

    def build(self):
        """
        Build a standard 52-card deck with all suits and ranks.
        """
        self.cards = []
        for suit in Card.SUITS:
            for rank in Card.RANKS:
                self.cards.append(Card(suit, rank))

    def shuffle(self):
        """
        Shuffle the deck randomly.
        """
        random.shuffle(self.cards)

    def deal_card(self):
        """
        Deal (remove and return) one card from the deck.

        Returns:
            Card: The card dealt from the deck

        Raises:
            IndexError: If the deck is empty
        """
        if len(self.cards) == 0:
            raise IndexError("Cannot deal from an empty deck")
        return self.cards.pop()

    def cards_remaining(self):
        """
        Get the number of cards remaining in the deck.

        Returns:
            int: Number of cards left in the deck
        """
        return len(self.cards)

    def __str__(self):
        """
        String representation of the deck.

        Returns:
            str: Description of the deck
        """
        return f"Deck with {len(self.cards)} cards"

    def __repr__(self):
        """
        Developer-friendly representation of the deck.

        Returns:
            str: Representation useful for debugging
        """
        return f"Deck(cards={len(self.cards)})"
