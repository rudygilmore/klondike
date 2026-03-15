# Klondike execution plan

**Reference:** [README.md](README.md) (components, operations, options), [plan.md](plan.md) (goals, assumptions, architecture), [agents.md](agents.md) (standards), [rules.txt](rules.txt) (game rules).

---

## Phase 1: Setup and data structures

- [ ] 1.1 Project setup: `src/` package, `requirements.txt` with click; Python 3.13+, type hints, pathlib
- [ ] 1.2 Card (suit, value, display e.g. K❤️)
- [ ] 1.3 Deck (52 cards)
- [ ] 1.4 Tests: Card, Deck (pytest, edge cases)

---

## Phase 2: Table and deal

- [ ] 2.1 Table (stock, waste, tableau piles, tableau faceup, foundations)
- [ ] 2.2 Deal (shuffle, layout: 7 tableau piles, rest to stock)
- [ ] 2.3 Tests: Table, Deal (correct counts, no duplicate cards)
- [ ] 2.4 Table.__str__: display stock, waste, foundations, tableau (symbols/emoji)

---

## Phase 3: Movement operations (README priority order 1→7)

- [ ] 3.1 Top of waste → foundation (when valid)
- [ ] 3.2 Top of tableau faceup → foundation
- [ ] 3.3 Top card of tableau pile → faceup (flip)
- [ ] 3.4 Tableau faceup run → another tableau faceup (build down alternate colors)
- [ ] 3.5 Top of waste → tableau faceup (when valid)
- [ ] 3.6 Cycle stock to waste (1 or 3 cards; once through vs repeatable)
- [ ] 3.7 Reset stock (if 3-card play selected: recycle waste back under stock)
- [ ] 3.8 Unit tests for all moves (valid/invalid, boundaries)

---

## Phase 4: Play loop and win/loss

- [ ] 4.1 Play logic: priority order 1→7 (README), execute first available move per step
- [ ] 4.2 Terminate: win when foundation has 52 cards; loss when no move possible
- [ ] 4.3 Log each step: step number and action taken
- [ ] 4.4 Tests: win path (e.g. deterministic seed), loss when stuck, priority order

---

## Phase 5: CLI and main entrypoint

- [ ] 5.1 main.py: click CLI; options for stock 1 vs 3 cards, log file path (default `./klondike_log_<timestamp>.txt`)
- [ ] 5.2 main.py: start logging, run Deal, run game loop until win/loss (no game logic in main.py)
- [ ] 5.3 Terminal visualization: table with symbols/emoji (e.g. K❤️)

---

## Phase 6: Polish and safety

- [ ] 6.1 No user data deletion; confirm any destructive actions
- [ ] 6.2 PEP8, type hints throughout, pathlib for file paths
