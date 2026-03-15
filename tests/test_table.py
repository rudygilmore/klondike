"""Tests for Table."""

from src.card import Suit
from src.table import Table, foundation_index


def test_table_init() -> None:
    t = Table()
    assert len(t.stock) == 0
    assert len(t.waste) == 0
    assert len(t.tableau) == 7
    assert len(t.foundations) == 4
    assert t.foundation_count() == 0


def test_tableau_piles_empty() -> None:
    t = Table()
    for i in range(7):
        fd, fu = t.tableau_pile(i)
        assert fd == []
        assert fu == []


def test_foundation_index() -> None:
    assert foundation_index(Suit.SPADES) == 0
    assert foundation_index(Suit.HEARTS) == 1
    assert foundation_index(Suit.DIAMONDS) == 2
    assert foundation_index(Suit.CLUBS) == 3


def test_table_str_sections() -> None:
    """str(table) includes Stock, Waste, Foundations, and Tableau lines."""
    t = Table()
    s = str(t)
    assert "Stock:" in s
    assert "Waste:" in s
    assert "Foundations:" in s
    assert "Tableau 0:" in s
    assert "Tableau 6:" in s


def test_table_str_after_deal_has_cards() -> None:
    """str(table) after deal shows card symbols (e.g. suit or value)."""
    import random

    from src.deal import deal

    t = deal(rng=random.Random(42))
    s = str(t)
    assert "Stock:" in s
    assert "Waste:" in s
    # At least one card face-up on tableau or in waste/foundation
    assert "❤" in s or "♠" in s or "♦" in s or "♣" in s or "K" in s or "A" in s
