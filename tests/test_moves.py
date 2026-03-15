"""Tests for move operations."""

import random

from src.card import Card, Suit
from src.deal import deal
from src.moves import (
    can_cycle_stock,
    cycle_stock,
    flip_tableau,
    tableau_to_foundation,
    tableau_to_tableau,
    waste_to_foundation,
)
from src.table import Table, foundation_index


def test_cycle_stock_turns_cards() -> None:
    t = deal(rng=random.Random(1))
    initial_stock = len(t.stock)
    assert initial_stock > 0
    ok = cycle_stock(t, cards_per_turn=3, repeatable=True)
    assert ok
    assert len(t.stock) == initial_stock - 3
    assert len(t.waste) == 3


def test_cycle_stock_once_through_empty_no_op() -> None:
    t = Table()
    t.stock.extend([Card(Suit.HEARTS, 1)])  # one card
    cycle_stock(t, cards_per_turn=1, repeatable=False)
    assert len(t.stock) == 0
    assert len(t.waste) == 1
    ok = cycle_stock(t, cards_per_turn=1, repeatable=False)
    assert not ok
    assert len(t.waste) == 1


def test_cycle_stock_repeatable_recycles_waste() -> None:
    t = Table()
    t.stock.append(Card(Suit.HEARTS, 1))
    cycle_stock(t, cards_per_turn=1, repeatable=True)
    assert len(t.stock) == 0 and len(t.waste) == 1
    ok = cycle_stock(t, cards_per_turn=1, repeatable=True)
    assert ok
    assert (
        len(t.waste) == 1 and len(t.stock) == 0
    )  # waste went to stock, then 1 turned again


def test_waste_to_foundation_ace() -> None:
    t = Table()
    t.waste.append(Card(Suit.SPADES, 1))
    ok = waste_to_foundation(t)
    assert ok
    assert len(t.waste) == 0
    assert len(t.foundations[foundation_index(Suit.SPADES)]) == 1


def test_waste_to_foundation_not_ace_rejected() -> None:
    t = Table()
    t.waste.append(Card(Suit.SPADES, 2))
    ok = waste_to_foundation(t)
    assert not ok
    assert len(t.waste) == 1


def test_tableau_to_foundation_ace() -> None:
    t = Table()
    _, fu = t.tableau_pile(0)
    fu.append(Card(Suit.HEARTS, 1))
    ok = tableau_to_foundation(t, 0)
    assert ok
    assert len(fu) == 0
    assert len(t.foundations[foundation_index(Suit.HEARTS)]) == 1


def test_tableau_to_tableau_king_on_empty() -> None:
    """King can move to empty pile when pile has at least one facedown."""
    t = Table()
    fd0, fu0 = t.tableau_pile(0)
    _, fu1 = t.tableau_pile(1)
    fd0.append(Card(Suit.CLUBS, 1))  # one facedown so King move is allowed
    fu0.append(Card(Suit.SPADES, 13))
    ok = tableau_to_tableau(t, 0, 1)
    assert ok
    assert len(fu0) == 0 and len(fu1) == 1


def test_tableau_to_tableau_king_no_facedown_rejected() -> None:
    """King cannot move tableau-to-tableau with no facedown cards."""
    t = Table()
    _, fu0 = t.tableau_pile(0)
    _, fu1 = t.tableau_pile(1)
    fu0.append(Card(Suit.SPADES, 13))
    ok = tableau_to_tableau(t, 0, 1)
    assert not ok
    assert len(fu0) == 1 and len(fu1) == 0


def test_tableau_to_tableau_build_down_alternate_color() -> None:
    t = Table()
    _, fu0 = t.tableau_pile(0)
    _, fu1 = t.tableau_pile(1)
    fu1.append(Card(Suit.HEARTS, 7))  # red
    fu0.append(Card(Suit.SPADES, 6))  # black
    ok = tableau_to_tableau(t, 0, 1)
    assert ok
    assert len(fu0) == 0 and len(fu1) == 2


def test_flip_tableau() -> None:
    t = Table()
    fd, fu = t.tableau_pile(0)
    fd.append(Card(Suit.CLUBS, 5))
    ok = flip_tableau(t, 0)
    assert ok
    assert len(fd) == 0 and len(fu) == 1


def test_flip_tableau_requires_empty_faceup() -> None:
    t = Table()
    fd, fu = t.tableau_pile(0)
    fu.append(Card(Suit.CLUBS, 5))
    fd.append(Card(Suit.HEARTS, 3))
    ok = flip_tableau(t, 0)
    # Can't flip while faceup has cards (flip only when faceup empty).
    assert not ok


def test_can_cycle_stock() -> None:
    t = deal(rng=random.Random(2))
    assert can_cycle_stock(t, True)
    while t.stock:
        cycle_stock(t, 3, True)
    assert can_cycle_stock(t, True)
    assert not can_cycle_stock(t, False)
