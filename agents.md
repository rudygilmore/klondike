# Agents Guide

## Project Overview
This project is a simulation of the solitaire card game Klondike
We will be creating an execution plan ('execplan') and using that to write project code

## Coding Standards
- Use Python 3.13+
- Use type hints everywhere
- Follow PEP8 formatting
- Prefer pathlib over os.path

## Architecture
- Logic and data structures defined in /src
- Avoid placing logic in main.py.  
- main.py should intake command line options, commence logging, deal cards, and execute game logic until game is won or lost.

## Dependencies
- random for shuffling
- click for CLI interface

## Testing
- Use pytest
- Include edge case coverage

## Safety Rules
- Do not delete user data
- Always confirm destructive actions