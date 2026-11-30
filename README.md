# Print Farm Folktale

A text adventure in Python. You wake up on a concrete floor in a 3D printing bay with 12 turns before the power cuts out. Find filament, print a key card, crack the door code, and get out.

## Requirements

Python 3. The game only uses the standard library (`random` and `time`), so there is nothing to install.

## Running the game

```
python3 game.py
```
or

https://pyterm.hackclub.com/AdityaJainDXB/Print-Farm-Folktale

Type the number of the option you want. `look` and `inventory` are free and don't use a turn.

## Rooms and puzzles

Each move between rooms and each puzzle attempt costs one turn.

- Printer bay: the starting room. Once you have filament, pick option 3 to restart the stuck print and get a key card.
- Filament store: a locked cabinet holds a spool of PLA. Guess the nozzle temperature between 200 and 250 C in six tries. Each guess narrows the range.
- CAD desk: unscramble a 3D printing term to reveal the door code. You get three attempts.
- Door: needs the key card and the correct four-digit code.

## Winning

Escape with at least five turns left for the best ending. Escaping with fewer turns still counts as a win. After each game you can choose to play again.
