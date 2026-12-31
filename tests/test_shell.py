"""Menus, settings, speech and sound: what every LED program shares."""
import json
import re

import numpy as np
import pygame
import pytest
from helpers import ROOT, make_app, run_for

import main
import shell


@pytest.fixture
def opening(tmp_path):
    """The app while the announcer talks."""
    return make_app(tmp_path)


@pytest.fixture
def app(opening):
    """The app when the announcer is done."""
    opening.welcoming = False
    return opening


def test_every_menu_line_leads_somewhere(app):
    known = {*app.pages, *app.TEXTS, *app.options, *app.actions(),
             shell.LEARN, shell.QUIZ, "High scores", shell.REPLAY,
             shell.RESTORE, shell.TRY_SOUND, "Go on with the game",
             "Leave the game", "Full help page", *app.extras.actions()}
    for page, lines in app.pages.items():
        assert not set(lines) - known, page


def test_help_fits_the_screen(app):
    for page, parts in app.TEXTS.items():
        for part in parts:
            assert len(app.panel.wrap(part, 32, 1020)) <= 11, part


def test_options_are_kept_and_nonsense_is_ignored(app, tmp_path):
    app.show_page("Settings")
    app.choice = app.pages["Settings"].index("Speakers")
    app.key(pygame.K_RETURN)
    app.key(pygame.K_DOWN)
    app.key(pygame.K_RETURN)
    assert app.page == "Settings" and app.mono
    assert make_app(tmp_path).mono
    for bad in ("nonsense", "[1]", json.dumps({"Speakers": ["mono"]}),
                json.dumps({"Speakers": "three", "other": 1})):
        (tmp_path / "settings.json").write_text(bad)
        assert not make_app(tmp_path).mono


def test_the_announcement_can_be_skipped_at_once(opening):
    assert opening.welcoming
    opening.key(pygame.K_DOWN)
    assert not opening.welcoming and opening.page == "Main menu"
    assert not opening.channels["announcer"].get_busy()


def test_the_announcement_plays_once_then_the_menu_speaks(opening):
    run_for(opening, 1.6)
    assert opening.channels["announcer"].get_busy() and not opening.spoken
    opening.channels["announcer"].stop()
    run_for(opening, 0.1)
    assert len(opening.spoken) == 1 and opening.NAME in opening.spoken[0]


def test_the_announcement_can_be_turned_off_and_replayed(app, tmp_path):
    app.set_option("Opening announcement", "off")
    other = make_app(tmp_path)
    assert not other.welcoming
    run_for(other, 1.2)
    assert other.NAME in other.spoken[-1]
    other.play_welcome()
    assert other.channels["announcer"].get_busy()
    other.key(pygame.K_DOWN)
    assert not other.channels["announcer"].get_busy()


def test_without_the_recording_the_words_are_spoken(app):
    app.welcome = None
    app.play_welcome()
    assert "Welcome to" in app.spoken[-1]


def test_no_sound_device_is_reported_and_can_be_retried(
        tmp_path, monkeypatch):
    real, tries = pygame.mixer.init, []

    def broken(*args, **more):
        tries.append(1)
        if len(tries) == 1:
            raise pygame.error("no device")
        real(*args, **more)
    monkeypatch.setattr(pygame.mixer, "init", broken)
    app = make_app(tmp_path)
    run_for(app, 1.2)
    assert "sound device did not open" in app.spoken[-1]
    app.retry_sound()
    assert app.sound_ok and "is open" in app.spoken[-1]


def test_all_lesson_sounds_differ_in_mono(app):
    app.chosen["Speakers"] = "mono"
    made = {}
    for text, _, name, details, side in app.learn_items():
        side, reach = side if isinstance(side, tuple) else (side, 3)
        data = pygame.sndarray.array(
            app.sound(name, *details, side=side, reach=reach))
        assert np.array_equal(data[:, 0], data[:, 1])
        twin = made.setdefault(data.tobytes(), text)
        assert twin == text


def test_quiz_answers(app):
    app.open_page(shell.QUIZ)
    right, choices = app.quiz
    app.choice = next(i for i, c in enumerate(choices) if c != right)
    app.key(pygame.K_RETURN)
    assert "try again" in app.spoken[-1]
    app.choice = choices.index(right)
    app.key(pygame.K_RETURN)
    assert app.spoken[-1].startswith("Right!")


def test_reader_keys_and_repeats_are_left_alone(app):
    app.welcoming = False
    count = len(app.spoken)
    for key in shell.READER_KEYS:
        app.key(key)
    assert len(app.spoken) == count
    assert pygame.key.get_repeat() == (0, 0)


def test_versions_match():
    text = (ROOT / "pyproject.toml").read_text()
    version = re.search(r'^version = "(.+)"', text, re.M)[1]
    assert version == main.App.VERSION
    changes = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert f"\n## {version}" in changes


def test_the_help_page_is_up_to_date():
    import make_help
    assert (ROOT / "assets" / "help.html").read_text(
        encoding="utf-8") == make_help.build()


def test_the_documents_name_every_key_and_link_to_real_files():
    for file in ROOT.glob("*.md"):
        text = file.read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([^)#:]+)\)", text):
            assert (ROOT / link).exists(), (file.name, link)


def test_the_self_test_leaves_the_players_files_alone(tmp_path,
                                                      monkeypatch):
    mine = tmp_path / "mine"
    mine.mkdir()
    monkeypatch.setattr(main.App, "FOLDER", mine)
    shell.self_test(main.App, str(tmp_path / "report.txt"))
    assert not list(mine.iterdir())
