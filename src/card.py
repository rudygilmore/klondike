"""Card and suit types for Klondike."""

from enum import Enum
from typing import Final


class Suit(Enum):
    """Card suit."""

    SPADES = "spades"
    HEARTS = "hearts"
    DIAMONDS = "diamonds"
    CLUBS = "clubs"


# Display symbols for terminal (e.g. K❤️)
SUIT_SYMBOLS: Final[dict[Suit, str]] = {
    Suit.SPADES: "♠️",
    Suit.HEARTS: "❤️",
    Suit.DIAMONDS: "♦️",
    Suit.CLUBS: "♣️",
}

# Value 1 = Ace (low), 13 = King
VALUE_NAMES: Final[dict[int, str]] = {
    1: "A",
    2: "2",
    3: "3",
    4: "4",
    5: "5",
    6: "6",
    7: "7",
    8: "8",
    9: "9",
    10: "10",
    11: "J",
    12: "Q",
    13: "K",
}


def is_red(suit: Suit) -> bool:
    """Return True if suit is red (hearts, diamonds)."""
    return suit in (Suit.HEARTS, Suit.DIAMONDS)


def is_black(suit: Suit) -> bool:
    """Return True if suit is black (spades, clubs)."""
    return suit in (Suit.SPADES, Suit.CLUBS)


class Card:
    """A single playing card with suit and value (1=Ace low, 13=King)."""

    __slots__ = ("_suit", "_value")

    def __init__(self, suit: Suit, value: int) -> None:
        if not 1 <= value <= 13:
            raise ValueError("value must be 1..13")
        self._suit = suit
        self._value = value

    @property
    def suit(self) -> Suit:
        return self._suit

    @property
    def value(self) -> int:
        return self._value

    def __repr__(self) -> str:
        return f"Card({self._suit.name}, {self._value})"

    def __str__(self) -> str:
        """Display form e.g. K❤️."""
        name = VALUE_NAMES.get(self._value, str(self._value))
        sym = SUIT_SYMBOLS.get(self._suit, self._suit.name[0])
        return f"{name}{sym}"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Card):
            return NotImplemented
        return self._suit == other._suit and self._value == other._value

    def __hash__(self) -> int:
        return hash((self._suit, self._value))
