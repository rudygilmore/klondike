# Klondike Solitaire — Project Plan

**Sources:** [agents.md](agents.md), [README.md](README.md), [rules.txt](rules.txt).  
**Execution checklist:** [execplan.md](execplan.md).

---

## Goals

- **Primary:** Build a correct simulation of the solitaire game Klondike that can run to a win or loss automatically using a fixed move-priority strategy.
- **Deliverables:**
  - Core game logic (deal, legal moves, win/loss) in a testable library under `src/`.
  - Command-line entrypoint that accepts options, starts logging, deals once, and runs the game until win or loss.
  - Terminal visualization of the table (e.g. card symbols/emoji like `K❤️`).
  - Step-by-step logging (step number and action) to a configurable file (default `./klondike_log_<timestamp>.txt`).
- **Out of scope for this plan:** GUI, undo/redo, user-driven play (manual move choice), or multiple deal variants beyond the two stock options below. These will be implemented in future changes.

---

## Assumptions

- **Rules:** Standard 52-card deck, no jokers. Tableau: seven fanned piles (left to right 1..7 cards), top card face-up; stock face-down; four foundations built Ace→King by suit; tableau builds down by alternate colors; face-up runs move as a unit; empty tableau pile accepts only a King (or a run with a King). Win = 52 cards in foundations; loss = no legal move.
- **Stock/waste:** Cards turned from stock go to a “waste” pile; play is from the top of waste. Two supported modes (per README): (1) turn 1 card at a time, single pass through stock only; (2) turn 3 cards at a time, repeatable (waste is recycled back under stock when stock is empty—reset stock).
- **Strategy:** The program follows a fixed priority order each step (README 1–7); it does not search for optimal play or alternate strategies.
- **Environment:** Python 3.13+; type hints and PEP8; pathlib for paths. No user data is deleted; destructive actions require confirmation (agents.md).
- **Dependencies:** Only `random` (stdlib) and `click` (CLI) are required for the planned scope; tests use pytest.

---

## Architecture Decisions

| Decision | Rationale |
|----------|-----------|
| **Logic in `/src`** | Keeps game rules and data structures in one place; main.py stays thin (agents.md). |
| **Thin main.py** | main.py: parse CLI (click), init logging, call deal, run game loop until win/loss. No move logic or table representation in main. |
| **Explicit waste pile** | Matches rules: cards turned from stock go to waste; play is from the top of waste (and from tableau/foundations). Simplifies “cycle stock” and “top of waste to foundation/tableau”. |
| **Table as single object** | One Table type holds stock, waste, 7 tableau piles (each with facedown + faceup lists), and 4 foundations. Mutated by move functions. |
| **Move functions return bool** | Each move (e.g. waste_to_foundation, cycle_stock) returns whether it was applied; play loop tries in priority order until one returns True or all fail. |
| **Separate “can_*” helpers** | Optional predicates (e.g. can_waste_to_foundation) support the play loop and tests without duplicating move logic. |
| **Logging in play layer** | Step number and action are logged inside the play loop (e.g. in `src/play.py`), not in main; main only configures the log destination (e.g. file path). |
| **CLI options only** | Stock mode (1 vs 3 cards, once-through vs repeatable) and log file path are CLI options; no config file in scope. |

---

## Steps to Implement

Aligned with [execplan.md](execplan.md):

1. **Setup & data structures** — Create `src/`, dependencies (click, pytest), Card (suit, value, display), Deck (52 cards), tests for Card and Deck.
2. **Table & deal** — Table (stock, waste, tableau, foundations); Deal (shuffle, layout); tests for Table and Deal.
3. **Movement operations** — Follow README priority order (1→7): waste→foundation; tableau→foundation; flip tableau (top card in pile to faceup); tableau→tableau (run); waste→tableau; cycle stock; reset stock (if 3-card play selected). Unit tests for each move (valid/invalid, boundaries).
4. **Play loop** — Single-step function that tries moves in priority order 1→7; loop until win (52 in foundations) or loss (no move). Log each step (number + action).
5. **CLI & main** — main.py: click options (stock 1 vs 3, log path), init logging, deal once, run play loop, exit. Terminal visualization of table.
6. **Polish & safety** — No user data deletion; confirm destructive actions; PEP8, type hints, pathlib.

---

## Risks & Edge Cases

| Risk / Edge case | Mitigation |
|------------------|------------|
| **Invalid move applied** | Move functions validate before mutating (e.g. foundation accepts only next card in suit; tableau only alternate-color build-down, King on empty). Unit tests for rejected moves. |
| **Priority order wrong** | Play loop implements exact README order (1→7); tests with deterministic seed to assert first available move type. |
| **Stock/waste semantics** | README uses “waste” for the visible pile; implement “once through” vs “repeatable” (reset stock when 3-card option) in cycle_stock. |
| **Run movement** | Only move valid runs (descending, alternate colors); empty pile accepts King only. Tests for multi-card moves and invalid runs. |
| **Flip only when face-up empty** | Flip is allowed only when a pile has facedown cards and no face-up cards (standard rule). Test that flip is rejected when face-up is non-empty. |
| **Log file unwritable** | Handle open/write errors (e.g. log to stderr or fail fast with clear message); use pathlib for path. |
| **Endless loop** | Loop terminates on win (foundation_count == 52) or when step() returns False (no move). No undo; state is deterministic given seed. |
| **Future destructive actions** | Safety rule: any feature that could delete user data must require explicit confirmation. |

---

## Validation Approach

- **Unit tests (pytest):** Card/Deck (creation, uniqueness, display, bounds). Table (initial state, foundation index). Deal (52 cards, layout 1..7, no duplicates, reproducible with seed). Each move: valid and invalid cases, boundaries (Ace to empty foundation, King to empty pile, alternate-color tableau).
- **Integration / play tests:** Play loop respects priority (e.g. with deterministic seed, assert first move matches expected type). Win: seed that leads to 52 in foundations (if feasible) or assert termination. Loss: seed or table state with no moves; assert game ends in loss.
- **Manual / smoke:** Run from CLI with default and overridden options; confirm log file content and terminal display; confirm win or loss exit.
- **Code quality:** PEP8, type hints throughout, pathlib for file paths; no game logic in main.py.
