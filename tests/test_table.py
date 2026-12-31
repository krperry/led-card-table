"""The table: its menus, players, favorites, and games that come and go."""
import json
import shutil
from datetime import date

import pygame
import pytest
from helpers import ROOT, heard, make_app, run_for

import host
import shell
import table
from catalog import KINDS, KNOWN, find_games
from panel import BOARD, HEIGHT, ROW, WIDTH
from table import (CLOSE, EVERYONE, EXTENDED, FAVORITE, FAVORITES, LEARN_IT,
                   MAIN, MORE, PLAY, PLAYER, RECENT, SETTINGS, SHOW, START,
                   TABLE)

TITLES = [title for _, title, *_ in KNOWN]


class FakeSeat:
    """A game that does what the test says."""
    def __init__(self, folder, wishes):
        self.folder, self.wishes = folder, wishes
        self.words, self.code, self.told = [], None, []

    def take_words(self):
        words, self.words = self.words, []
        return words

    def poll(self): return self.code
    def go_on(self, settings): self.told.append(("go on", settings))
    def close(self): self.told.append(("close",))


@pytest.fixture
def make(tmp_path):
    def make(extended=True, **more):
        app = make_app(tmp_path, **more)
        app.welcoming, app.seats = False, []

        def sit(folder, wishes):
            app.seats.append(FakeSeat(folder, wishes))
            return app.seats[-1]
        app.SEAT = sit
        if extended:
            app.set_option(TABLE, EXTENDED)
        return app
    return make


@pytest.fixture
def app(make):
    return make()


def go(app, line):
    """Go to a line with Down Arrow."""
    for _ in app.page_items():
        if app.page_items()[app.choice].startswith(line):
            return
        app.key(pygame.K_DOWN)
    pytest.fail(f"{line} is not in {app.page_items()}")


def choose(app, *lines):
    for line in lines:
        go(app, line)
        app.key(pygame.K_RETURN)


def leave(app, code=0, *words):
    app.playing.words += words
    app.playing.code = code
    run_for(app, 0.1)
    assert not app.playing


# ---- the menus -------------------------------------------------------------
def test_the_classic_table_has_the_games_and_little_else(make):
    app = make(extended=False)
    assert app.pages[MAIN] == [*TITLES, TABLE, "High scores", "Settings",
                               "Help", "Check for updates"]
    app.key(pygame.K_RIGHT)              # the same as Enter here
    assert app.seats[0].folder == "led-blackjack"
    assert not app.seats[0].wishes["aside"]


def test_the_extended_table_adds_to_it(app):
    assert app.pages[MAIN] == [*TITLES, SHOW, "Practice", TABLE, PLAYER,
                               "High scores", "Settings", "Help",
                               "Check for updates"]
    assert app.page_items()[0] == "Blackjack. Get closer to 21 than the " \
                                  "dealer"


def test_every_page_opens_speaks_and_draws(app):
    seen = set()

    def visit(page):
        if page in seen:
            return
        seen.add(page)
        app.back = [(MAIN, 0)]
        app.show_page(page)
        assert app.page_items() and app.spoken[-1]
        app.draw()
        for line in app.pages.get(page, []):
            if line in app.pages or line in app.TEXTS or \
                    line in app.options or line in (
                        shell.LEARN, shell.QUIZ, "High scores"):
                visit(line)
    visit(MAIN)
    app.open_more(app.games[0])
    visit(MORE)
    assert set(app.options) <= seen


def test_every_game_can_be_found_with_arrows_and_letters(app):
    for title in TITLES:
        app.key(pygame.K_DOWN)
    app.key(pygame.K_HOME)
    found = []
    for _ in range(3):
        app.key(pygame.K_b)
        found.append(app.page_items()[app.choice].split(".")[0])
    assert found == ["Bridge", "Blackjack", "Bridge"]
    before = app.choice
    app.key(pygame.K_z)
    assert app.choice == before and app.running


