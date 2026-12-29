"""Draws the card table: the menus on green cloth, with four cards."""
import pygame

from panel import BLACK, RED, WHITE, WIDTH, Panel

GREEN, GOLD, PAPER = (18, 74, 50), (214, 178, 90), (244, 240, 226)


def suit(surface, name, center, size, color) -> None:
    """A club, diamond, heart or spade."""
    x, y = center
    half = size // 2
    if name == "diamond":
        pygame.draw.polygon(surface, color, (
            (x, y - size), (x + size * 3 // 4, y), (x, y + size),
            (x - size * 3 // 4, y)))
        return
    if name == "heart":
        for way in (-1, 1):
            pygame.draw.circle(surface, color, (
                x + way * half, y - half // 2), half + 1)
        pygame.draw.polygon(surface, color, (
            (x - size, y), (x, y - half // 2), (x + size, y),
            (x, y + size)))
        return
    if name == "spade":
        pygame.draw.polygon(surface, color, (
            (x - size, y + half // 2), (x + size, y + half // 2),
            (x, y - size)))
        for way in (-1, 1):
            pygame.draw.circle(surface, color, (
                x + way * half, y + half // 2), half + 1)
    else:
        for dx, dy in ((-half, half // 2), (half, half // 2), (0, -half)):
            pygame.draw.circle(surface, color, (x + dx, y + dy), half)
    pygame.draw.polygon(surface, color, (    # the stem
        (x, y), (x + half, y + size), (x - half, y + size)))


def card(surface, rect, name, plain=False) -> None:
    rect = pygame.Rect(rect)
    red = name in ("diamond", "heart")
    pygame.draw.rect(surface, BLACK if plain else PAPER, rect,
                     border_radius=rect.w // 8)
    pygame.draw.rect(surface, WHITE if plain else GOLD, rect,
                     max(2, rect.w // 24), border_radius=rect.w // 8)
    suit(surface, name, rect.center, rect.w // 4,
         WHITE if plain else RED if red else BLACK)


class Board(Panel):
    CASE, TRIM = GREEN, GOLD
    hint = ""                            # in place of the usual keys

    def menu(self, surface, title, items, choice, whole_item) -> None:
        super().menu(surface, title, items, choice, whole_item)
        for i, name in enumerate(("club", "diamond", "heart", "spade")):
            x = 60 + i * 70 if i < 2 else WIDTH - 180 + (i - 2) * 70
            card(surface, (x, 32, 56, 80), name, self.contrast)

    def caption(self, surface, score, text, prompt, hint) -> None:
        super().caption(surface, score, text, prompt, self.hint or hint)


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.ellipse(big, GOLD, (10, 330, 1004, 660))
    pygame.draw.ellipse(big, GREEN, (50, 370, 924, 580))
    card(big, (120, 90, 440, 620), "spade")
    card(big, (460, 210, 440, 620), "heart")
