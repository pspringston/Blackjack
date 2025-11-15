"""
Card module for Blackjack game.
Defines the Card class representing a single playing card.
"""


class Card:
    """
    Represents a single playing card.

    Attributes:
        suit (str): The suit of the card (Hearts, Diamonds, Clubs, Spades)
        rank (str): The rank of the card (2-10, J, Q, K, A)
    """

    # Card suits
    SUITS = ['Hearts', 'Diamonds', 'Clubs', 'Spades']

    # Card ranks
    RANKS = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']

    # Card values for Blackjack
    VALUES = {
        '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9, '10': 10,
        'J': 10, 'Q': 10, 'K': 10, 'A': 11  # Ace is 11 by default, can be 1
    }

    def __init__(self, suit, rank):
        """
        Initialize a card with a suit and rank.

        Args:
            suit (str): The suit of the card
            rank (str): The rank of the card

        Raises:
            ValueError: If suit or rank is invalid
        """
        if suit not in self.SUITS:
            raise ValueError(f"Invalid suit: {suit}")
        if rank not in self.RANKS:
            raise ValueError(f"Invalid rank: {rank}")

        self.suit = suit
        self.rank = rank

    def get_value(self):
        """
        Get the Blackjack value of the card.

        Returns:
            int: The value of the card (Aces return 11, will be handled in Hand class)
        """
        return self.VALUES[self.rank]

    def is_ace(self):
        """
        Check if the card is an Ace.

        Returns:
            bool: True if the card is an Ace, False otherwise
        """
        return self.rank == 'A'

    def __str__(self):
        """
        String representation of the card.

        Returns:
            str: A readable string representation (e.g., "Ace of Spades")
        """
        return f"{self.rank} of {self.suit}"

    def __repr__(self):
        """
        Developer-friendly representation of the card.

        Returns:
            str: A representation useful for debugging
        """
        return f"Card(suit='{self.suit}', rank='{self.rank}')"
