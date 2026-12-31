"""The real games, each in its own process, driven through the table."""
import json
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import pygame
import pytest
from helpers import ROOT, make_app

import table
from catalog import KNOWN, find_games
from host import Seat

GAMES, MISSING = find_games(ROOT / "games")
MAIN = [sys.executable, str(ROOT / "main.py"), "--card"]


def test_all_twelve_games_are_here():
    assert len(GAMES) == len(KNOWN) == 12 and not MISSING


def test_every_game_passes_its_self_test_and_is_described_right(tmp_path):
    def test(game):
        report = tmp_path / f"{game.folder}.txt"
        facts = tmp_path / f"{game.folder}.json"
        for words in (["--self-test", str(report)],
                      ["--describe", str(facts)]):
            subprocess.run([*MAIN, game.folder, *words], timeout=60)
        kept = json.loads((game.path / "table.json").read_text("utf-8"))
        return (report.read_text().split()[0],
                json.loads(facts.read_text("utf-8")) == kept)
    with ThreadPoolExecutor(4) as workers:
        assert list(workers.map(test, GAMES)) == [("ok", True)] * 12


@pytest.mark.parametrize("name", ["..", "../games/led-war", "led-nothing"])
def test_a_name_that_leads_elsewhere_is_refused(name):
    done = subprocess.run([*MAIN, name], capture_output=True, text=True,
                          timeout=30)
    assert done.returncode and "There is no game" in done.stderr


def until(app, ready, seconds=20):
    end = time.monotonic() + seconds
    while not ready():
        assert time.monotonic() < end, app.spoken[-3:]
        app.update(0.02)
        time.sleep(0.02)


@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.SEAT = lambda folder, wishes: Seat(
        folder, {**wishes, "silent": True})
    app.set_option(table.TABLE, table.EXTENDED)
    yield app
    seats = [*app.waiting.values(), *([app.playing] if app.playing else [])]
    for seat in seats:
        seat.close()
        seat.process.kill()


def test_a_real_game_starts_in_the_chosen_type(app):
    """The table's settings go to the game, and are not saved there."""
    app.set_option("Speakers", "mono")
    war = app.titles["War"]
    app.start(war, line="War of Wits", kind="extended")
    until(app, lambda: "led-war" in app.last)
    assert app.last["led-war"]["line"] == "War of Wits"
    saved = json.loads((app.home_of(war) / "settings.json").read_text())
    assert saved["Game type"] == "extended"
    assert saved["Extended game"] == "War of Wits"
    assert saved["Speakers"] == "stereo"
    assert "Opening announcement" not in saved   # no choice of its own
    app.playing.process.kill()
    until(app, lambda: not app.playing)
    until(app, lambda: "War stopped" in app.spoken[-1])
    app.key(pygame.K_DOWN)
    assert app.running and app.page == "Main menu"
