#!/usr/bin/env python3
"""
Blackjack Game - Main Entry Point

A command-line implementation of the classic casino card game Blackjack (21).

Usage:
    python blackjack.py

Author: Blackjack Development Team
License: MIT
"""

from game import Game


def main():
    """
    Main function to start the Blackjack game.
    """
    try:
        game = Game()
        game.start()
    except KeyboardInterrupt:
        print("\n\nGame interrupted. Thanks for playing!")
    except Exception as e:
        print(f"\nAn error occurred: {e}")
        print("Please report this issue if it persists.")


if __name__ == "__main__":
    main()
