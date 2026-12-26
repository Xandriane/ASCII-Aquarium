# ASCII Aquarium CTF
A small Capture-The-Flag puzzle: Look at fish swim across your terminal, maybe some of them carry a hidden message?

## Goal
Find the right fish, put them in order, decode them and check your flag

## Clue
> Follow those against the current, from the surface down

## Play
Needs Python 3.10+. On Windows, first run `pip install windows-curses`.
```
python aquarium.py  # press q to quit
python check.py
```

## How it works
The animation uses `curses`. Each fish shows binary; decoys add noise. `check.py` compares the SHA-256 hash of your guess with a stored hash, so the plain flag isn't written in the checker. 

### Limitations
The bits are in the source code, so reading it makes the puzzle easier. No spoilers are included here. 