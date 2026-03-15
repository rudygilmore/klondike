Klondike solitaire solver

By Rudy Gilmore, 2026-02

# Components
## Data Structures
* Deck (52 cards)
 - Card (suit and value)
* Table
 - stock 
 - tableau piles
 - tableau faceup
 - foundations

## Operations
* Deal (randomize cards and create table)
* Cycle Stock to waste (1 or 3 cards at a time, depending on options)
* top of waste to foundation
* top of waste to top of faceup 
* move top of tableau faceup to foundation
* move entirety of tableau faceup to top of another faceup
* top card in tableau pile to faceup

## Visualizations
* terminal visualization of table using symbols and emoji (e.g. K❤️)
* (future) gui

## Play logic
Operations are prioritized in the following order (highest first):
1) move cards from waste to foundation
2) move cards from tableau faceup pile to foundation
3) top card in tableau pile to faceup
4) move entirety of tableau faceup to top of another faceup
5) top of waste to top of faceup 
6) cycle stock
7) reset stock (if 3 card play option selected)

* At each step, see if there are any possible moves for each of these operations, and execute the first one found.
* If no moves are possible, game is lost (end)
* If foundation contains 52 cards, game is won (end)

## Logging
* At each step, log the step number and the action taken

# Options (set by command line for now, gui in future)
* Whether the stock should be cycled at 1 card per time (once through only), or 3 cards at a time (repeatable)
* Logging locations (default to ./klondike_log_<timestamp>.txt)