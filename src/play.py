"""Play loop: apply moves in priority order until win or loss."""

import logging
from typing import Literal

from src.moves import (
    can_cycle_stock,
    can_waste_to_foundation,
    cycle_stock,
    flip_tableau,
    tableau_to_foundation,
    tableau_to_tableau,
    waste_to_foundation,
    waste_to_tableau,
)
from src.table import Table

Result = Literal["win", "loss"]
StepResult = Literal["moved_other", "moved_cycle", "no_move"]


def _do_waste_to_foundation(table: Table) -> tuple[bool, str]:
    card = table.waste[-1] if table.waste else None
    if card and waste_to_foundation(table):
        return True, str(card)
    return False, ""


def _do_tableau_to_foundation(table: Table) -> tuple[bool, str]:
    for i in range(7):
        _, faceup = table.tableau_pile(i)
        if not faceup:
            continue
        card = faceup[-1]
        if tableau_to_foundation(table, i):
            return True, f"pile {i} {card}"
    return False, ""


def _do_flip(table: Table) -> tuple[bool, str]:
    for i in range(7):
        facedown, faceup = table.tableau_pile(i)
        if facedown and not faceup:
            card = facedown[-1]
            if flip_tableau(table, i):
                return True, f"pile {i} {card}"
    return False, ""


def _do_tableau_to_tableau(table: Table) -> tuple[bool, str]:
    for from_pile in range(7):
        _, faceup_from = table.tableau_pile(from_pile)
        if faceup_from:
            cards_str = " ".join(str(c) for c in faceup_from)
        else:
            cards_str = ""
        for to_pile in range(7):
            if from_pile == to_pile:
                continue
            if tableau_to_tableau(table, from_pile, to_pile):
                return True, f"{from_pile}->{to_pile} ({cards_str})"
    return False, ""


def _do_waste_to_tableau(table: Table) -> tuple[bool, str]:
    for i in range(7):
        card = table.waste[-1] if table.waste else None
        if card and waste_to_tableau(table, i):
            return True, f"{card} pile {i}"
    return False, ""


def step(
    table: Table,
    cards_per_turn: int,
    repeatable_stock: bool,
    step_number: int,
    log: logging.Logger,
    consecutive_cycle_count: int = 0,
) -> StepResult:
    """Try one step using the priority order (README 1-7).

    Returns \"moved_other\" or \"moved_cycle\" if a move was made, and
    \"no_move\" if no move is possible. Loss also occurs if cycle_stock
    would be called more than N times in a row, where
    N = (current stock size or waste size) // cards_per_turn.
    """
    # 1) move cards from stock (waste) to foundation
    if can_waste_to_foundation(table):
        ok, detail = _do_waste_to_foundation(table)
        if ok:
            log.info("Step %d: waste -> foundation (%s)", step_number, detail)
            return "moved_other"

    # 2) move cards from tableau faceup pile to foundation
    ok, detail = _do_tableau_to_foundation(table)
    if ok:
        log.info("Step %d: tableau -> foundation (%s)", step_number, detail)
        return "moved_other"

    # 3) top card in tableau pile to faceup (flip)
    ok, detail = _do_flip(table)
    if ok:
        log.info("Step %d: flip (%s)", step_number, detail)
        return "moved_other"

    # 4) move entirety of tableau faceup to another faceup
    ok, detail = _do_tableau_to_tableau(table)
    if ok:
        log.info("Step %d: tableau -> tableau (%s)", step_number, detail)
        return "moved_other"

    # 5) top of stock (waste) to tableau faceup
    ok, detail = _do_waste_to_tableau(table)
    if ok:
        log.info("Step %d: waste -> tableau (%s)", step_number, detail)
        return "moved_other"

    # 6) cycle stock (7) reset is inside cycle_stock when repeatable
    if can_cycle_stock(table, repeatable_stock):
        # Loss if we would exceed N consecutive cycles; see play_until_end.
        waste_len_before = len(table.waste)
        if cycle_stock(table, cards_per_turn, repeatable_stock):
            upturned = table.waste[waste_len_before:]
            upturned_str = ", ".join(str(c) for c in upturned)
            log.info(
                "Step %d: cycle stock (upturned: %s)",
                step_number,
                upturned_str,
            )
            return "moved_cycle"

    log.info("Step %d: no move (no legal move available)", step_number)
    return "no_move"


def play_until_end(
    table: Table,
    cards_per_turn: int,
    repeatable_stock: bool,
    log: logging.Logger,
) -> Result:
    """Run the game loop until win or loss.

    Returns \"win\" if foundations have 52 cards, \"loss\" if no move.
    Loss also occurs if cycle_stock is called more than N times in a row,
    where N = stock_size // cards_per_turn.
    """
    max_consecutive_cycles = 1 + len(table.stock) // cards_per_turn
    step_number = 0
    consecutive_cycle_count = 0
    while step_number < 1_000:
        if table.foundation_count() == 52:
            log.info("Game won: foundations contain 52 cards")
            return "win"
        step_number += 1
        result = step(
            table,
            cards_per_turn,
            repeatable_stock,
            step_number,
            log,
            consecutive_cycle_count=consecutive_cycle_count,
        )
        if result == "no_move":
            log.info("Game lost: no legal move available")
            return "loss"
        if result == "moved_cycle":
            consecutive_cycle_count += 1
            if consecutive_cycle_count >= max_consecutive_cycles:
                log.info("Game lost: consecutive cycle limit exceeded")
                return "loss"
        else:
            consecutive_cycle_count = 0
