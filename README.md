# LED Card Table

Twelve card games of light in one place, for blind and sighted players. Choose
a game and play it, and when you leave it you are back at the table. Each game
is complete, with its own menus, keys and high scores.

The classic table is a short list of games. The extended table adds favorites,
players, practice from all games, and games that wait while you play another
one.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-card-table/releases/latest) and run
it. You do not need Python or an administrator password, and no other game has
to be installed. The installer is not signed, so Windows may warn about it. If
there is no release yet, run it from the source code.

To run from the source code, install [uv](https://docs.astral.sh/uv/) and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

[ACCESSIBILITY.md](ACCESSIBILITY.md) tells how to use the table by ear.

## The games

| Game | What it is about | Its own page |
|---|---|---|
| Blackjack | Get closer to 21 than the dealer | [led-blackjack](https://github.com/krperry/led-blackjack) |
| Bridge | Bid with your partner, then take the tricks | [led-bridge](https://github.com/krperry/led-bridge) |
| Crazy Eights | Get rid of your cards first | [led-crazy-eights](https://github.com/krperry/led-crazy-eights) |
| Cribbage | Count to 15, and peg to 121 | [led-cribbage](https://github.com/krperry/led-cribbage) |
| Gin Rummy | Make sets and runs, then knock | [led-gin-rummy](https://github.com/krperry/led-gin-rummy) |
| Go Fish | Ask for cards and collect books | [led-go-fish](https://github.com/krperry/led-go-fish) |
| Hearts | Take no hearts, or take them all | [led-hearts](https://github.com/krperry/led-hearts) |
| Memory Match | Find the pairs | [led-memory-match](https://github.com/krperry/led-memory-match) |
| Poker | Draw a better hand, and bet on it | [led-poker](https://github.com/krperry/led-poker) |
| Solitaire | Klondike, FreeCell and Spider | [led-solitaire](https://github.com/krperry/led-solitaire) |
| Spades | Bid with your partner. Spades are trumps | [led-spades](https://github.com/krperry/led-spades) |
| War | The higher card wins | [led-war](https://github.com/krperry/led-war) |

The rules and keys of a game are in its own Help menu, and on its page. If a
game is missing at the table, the opening words and the page The games in Help
say which.

## How to use the table

Up and Down Arrow choose a game, or press the first letter of its name. Enter
plays it. The game opens in a window of its own. When you leave its main menu
with Escape, you are back at the table, on the same line.

The game keeps what you chose in it, such as its type, also for the next time.

| Key | What it does |
|---|---|
| Up and Down Arrow, Tab | The next line |
| Home and End | The first and the last line |
| A letter | The next line that starts with it, in the main menu and in Practice |
| Enter or Space | Play the game, or choose the line |
| Right Arrow | On a game at the extended table: the page about it. Elsewhere the same as Enter. |
| Left Arrow | Back |
| Escape | Back. In the main menu: close the table. |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |

The mouse also works, but is never needed. No key has to be held down.

## The extended table

Set Table in the main menu to extended. The menu then has more lines:

- **Show:** all games, favorites, recent, or one kind: casino games, games
  with tricks, matching games, easy games, or games for one player.
- **Practice:** the practice of all games. It starts at once and changes
  nothing that the game has saved.
- **Player:** everyone, red, yellow, green or blue.

### The page about a game

Right Arrow on a game opens it:

- **Play**, or **Go on with it** if it is set aside
- **Start a game:** each type of the game, such as original or extended,
  starts at once
- **Favorite:** yes or no
- **Its settings:** those of the table, or its own
- **Learn its sounds:** opens the game at its sound lesson
- **Last played:** what you played, if you played it to the end, and when
- **Close it without going on:** only for a game that is set aside. It asks
  first.

### Put a game aside

Press Escape in a game and choose Put the game aside. Its window goes away and
the game waits. You can play other games meanwhile. Choose it at the table to
go on. It opens stopped, so nobody sees or hears a card before you are ready.

A game waits only as long as the table is open. If you close the table, it
asks first, because these games will end.

### Players

Each player has their own settings, favorites, high scores and games set
aside. So a blind and a sighted player can each have the table as they like
it. Everyone is the player at the start, and shares settings and high scores
with the games that you installed alone. A player is not a password: do not
use it to hide something.

## High scores

High scores in the main menu reads those of all games for this player. To
erase them, use the High scores menu of that game.

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The settings of the table are for all games: sounds, speech, speakers,
volumes, brightness, high contrast and full screen. If you change one of them
in a game, it changes at the table too. The settings that the game had when it
ran alone are not touched.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech.
- Game sounds: on or off
- Announcements: full, short or off
- Speakers: stereo or mono
- Volumes: a master volume and one for each kind of sound
- Display: brightness, high contrast, full screen
- Opening announcement: only the table has one. The games start without
  theirs.
- Try the sound device again
- Restore the default settings: asks first

A game whose settings are its own does not take part in this. That is for a
game that should sound or look different from the others.

Files are in `%APPDATA%\LED Card Table`. Those of the games for everyone are
where the games themselves have them, such as `%APPDATA%\LED War`.

## Opening announcement

An announcer welcomes you each time the table opens. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them with
Windows speech:

    uv run make_announcement.py

To use a better voice, record the words and the last line as two 16-bit WAV
files:

    uv run make_announcement.py --voice words.wav --call shout.wav

## Bring the games up to date

The table has its own copy of each game in `games`, so it needs nothing else.
With the newest games in folders beside this one, run:

    uv run make_games.py

Then run the tests. Do not change the copies by hand. Change the game itself,
and copy it again.

## Build the Windows installer

    pwsh -File build.ps1

This compiles the table with PyInstaller, runs a self-test of the table and of
every game, and makes `dist/LEDCardTableSetup-<version>.exe` with Inno Setup
6. If Inno Setup is not in `C:\tools\Inno Setup 6`, change the path in
`build.ps1`.

The table is made for Windows. Linux and macOS have not been tried.

## Make a release

1. Set the new version in `table.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

## Files

- `table.py`: the menus, players, favorites and games set aside
- `catalog.py`: which games belong to the table, and which are here
- `host.py`: the table's end of a running game
- `seat.py`: the game's end
- `games/`: a copy of each game
- `make_games.py`: makes these copies
- `games_imports.py`: made by it, for PyInstaller
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `shell.py`: menus, speech, settings and the window
- `picture.py` and `panel.py`: the drawing
- `sounds.py`, `tablesounds.py` and `waves.py`: the sounds, made from
  arithmetic
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Card Table and its twelve games are open source under the [MIT
License](LICENSE). They are by Ken Perry and build on [LED
Baseball](https://github.com/krperry/led-baseball) and [LED
Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the table is installed.

Some of the games play like old handhelds. They are fan-made and not connected
with the makers of those. The research of each game tells more.
