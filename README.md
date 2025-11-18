# Blackjack

A command-line implementation of the classic Blackjack (21) card game in Python.

## About

This is a fully-functional Blackjack game that you can play in your terminal. The game follows standard casino Blackjack rules and includes features like:

- Standard 52-card deck
- Dealer AI that follows house rules (hit until 17)
- Blackjack detection (21 with 2 cards)
- Ace value handling (1 or 11)
- Bust detection
- Player choice to hit or stand

## Game Rules

1. The goal is to get as close to 21 as possible without going over
2. Face cards (J, Q, K) are worth 10 points
3. Aces can be worth 1 or 11 points (automatically calculated)
4. Number cards are worth their face value
5. Getting 21 with your first two cards is "Blackjack" and wins immediately
6. The dealer must hit until reaching 17 or higher
7. If you go over 21, you "bust" and lose
8. If the dealer busts, you win
9. If neither busts, the highest hand wins

## Installation

No external dependencies required! This game uses only Python standard library.

```bash
# Clone the repository
git clone <repository-url>
cd Blackjack

# Run the game
python blackjack.py
```

## Requirements

- Python 3.6 or higher

## How to Play

1. Run `python blackjack.py`
2. You'll be dealt two cards and can see one of the dealer's cards
3. Choose to 'hit' (take another card) or 'stand' (keep your current hand)
4. Try to get closer to 21 than the dealer without going over!

## Project Structure

```
Blackjack/
├── README.md           # This file
├── blackjack.py        # Main game file
├── card.py             # Card class
├── deck.py             # Deck class
├── hand.py             # Hand class
└── game.py             # Game controller
```

## Future Enhancements

- [ ] Betting system
- [ ] Multiple players
- [ ] Split hands
- [ ] Double down
- [ ] Insurance
- [ ] Card counting statistics
- [ ] Save/load game state

## License

MIT License - Feel free to use and modify as you wish!

## Contributing

Contributions are welcome! Feel free to submit issues and pull requests.
