"""Deal: shuffle and lay out the table."""

import random

from src.deck import make_deck, shuffle_deck
from src.table import Table


def deal(
    rng: random.Random | None = None,
) -> Table:
    """
    Create a new deck, shuffle it, and lay out a Klondike table.
    Tableau: 7 piles, pile i has i+1 cards (left to right), top card face up.
    Remaining cards go to stock. Waste and foundations empty.
    """
    deck = make_deck()
    shuffle_deck(deck, rng=rng)
    table = Table()
    idx = 0
    for pile_i in range(7):
        facedown, faceup = table.tableau[pile_i]
        n = pile_i + 1  # 1, 2, ..., 7 cards in pile
        for j in range(n):
            card = deck[idx]
            idx += 1
            if j < n - 1:
                facedown.append(card)
            else:
                faceup.append(card)
    table.stock.extend(deck[idx:])
    return table
