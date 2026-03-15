"""Tests for Card and Suit."""

import pytest

from src.card import SUIT_SYMBOLS, VALUE_NAMES, Card, Suit, is_black, is_red


def test_card_suit_and_value() -> None:
    c = Card(Suit.HEARTS, 1)
    assert c.suit == Suit.HEARTS
    assert c.value == 1


def test_card_value_bounds() -> None:
    Card(Suit.SPADES, 1)
    Card(Suit.SPADES, 13)
    with pytest.raises(ValueError):
        Card(Suit.CLUBS, 0)
    with pytest.raises(ValueError):
        Card(Suit.DIAMONDS, 14)


def test_card_display() -> None:
    c = Card(Suit.HEARTS, 13)
    assert "K" in str(c)
    assert "❤️" in str(c) or "heart" in str(c).lower()


def test_card_equality() -> None:
    a = Card(Suit.HEARTS, 7)
    b = Card(Suit.HEARTS, 7)
    c = Card(Suit.SPADES, 7)
    assert a == b
    assert a != c


def test_card_hash() -> None:
    a = Card(Suit.HEARTS, 7)
    b = Card(Suit.HEARTS, 7)
    assert hash(a) == hash(b)


def test_suit_symbols_defined() -> None:
    for s in Suit:
        assert s in SUIT_SYMBOLS


def test_value_names_1_to_13() -> None:
    for v in range(1, 14):
        assert v in VALUE_NAMES


def test_is_red_is_black() -> None:
    assert is_red(Suit.HEARTS)
    assert is_red(Suit.DIAMONDS)
    assert not is_red(Suit.SPADES)
    assert not is_red(Suit.CLUBS)
    assert is_black(Suit.SPADES)
    assert is_black(Suit.CLUBS)
    assert not is_black(Suit.HEARTS)
