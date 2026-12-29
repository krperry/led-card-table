"""Draws LED Bridge: the machine beside its cards, and a lit table."""
import pygame

from cards import SUITS
from device import CYAN
from fidelity import CardMachine
from panel import BLACK, RED
from tricks import TrickPanel


class Board(TrickPanel, CardMachine):
    CASE, TRIM = (52, 40, 34), (214, 176, 120)


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, (72, 52, 40), (0, 0, 1024, 1024),
                     border_radius=180)
    pygame.draw.rect(big, BLACK, (90, 90, 844, 844), border_radius=80)
    board = Board()
    board.brightness = "bright"
    for suit, spot in zip(SUITS, ((512, 270), (270, 512), (754, 512),
                                  (512, 754))):
        board.pip(big, suit, spot, 110, RED if suit in "HD" else CYAN)
