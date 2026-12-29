# Testing

## Automatic tests

    uv run pytest

- `tests/test_table.py`: the menus, missing games, players, favorites, and
  games that start, fail, go aside and come back. The games are stand-ins
  here.
- `tests/test_seat.py`: the real LED War in this process, with a stand-in for
  the table
- `tests/test_real_games.py`: all twelve real games, each in a process of its
  own
- `tests/test_shell.py`: settings, speech, sounds and documents

They use dummy sound and video devices, and also run on GitHub for every push.
The build script starts the compiled table with `--self-test`, which also
tests every game in it.

## Not tested by a program

The focus of real windows, and what a screen reader says when they change. The
tests have no real windows.

## Tests that need a person

None of these had been done when version 1.0.0 was made.

- [ ] JAWS: every menu, and start and leave each game
- [ ] NVDA: the same
- [ ] Windows speech with no screen reader running: the same
- [ ] Put a game aside, play another, and go on with the first
- [ ] Is the focus always where you expect it?
- [ ] A Monarch or another braille display
- [ ] The installer on a computer without Python

## Known limits

- A game that is set aside ends when the table closes.
- Two windows are open while you play. Alt+Tab shows both.
- The installer is not signed.
- Linux and macOS have not been tried.
