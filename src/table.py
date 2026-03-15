"""Table layout: stock, tableau, foundations."""

from src.card import Card, Suit

# Stock: face-down cards not yet in play (list, top = last).
# Waste: turned from stock; top = last; when cycling, waste feeds stock.
# Tableau: 7 piles of facedown + faceup cards (top = last).
# Foundations: 4 piles, one per suit (S, H, D, C); top = last.


def foundation_index(suit: Suit) -> int:
    """Foundation index 0..3 for given suit (matches Suit enum order)."""
    return list(Suit).index(suit)


class Table:
    """Game table: stock, waste, 7 tableau piles, and 4 foundations."""

    __slots__ = ("_stock", "_waste", "_tableau", "_foundations")

    def __init__(self) -> None:
        self._stock: list[Card] = []
        self._waste: list[Card] = []
        # 7 piles: each (facedown list, faceup list)
        self._tableau: list[tuple[list[Card], list[Card]]] = [
            ([], []) for _ in range(7)
        ]
        # 4 foundations (Spades, Hearts, Diamonds, Clubs)
        self._foundations: list[list[Card]] = [[] for _ in range(4)]

    @property
    def stock(self) -> list[Card]:
        return self._stock

    @property
    def waste(self) -> list[Card]:
        return self._waste

    @property
    def tableau(self) -> list[tuple[list[Card], list[Card]]]:
        return self._tableau

    @property
    def foundations(self) -> list[list[Card]]:
        return self._foundations

    def foundation_count(self) -> int:
        """Total cards in all foundations (win when 52)."""
        return sum(len(f) for f in self._foundations)

    def tableau_pile(self, index: int) -> tuple[list[Card], list[Card]]:
        """Get pile 0..6. Returns (facedown, faceup)."""
        return self._tableau[index]

    def __str__(self) -> str:
        """Display stock, waste, foundations, and tableau for terminal."""
        lines: list[str] = []
        # Stock (face-down): count only. Waste: visible cards, top = last.
        if self._stock:
            stock_str = f"Stock: {len(self._stock)}"
        else:
            stock_str = "Stock: []"
        waste_str = (
            "Waste: " + " ".join(str(c) for c in self._waste)
            if self._waste
            else "Waste: -"
        )
        lines.append(f"{stock_str}  {waste_str}")
        # Foundations: 4 piles (S, H, D, C), top card or -
        fparts = [
            str(self._foundations[i][-1]) if self._foundations[i] else "-"
            for i in range(4)
        ]
        lines.append("Foundations: " + "  ".join(fparts))
        # Tableau: 7 piles, facedown count then face-up cards (bottom to top)
        for i in range(7):
            fd, fu = self._tableau[i]
            if fd:
                pile_str = f"{len(fd)}x ??"
            else:
                pile_str = ""
            if fu:
                cards = " ".join(str(c) for c in fu)
                pile_str = (pile_str + " ").strip()
                pile_str = (pile_str + " " + cards).strip()
            if not pile_str:
                pile_str = "-"
            lines.append(f"Tableau {i}: {pile_str}")
        return "\n".join(lines)
