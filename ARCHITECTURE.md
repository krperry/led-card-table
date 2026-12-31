# Architecture

| File | Job |
|---|---|
| `main.py` | decides whether this process is the table or a game |
| `table.py` | the table's `App`: menus, players, favorites, what was played |
| `catalog.py` | the known games, other names of their folders, and what `table.json` tells about them |
| `host.py` | `Seat`: starts the process of a game and listens to it |
| `seat.py` | runs in that process, around the game's own `App` |
| `make_games.py` | copies the games, for the maker of the table |
| `shell.py`, `panel.py`, `waves.py`, `tablesounds.py` | the same as in all LED games |
| `together.py` | what the game shares with the pack: settings, reports, updates |
| `crashlog.py`, `speech.py`, `dialog.py`, `updates.py` | the log, safe speech, questions with buttons, new versions |

## One process for each game

The table starts its own program again with `--card FOLDER`. In LED Games,
which starts everything with `--game`, both are used. `seat.py` puts the
folder of the game before everything else, so the game finds its own
`shell.py` and not the table's.

The game is not changed. `seat.seated()` makes a class on top of its `App`.
That class puts on the settings of the table, keeps them out of the game's own
file, uses the folder of the player, can start one line of the game at once,
and has the line Put the game aside.

## What they tell each other

Both ends talk over a local pipe that needs a random key. The table sends its
wishes once, and later only go on or close. The game sends only these words:

| Word | Meaning |
|---|---|
| `here` | it runs, with its process number |
| `playing` | a game was started, with its menu line |
| `ended` | it was played to the end |
| `setting` | the player changed a shared setting |
| `aside` | its window is hidden now |

Cards, scores and seeds are never sent. High scores are read from the files of
the games. If the pipe breaks, a game that is played goes on, and a game that
is set aside ends.

## Set aside

The process stays alive with a hidden window and waits. Nothing is written to
disk, so there is no file with anyone's cards. That is also why it cannot last
longer than the table.

## Files of the players

| File | What is in it |
|---|---|
| `table.json` | the chosen player, and classic or extended |
| `settings.json` | the settings of a player |
| `games.json` | favorites, games with their own settings, and what was played last |
| `players/NAME/` | the same for each other player, with the folders of their games |

All are written to a new file which then replaces the old one. Values that
make no sense are ignored.

## Focus

Windows lets a program bring another window to the front only if it has the
focus itself. So the one that goes away allows the other one to do it, with
`AllowSetForegroundWindow`.

`assets/help.html` is made from README.md and ACCESSIBILITY.md by
`make_help.py`.
