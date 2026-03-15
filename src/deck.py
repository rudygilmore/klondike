"""Deck of 52 cards."""

import random

from src.card import Card, Suit


def make_deck() -> list[Card]:
    """Return a new standard 52-card deck (unshuffled)."""
    return [Card(suit, value) for suit in Suit for value in range(1, 14)]


def shuffle_deck(deck: list[Card], rng: random.Random | None = None) -> None:
    """Shuffle deck in place. If rng is given, use it for reproducibility."""
    (rng or random).shuffle(deck)
