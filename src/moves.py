"""Move operations for Klondike.

Each function returns True if the move was made.
"""

from src.card import Card, is_black, is_red
from src.table import Table, foundation_index


def _waste_top(table: Table) -> Card | None:
    """Top card of waste (visible), or None if waste empty."""
    if not table.waste:
        return None
    return table.waste[-1]


def _foundation_can_accept(foundation: list[Card], card: Card) -> bool:
    """Foundation builds Ace (1) to King (13) by same suit."""
    if not foundation:
        return card.value == 1
    top = foundation[-1]
    return top.suit == card.suit and top.value == card.value - 1


def _tableau_can_accept(tableau_faceup: list[Card], card: Card) -> bool:
    """Return whether ``card`` can be placed on a tableau faceup run.

    Tableau builds down by alternate colors. Empty pile accepts only a King.
    """
    if not tableau_faceup:
        return card.value == 13
    top = tableau_faceup[-1]
    if is_red(top.suit) and not is_red(card.suit):
        return top.value == card.value + 1
    if is_black(top.suit) and not is_black(card.suit):
        return top.value == card.value + 1
    return False


def cycle_stock(
    table: Table,
    cards_per_turn: int,
    repeatable: bool,
) -> bool:
    """
    Turn cards from stock to waste. cards_per_turn is 1 or 3.
    If stock empty and repeatable: put waste back on stock, then turn again.
    Returns True if any cards were turned (or waste was recycled).
    """
    if table.stock:
        n = min(cards_per_turn, len(table.stock))
        for _ in range(n):
            table.waste.append(table.stock.pop())
        return True
    if repeatable and table.waste:
        # Put waste back under stock; earliest wasted card ends up at bottom.
        table.stock.extend(reversed(table.waste))
        table.waste.clear()
        # Now turn again
        if table.stock:
            n = min(cards_per_turn, len(table.stock))
            for _ in range(n):
                table.waste.append(table.stock.pop())
            return True
    return False


def waste_to_foundation(table: Table) -> bool:
    """Move top of waste to foundation if valid. Returns True if moved."""
    card = _waste_top(table)
    if card is None:
        return False
    fi = foundation_index(card.suit)
    if _foundation_can_accept(table.foundations[fi], card):
        table.foundations[fi].append(table.waste.pop())
        return True
    return False


def waste_to_tableau(table: Table, pile_index: int) -> bool:
    """Move top of waste to tableau pile ``pile_index`` (0..6).

    Returns True if moved.
    """
    card = _waste_top(table)
    if card is None:
        return False
    _, faceup = table.tableau_pile(pile_index)
    if _tableau_can_accept(faceup, card):
        faceup.append(table.waste.pop())
        return True
    return False


def tableau_to_foundation(table: Table, pile_index: int) -> bool:
    """Move top faceup card from tableau pile to foundation.

    Returns True if moved.
    """
    _, faceup = table.tableau_pile(pile_index)
    if not faceup:
        return False
    card = faceup[-1]
    fi = foundation_index(card.suit)
    if _foundation_can_accept(table.foundations[fi], card):
        table.foundations[fi].append(faceup.pop())
        return True
    return False


def tableau_to_tableau(table: Table, from_pile: int, to_pile: int) -> bool:
    """Move the entire faceup pile from ``from_pile`` to ``to_pile``.

    The faceup run must be a descending, alternate-color sequence.
    Moves are not allowed if the bottom card is a King and the from-pile
    has no facedown cards. Returns True if moved.
    """
    if from_pile == to_pile:
        return False
    facedown_from, faceup_from = table.tableau_pile(from_pile)
    _, faceup_to = table.tableau_pile(to_pile)
    if not faceup_from:
        return False
    bottom = faceup_from[0]
    if bottom.value == 13 and not facedown_from:
        return False
    num_cards = len(faceup_from)
    # Check the whole faceup pile is a valid run (descending, alternate colors)
    for i in range(num_cards - 1):
        lower = faceup_from[-(i + 1)]
        upper = faceup_from[-(i + 2)]
        if upper.value != lower.value + 1:
            return False
        if is_red(upper.suit) == is_red(lower.suit):
            return False
    if not _tableau_can_accept(faceup_to, bottom):
        return False
    to_move = [faceup_from.pop() for _ in range(num_cards)]
    to_move.reverse()
    faceup_to.extend(to_move)
    return True


def flip_tableau(table: Table, pile_index: int) -> bool:
    """Turn top facedown card of pile to faceup. Returns True if flipped."""
    facedown, faceup = table.tableau_pile(pile_index)
    if not facedown or faceup:
        # Flip only when we have facedown cards and no faceup cards.
        return False
    faceup.append(facedown.pop())
    return True


# --- Helpers for play logic: can we do any move of this kind? ---


def can_waste_to_foundation(table: Table) -> bool:
    card = _waste_top(table)
    if card is None:
        return False
    fi = foundation_index(card.suit)
    return _foundation_can_accept(table.foundations[fi], card)


def can_waste_to_tableau(table: Table) -> bool:
    card = _waste_top(table)
    if card is None:
        return False
    for i in range(7):
        _, faceup = table.tableau_pile(i)
        if _tableau_can_accept(faceup, card):
            return True
    return False


def can_tableau_to_foundation(table: Table) -> bool:
    for i in range(7):
        _, faceup = table.tableau_pile(i)
        if not faceup:
            continue
        card = faceup[-1]
        fi = foundation_index(card.suit)
        if _foundation_can_accept(table.foundations[fi], card):
            return True
    return False


def can_flip_tableau(table: Table) -> bool:
    for i in range(7):
        facedown, faceup = table.tableau_pile(i)
        if facedown and not faceup:
            return True
    return False


def can_tableau_to_tableau(table: Table) -> bool:
    for from_pile in range(7):
        facedown_from, faceup_from = table.tableau_pile(from_pile)
        if not faceup_from:
            continue
        bottom = faceup_from[0]
        if bottom.value == 13 and not facedown_from:
            continue
        num_cards = len(faceup_from)
        valid = True
        for i in range(num_cards - 1):
            lower = faceup_from[-(i + 1)]
            upper = faceup_from[-(i + 2)]
            if upper.value != lower.value + 1 or is_red(upper.suit) == is_red(
                lower.suit
            ):
                valid = False
                break
        if not valid:
            continue
        for to_pile in range(7):
            if to_pile == from_pile:
                continue
            _, faceup_to = table.tableau_pile(to_pile)
            if _tableau_can_accept(faceup_to, bottom):
                return True
    return False


def can_cycle_stock(table: Table, repeatable: bool) -> bool:
    if table.stock:
        return True
    return repeatable and bool(table.waste)