def test_the_mouse_can_choose_a_game(app):
    app.draw()
    area = app.picture_area()
    app.click((area.x + 600 * area.w // WIDTH, area.y + (
        BOARD.y + 20 + 2 * ROW + 20) * area.h // HEIGHT))
    assert app.seats[0].folder == "led-crazy-eights"


def test_skipping_the_announcement_starts_nothing(tmp_path):
    app = make_app(tmp_path)
    assert app.welcoming
    app.key(pygame.K_RETURN)
    assert not app.welcoming and not app.playing and app.page == MAIN
    run_for(app, 0.6)
    assert "Blackjack" in app.spoken[-1]


def test_f1_tells_the_keys_and_then_opens_the_help(app, monkeypatch):
    opened = []
    monkeypatch.setattr(shell.webbrowser, "open",
                        lambda url: opened.append(url) or True)
    app.key(pygame.K_F1)
    assert "Right Arrow tells more" in app.spoken[-1]
    app.draw()
    app.key(pygame.K_F1)
    assert opened and opened[0].endswith("help.html")


# ---- which games are here --------------------------------------------------
def test_missing_games_and_other_names(tmp_path):
    place = tmp_path / "games"
    for folder, name in (("led-war", "led-war"), ("led-poker", "LED_Video-"
                         "Poker"), ("led-go-fish", "led-gofish")):
        shutil.copytree(ROOT / "games" / folder, place / name)
    (place / "led-hearts").mkdir()       # an empty folder is no game
    (place / "led-golf").mkdir()
    games, missing = find_games(place)
    assert [(g.title, g.folder) for g in games] == [
        ("Go Fish", "led-gofish"), ("Poker", "LED_Video-Poker"),
        ("War", "led-war")]
    assert len(missing) == 9 and "Hearts" in missing
    assert find_games(tmp_path / "nothing") == ([], TITLES)


@pytest.mark.parametrize("here", [["led-war"], []])
def test_a_table_with_missing_games_says_so_and_works(
        tmp_path, monkeypatch, here):
    place = tmp_path / "games"
    place.mkdir()
    for name in here:
        shutil.copytree(ROOT / "games" / name, place / name)
        (place / name / "table.json").write_text("nonsense")
    monkeypatch.setattr(table.App, "PLACE", place)
    app = make_app(tmp_path)
    app.stop_welcome()
    app.greet(0)
    run_for(app, 0.1)
    assert f"{12 - len(here)} games missing" in app.spoken[-1]
    assert app.pages[MAIN][:-5] == ["War"] * len(here)
    assert "Missing at this table: Blackjack" in " ".join(
        app.TEXTS[table.WHICH])
    for _ in app.page_items():
        app.key(pygame.K_DOWN)
        app.draw()
    app.set_option(TABLE, EXTENDED)
    if here:                             # no facts: only playing is left
        app.open_more(app.games[0])
        assert START not in app.pages[MORE]


# ---- games come and go -----------------------------------------------------
def test_a_game_starts_and_comes_back_to_its_line(app):
    choose(app, "Hearts")
    seat = app.playing
    assert seat.folder == "led-hearts" and seat.wishes["aside"]
    assert "start" not in seat.wishes
    app.key(pygame.K_DOWN)
    assert "still open" in app.spoken[-1] and len(app.seats) == 1
    leave(app, 0, ("playing", "Hearts"), ("ended",))
    count = len(app.spoken)
    app.key(pygame.K_ESCAPE)             # the one that left the game
    assert app.running
    run_for(app, 1)
    assert app.spoken[count:] == [
        "LED Card Table. Hearts. Take no hearts, or take them all"]
    assert heard(app, "comes_back")
    assert app.last["led-hearts"]["ended"]
    app.key(pygame.K_ESCAPE)
    assert not app.running


def test_the_table_is_silent_while_a_game_runs(app):
    choose(app, "Hearts")
    spoken, played = len(app.spoken), len(app.played)
    app.playing.words += [("playing", "Hearts"), ("ended",)]
    run_for(app, 5)
    assert (len(app.spoken), len(app.played)) == (spoken, played)


def test_a_game_that_breaks_does_not_break_the_table(app):
    choose(app, "Hearts")
    leave(app, 1)
    run_for(app, 1)
    assert "Hearts stopped because of a problem" in app.spoken[-1]
    choose(app, "Spades")
    assert app.playing.folder == "led-spades"


def test_a_game_that_cannot_start(app):
    def broken(folder, wishes):
        raise OSError("no such file")
    app.SEAT = broken
    choose(app, "Hearts")
    assert "could not start" in app.spoken[-1] and not app.playing


def test_a_game_is_set_aside_and_goes_on(app):
    choose(app, "Hearts")
    first = app.playing
    app.playing.words += [("playing", "Hearts"), ("aside",)]
    run_for(app, 1)
    assert not app.playing and "Hearts is set aside" in app.spoken[-1]
    assert app.page_items()[app.choice].startswith("Hearts. Set aside.")
    choose(app, "War")                   # another game meanwhile
    leave(app)
    run_for(app, 1)
    app.set_option("Speakers", "mono")
    choose(app, "Hearts")
    assert app.playing is first and len(app.seats) == 2
    assert first.told[0][1]["Speakers"] == "mono"
    leave(app)
    assert not app.waiting


def set_aside(app, title):
    choose(app, title)
    app.playing.words.append(("aside",))
    run_for(app, 1)


def test_closing_the_table_asks_about_games_that_wait(app):
    set_aside(app, "Hearts")
    app.key(pygame.K_ESCAPE)
    assert app.running and "Close the table? 1 game" in app.spoken[-1]
    choose(app, "No")
    assert app.running and app.page == MAIN
    app.key(pygame.K_ESCAPE)
    choose(app, "Yes")
    assert not app.running


def test_a_waiting_game_can_be_ended_and_is_not_started_twice(app):
    set_aside(app, "Hearts")
    seat = app.seats[0]
    app.start(app.titles["Hearts"], learn=True)
    assert "is set aside" in app.spoken[-1] and len(app.seats) == 1
    app.key(pygame.K_RIGHT)
    choose(app, "Close it", "Yes")
    assert seat.told == [("close",)] and not app.waiting
    assert app.page_items()[0] == PLAY and CLOSE not in app.pages[MORE]
    app.draw()


def test_a_waiting_game_that_is_gone_is_forgotten(app):
    set_aside(app, "Hearts")
    app.seats[0].code = 0
    run_for(app, 0.1)
    assert not app.waiting and "Set aside" not in " ".join(app.page_items())


# ---- the page about a game -------------------------------------------------
def more(app, title):
    go(app, title)
    app.key(pygame.K_RIGHT)
    assert app.page == MORE and app.spoken[-1].startswith(title)


def test_every_type_of_every_game_can_be_started(app):
    for game in app.games:
        for kind, lines in game.types.items():
            for line in lines:
                app.page, app.choice, app.back = MAIN, 0, []
                more(app, game.title)
                choose(app, START, f"{kind.capitalize()}: {line}")
                assert app.playing.wishes["start"] == {
                    "line": line, "kind": kind}
                leave(app)
                app.deaf = 0


def test_practice_starts_at_once(app):
    choose(app, "Practice")
    assert len(app.page_items()) > 12
    choose(app, "Bridge: Bidding practice")
    assert app.playing.folder == "led-bridge"
    assert app.playing.wishes["start"] == {
        "line": "Bidding practice", "kind": "extended", "practice": True}


def test_favorites_and_kinds(app, make):
    more(app, "War")
    choose(app, FAVORITE)
    assert app.spoken[-1] == "Favorite: yes"
    app.key(pygame.K_ESCAPE)
    choose(app, SHOW, "Favorites")
    assert app.page == MAIN and app.page_items()[app.choice] == \
        "Show: favorites"
    assert app.pages[MAIN][0] == "War" and app.pages[MAIN][1] == SHOW
    assert make().pages[MAIN][0] == "War"
    for kind in KINDS:
        app.set_option(SHOW, kind)
        assert 1 < len(app.shown()) < 12, kind
    app.set_option(TABLE, "classic")     # always has all of them
    assert app.pages[MAIN][:12] == TITLES


def test_there_must_be_favorites_to_show_them(app):
    choose(app, SHOW, "Favorites")
    assert "no favorites yet" in app.spoken[-1] and app.page == SHOW
    app.key(pygame.K_ESCAPE)
    assert app.chosen[SHOW] == "all games"
    app.set_option(SHOW, FAVORITES)      # the last one was taken away
    assert not app.shown()
    app.draw()
    app.key(pygame.K_DOWN)
    choose(app, SHOW, "All games")
    assert app.pages[MAIN][:12] == TITLES


def test_recent_games_come_latest_first(app):
    for title in ("War", "Bridge", "Poker", "War"):
        choose(app, title)
        leave(app, 0, ("playing", "a game"))
        run_for(app, 1)
    app.set_option(SHOW, RECENT)
    assert app.pages[MAIN][:3] == ["War", "Poker", "Bridge"]


def test_the_last_session_in_words(make):
    day = [date(2026, 12, 29)]
    app = make(today=lambda: day[0])
    war = app.titles["War"]
    assert app.last_line(war) == "You have not played it yet"
    choose(app, "War")
    leave(app, 0, ("playing", "War of Wits"), ("ended",))
    texts = []
    for day[0] in (date(2026, 12, 29), date(2026, 12, 30),
                   date(2027, 1, 3), date(2026, 1, 1)):
        texts.append(app.last_line(war))
    start = "Last played: War of Wits, to the end"
    assert texts == [f"{start}, today", f"{start}, yesterday",
                     f"{start}, 5 days ago", start]


# ---- settings and players --------------------------------------------------
def test_games_get_the_settings_of_the_table_or_keep_their_own(app):
    app.set_option("High contrast", "on")
    choose(app, "War")
    assert app.playing.wishes["settings"]["High contrast"] == "on"
    app.playing.words.append(("setting", "Speakers", "mono"))
    app.playing.words.append(("setting", "Speakers", "nonsense"))
    app.playing.words.append(("setting", PLAYER, "red"))
    leave(app)
    assert app.mono and app.player == EVERYONE
    app.deaf = 0
    more(app, "War")
    choose(app, SETTINGS)
    assert app.spoken[-1] == "Its settings: its own"
    choose(app, "Play")
    assert app.playing.wishes["settings"] == {}


def test_the_sounds_of_a_game(app):
    more(app, "War")
    choose(app, LEARN_IT)
    assert app.playing.wishes["start"] == {"learn": True}


def test_each_player_has_their_own_things(app, make):
    app.set_option("Speakers", "mono")
    set_aside(app, "Hearts")
    war = app.titles["War"]
    homes = {app.home_of(war)}
    choose(app, PLAYER, "Red")
    assert app.page == MAIN and app.spoken[-1] == "Main menu. Player: red"
    homes.add(app.home_of(war))
    assert len(homes) == 2
    assert not app.mono and not app.last
    assert "Set aside" not in " ".join(app.page_items())
    choose(app, "Hearts")                # a new one, not the other's
    assert len(app.seats) == 2
    leave(app)
    again = make(extended=False)
    assert again.player == "red"
    again.set_option(PLAYER, EVERYONE)
    assert again.mono and again.extended


def test_scores_are_read_for_the_player(app):
    war = app.titles["War"]
    path = app.home_of(war) / "scores.json"
    path.parent.mkdir(parents=True)
    path.write_text('{"wits": 21, "war": "no", "other": 3}')
    choose(app, "High scores")
    assert app.page_items() == ["War. War of Wits: won with 21 points"]
    app.key(pygame.K_ESCAPE)
    app.set_option(PLAYER, "blue")
    choose(app, "High scores")
    assert app.page_items() == ["No high scores yet."]
    app.key(pygame.K_RETURN)
    assert app.page == "High scores"


def test_the_games_installed_alone_share_with_everyone(app):
    app.FOLDER = None
    for game in app.games:
        assert app.home_of(game) == shell.DATA / game.name


@pytest.mark.parametrize("bad", ["nonsense", "[1]", json.dumps({
    "favorites": 3, "apart": [1], "last": {"led-war": {"line": 1}}})])
def test_damaged_files_are_ignored(app, make, tmp_path, bad):
    for name in ("games.json", "table.json", "settings.json"):
        (tmp_path / name).write_text(bad)
    again = make()
    assert not again.favorites and not again.apart and not again.last
    assert again.player == EVERYONE


def test_restoring_the_defaults_asks_and_keeps_the_player(app):
    app.set_option(PLAYER, "green")
    app.set_option("Speakers", "mono")
    for answer in ("No", "Yes"):
        choose(app, "Settings", shell.RESTORE, answer)
        assert app.mono == (answer == "No")
        app.key(pygame.K_ESCAPE)
    assert app.player == "green" and app.chosen[PLAYER] == "green"


# ---- how a game is started -------------------------------------------------
def test_the_command_in_all_kinds_of_packages(monkeypatch, tmp_path):
    assert host.command("led-war")[1:] == [
        str(ROOT / "main.py"), "--card", "led-war"]
    monkeypatch.setattr(host.sys, "frozen", True, raising=False)
    monkeypatch.setattr(host.sys, "executable", "Table.exe")
    assert host.command("led-war") == ["Table.exe", "--card", "led-war"]
    monkeypatch.setattr(host, "HERE", tmp_path / "games" / "led-card-table")
    assert host.command("led-war") == [
        "Table.exe", "--game", "led-card-table", "--card", "led-war"]


def test_the_copies_of_the_games_are_whole(app):
    """They never look outside their own folder."""
    for game in app.games:
        text = (game.path / "shell.py").read_text(encoding="utf-8")
        assert "_MEIPASS\"" not in text
        for file in ("help.html", "announcement.txt"):
            assert (game.path / "assets" / file).is_file()
        assert game.version and game.practice
