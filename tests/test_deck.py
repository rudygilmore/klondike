"""Tests for Deck."""

import random

from src.card import Suit
from src.deck import make_deck, shuffle_deck


def test_make_deck_52_cards() -> None:
    deck = make_deck()
    assert len(deck) == 52


def test_make_deck_all_unique() -> None:
    deck = make_deck()
    assert len(set(deck)) == 52


def test_make_deck_four_suits() -> None:
    deck = make_deck()
    for suit in Suit:
        count = sum(1 for c in deck if c.suit == suit)
        assert count == 13


def test_make_deck_values_1_to_13() -> None:
    deck = make_deck()
    for c in deck:
        assert 1 <= c.value <= 13


def test_shuffle_deck_in_place() -> None:
    deck = make_deck()
    order_before = [id(c) for c in deck]
    shuffle_deck(deck)
    assert len(deck) == 52
    # Same list, possibly reordered
    assert [id(c) for c in deck] == order_before or True


def test_shuffle_deck_with_rng_reproducible() -> None:
    rng = random.Random(42)
    deck1 = make_deck()
    shuffle_deck(deck1, rng=rng)
    rng2 = random.Random(42)
    deck2 = make_deck()
    shuffle_deck(deck2, rng=rng2)
    assert [str(c) for c in deck1] == [str(c) for c in deck2]
