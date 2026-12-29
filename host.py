"""The table's end of a running game: its process, and words to and fro."""
import os
import secrets
import subprocess
import sys
import threading
from collections import deque
from multiprocessing.connection import Listener
from pathlib import Path

from seat import ADDRESS, KEY, WORDS, give_way

HERE = Path(__file__).parent


def command(folder: str) -> list[str]:
    """Starts one game: this program again, with other arguments."""
    if not getattr(sys, "frozen", False):
        program = [sys.executable, str(HERE / "main.py")]
    elif HERE.parent.name == "games":    # packed as a part of LED Games
        program = [sys.executable, "--game", HERE.name]
    else:
        program = [sys.executable]
    return [*program, "--card", folder]


class Seat:
    """A game that runs."""
    def __init__(self, folder: str, wishes: dict) -> None:
        self.words: deque[tuple] = deque()
        self.process_id, self.line = 0, None
        self.wishes = {**wishes, "process": os.getpid()}
        key = secrets.token_bytes(24)
        self.listener = Listener(authkey=key)
        # The last one tells PyInstaller that this is a new program.
        self.process = subprocess.Popen(command(folder), env={
            **os.environ, ADDRESS: str(self.listener.address),
            KEY: key.hex(), "PYINSTALLER_RESET_ENVIRONMENT": "1"})
        threading.Thread(target=self.listen, daemon=True).start()

    def listen(self) -> None:
        """Runs beside the table, so that nothing ever waits for a game."""
        try:
            with self.listener:
                self.line = self.listener.accept()
            self.line.send(self.wishes)
            while True:
                word = self.line.recv()
                if word[0] in WORDS:
                    self.words.append(word)
        except Exception:                # the game has ended
            pass

    def take_words(self) -> list[tuple]:
        found = []
        while self.words:
            word = self.words.popleft()
            if word[0] == "here":
                self.process_id = word[1]
            else:
                found.append(word)
        return found

    def poll(self) -> int | None:
        return self.process.poll()

    def send(self, *word) -> None:
        try:
            if self.line:
                self.line.send(word)
        except OSError:
            pass                         # poll() will tell

    def go_on(self, settings: dict) -> None:
        give_way(self.process_id)
        self.send("go on", settings)

    def close(self) -> None:
        self.send("close")
