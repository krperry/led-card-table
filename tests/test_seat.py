"""The game's end: settings, what the table hears, and setting aside.

A real game is used, in this process. Its modules have the same names as the
table's, so they are taken away again afterwards.
"""
import json
import sys

import pygame
import pytest
from helpers import ROOT

import seat

FILES = {path.stem for path in (ROOT / "games" / "led-war").glob("*.py")}


class Table:
    """The other end of the line."""
    def __init__(self):
        self.heard, self.answers = [], []

    def send(self, word): self.heard.append(word)
    def poll(self, seconds=0): return bool(self.answers)

    def recv(self):
        if not self.answers:
            raise EOFError
        return self.answers.pop(0)


@pytest.fixture
def sit(tmp_path):
    before = {name: sys.modules.pop(name) for name in FILES
              if name in sys.modules}
    finders = sys.meta_path[:]
    made = []

    def sit(**wishes):
        app_class = made[0] if made else seat.load_game("led-war")
        made[:] = [app_class]
        table, spoken = Table(), []
        app = seat.seated(app_class, table, {
            "folder": str(tmp_path / "LED War"), **wishes})(
                speak=lambda text, interrupt=True: spoken.append(text))
        app.spoken, app.table, app.deaf = spoken, table, app.first
        return app
    yield sit
    sys.meta_path[:] = finders
    for name in FILES:
        sys.modules.pop(name, None)
    sys.modules.update(before)


def run_for(app, seconds):
    for _ in range(round(seconds / 0.02)):
        app.update(0.02)


def saved(tmp_path):
    return json.loads((tmp_path / "LED War" / "settings.json").read_text())


def test_the_modules_are_those_of_the_game(sit):
    app = sit()
    assert app.NAME == "LED War" and app.page == "Main menu"
    assert "led-war" in sys.modules["shell"].__file__
    assert not app.welcoming             # only the table has an announcer


def test_the_settings_of_the_table_count_but_are_not_saved(sit, tmp_path):
    app = sit(settings={"Speakers": "mono", "Game volume": "20",
                        "Nonsense": "1", "Menu volume": "7"})
    assert app.mono and app.chosen["Game volume"] == "20"
    assert app.chosen["Menu volume"] == "60"
    app.set_option("Game type", "extended")
    kept = saved(tmp_path)
    assert kept["Speakers"] == "stereo" and kept["Game volume"] == "80"
    assert "Opening announcement" not in kept    # no choice of its own
    assert kept["Game type"] == "extended"


def test_a_game_at_the_table_has_no_choice_that_the_table_has(sit, tmp_path):
    app = sit(settings={"Game controllers": "on",
                        "Sounds for blind players": "on"})
    assert app.extras_on("Game controllers")
    app.set_option("Sounds for blind players", "off")
    kept = saved(tmp_path)
    assert kept["own"] == [] and "Sounds for blind players" not in kept


def test_a_change_in_the_game_is_told_to_the_table(sit, tmp_path):
    app = sit(settings={"Speakers": "mono"})
    app.set_option("Speakers", "stereo")
    app.set_option("Menu volume", "20")  # not shared
    assert ("setting", "Speakers", "stereo") in app.table.heard
    assert not [word for word in app.table.heard if "Menu volume" in word]
    assert saved(tmp_path)["Menu volume"] == "20"
    app.set_option("Opening announcement", "on")
    assert saved(tmp_path)["Opening announcement"] == "on"


def test_defaults_in_the_game_are_defaults_at_the_table(sit):
    app = sit(settings={"Speakers": "mono"})
    app.restore()
    assert not app.mono
    assert ("setting", "Speakers", "stereo") in app.table.heard


def test_a_wish_starts_the_right_game(sit, tmp_path):
    app = sit(start={"line": "War of Wits", "kind": "extended"})
    app.key(pygame.K_RETURN)             # still held from the table
    assert app.page == "Main menu"
    run_for(app, 1.2)
    assert app.page == "game" and app.line == "War of Wits"
    assert ("playing", "War of Wits") in app.table.heard
    assert saved(tmp_path)["Game type"] == "extended"


def test_practice_does_not_change_the_game_type(sit, tmp_path):
    app = sit(start={"line": "Which card is higher?", "kind": "extended",
                     "practice": True})
    run_for(app, 1.2)
    assert app.page == "game" and app.game_type == "extended"
    app.set_option("Menu volume", "20")
    assert saved(tmp_path)["Game type"] == "classic"


def test_the_sounds_can_be_learned_at_once(sit):
    app = sit(start={"learn": True})
    run_for(app, 1.2)
    assert app.page == "Learn the sounds"
    app.key(pygame.K_ESCAPE)
    assert app.page == "Main menu"


def start(app):
    app.start_play("War", 5)
    run_for(app, 1)
    app.key(pygame.K_SPACE)
    run_for(app, 1)
    app.key(pygame.K_ESCAPE)


def test_a_game_set_aside_goes_on_as_it_was(sit):
    app = sit(aside=True, settings={"Speakers": "stereo"})
    assert seat.ASIDE in app.pages["Game menu"]
    start(app)
    game, ticks = app.game, app.game.ticks
    app.table.answers = [("go on", {"Speakers": "mono"})]
    app.choice = app.page_items().index(seat.ASIDE)
    app.key(pygame.K_RETURN)
    assert app.table.heard[-1] == ("aside",)
    assert app.running and app.page == "Game menu" and app.mono
    count = len(app.spoken)
    run_for(app, 1)
    assert app.game is game and game.ticks == ticks
    assert app.spoken[count:] == ["LED War. The game is stopped. Go on with "
                                  "the game"]
    app.key(pygame.K_RETURN)
    assert app.page == "game"


@pytest.mark.parametrize("cut", [False, True])
def test_a_game_set_aside_ends_with_the_table(sit, cut):
    app = sit(aside=True)
    start(app)
    app.table.answers = [("close",)]
    if cut:                              # the line itself is gone
        app.table.answers = []
        app.table.poll = lambda seconds: True
    app.put_aside()
    assert not app.running


def test_without_the_extended_table_nothing_is_added(sit):
    assert seat.ASIDE not in sit().pages["Game menu"]


def test_the_table_hears_nothing_private(sit):
    """Only which game, that it ended, and settings. No cards or seeds."""
    app = sit(aside=True, settings={"Speakers": "mono"})
    app.start_play("War", 5)
    for _ in range(3000):
        app.key(pygame.K_SPACE)
        run_for(app, 0.2)
        if app.table.heard[-1] == ("ended",):
            break
    assert app.table.heard[0][0] == "here"
    assert app.table.heard[1:] == [("playing", "War"), ("ended",)]


def test_a_game_plays_on_when_the_table_is_gone(sit):
    app = sit()

    def gone(word):
        raise BrokenPipeError
    app.table.send = gone
    start(app)
    assert app.page == "Game menu"


def test_each_game_has_its_own_chance(sit):
    assert len({sit().rng.random() for _ in range(3)}) == 3
