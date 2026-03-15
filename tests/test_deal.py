"""Tests for Deal."""

import random

from src.deal import deal
from src.table import Table


def test_deal_returns_table() -> None:
    t = deal()
    assert isinstance(t, Table)


def test_deal_52_cards_total() -> None:
    t = deal()
    stock_count = len(t.stock)
    waste_count = len(t.waste)
    tableau_count = 0
    for fd, fu in t.tableau:
        tableau_count += len(fd) + len(fu)
    foundation_count = t.foundation_count()
    total = stock_count + waste_count + tableau_count + foundation_count
    assert total == 52


def test_deal_tableau_layout() -> None:
    t = deal(rng=random.Random(12345))
    for i in range(7):
        fd, fu = t.tableau_pile(i)
        assert len(fd) + len(fu) == i + 1
        assert len(fu) == 1  # only top card face up


def test_deal_no_duplicate_cards() -> None:
    t = deal(rng=random.Random(999))
    all_cards = list(t.stock) + list(t.waste)
    for fd, fu in t.tableau:
        all_cards.extend(fd)
        all_cards.extend(fu)
    for f in t.foundations:
        all_cards.extend(f)
    assert len(all_cards) == 52
    assert len(set(all_cards)) == 52


def test_deal_reproducible_with_seed() -> None:
    t1 = deal(rng=random.Random(42))
    t2 = deal(rng=random.Random(42))

    def card_ids(t: Table) -> list[str]:
        out = [str(c) for c in t.stock]
        for fd, fu in t.tableau:
            for c in fd + fu:
                out.append(str(c))
        return sorted(out)

    assert card_ids(t1) == card_ids(t2)
