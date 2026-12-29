"""Draws LED Blackjack: the pocket game, and a table with cards of light."""
import pygame

from cards import card
from device import CYAN
from panel import BLACK, RED, WHITE, YELLOW
from vfd import Pocket

KEYS = {"hit": pygame.K_h, "stand": pygame.K_s, "double": pygame.K_d,
        "split": pygame.K_p, "surrender": pygame.K_u}


class Board(Pocket):
    CASE, TRIM = (60, 34, 30), (222, 160, 90)

    def table(self, surface, dealer, points, hands, actions) -> None:
        self.text(surface, "DEALER" + (f"  {points}" if points else ""),
                  (600, 156), 22, YELLOW)
        self.row(surface, (120, 178, 960, 130), dealer, wide=92, high=130)
        wide = 1080 // max(1, len(hands))
        for i, (cards, mine, bet, now) in enumerate(hands):
            box = pygame.Rect(60 + i * wide, 400, wide - 16, 130)
            self.text(surface, f"{mine}   stake {bet}",
                      (box.centerx, 372), 24, YELLOW if now else WHITE)
            self.row(surface, box.inflate(-20, 0), cards, wide=92, high=130)
            if now and len(hands) > 1:
                pygame.draw.rect(surface, YELLOW, box.inflate(0, 24), 4,
                                 border_radius=12)
        gap = 1080 // max(1, len(actions))
        for i, action in enumerate(actions):
            self.key(surface, (68 + i * gap, 600, gap - 20, 58),
                     action.upper(), KEYS[action], size=24)


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, (60, 34, 30), (0, 0, 1024, 1024),
                     border_radius=180)
    pygame.draw.rect(big, BLACK, (90, 90, 844, 844), border_radius=80)
    board = Board()
    board.brightness = "bright"
    ace, jack = card("AS"), card("JH")
    for x, one, color in ((190, ace, CYAN), (560, jack, RED)):
        board.segments(big, x, 220, {14: "A", 11: "J"}[one.rank], 230, color)
        board.pip(big, one.suit, (x + 130, 820), 76, color)
