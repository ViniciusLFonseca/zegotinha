import pygame

from constants import ITEM_KINDS, ITEM_SIZE
from classes.game_object import GameObject
from utils.helpers import load_image


class Item(GameObject):
    """Coletaveis da fase: vacina, seringa, jaleco e coracao."""

    def __init__(self, x, y, kind="vaccine"):
        data = ITEM_KINDS[kind]
        super().__init__(x, y, ITEM_SIZE, ITEM_SIZE, data["color"])
        self.kind = kind
        self.ammo = data.get("ammo", 0)
        self.shield = data.get("shield", 0)
        self.life = data.get("life", 0)

    def update(self, speed):
        self.x -= speed

    def is_offscreen(self):
        return self.x + self.width < 0

    def draw(self, screen):
        image = load_image(f"item_{self.kind}.png")
        if image:
            screen.blit(image, (self.x, self.y))
            return

        x, y, w, h = int(self.x), int(self.y), int(self.width), int(self.height)
        if self.kind == "jaleco":
            pygame.draw.rect(screen, (245, 250, 255), (x + 4, y + 2, w - 8, h - 2), border_radius=4)
            pygame.draw.rect(screen, (245, 250, 255), (x, y + 4, w, h // 2), border_radius=3)
            pygame.draw.line(screen, (140, 175, 220), (x + w // 2, y + 6), (x + w // 2, y + h - 2), 2)
            pygame.draw.rect(screen, (220, 50, 50), (x + w - 9, y + 7, 5, 2))
            pygame.draw.rect(screen, (220, 50, 50), (x + w - 7, y + 5, 2, 5))
        elif self.kind == "heart":
            r = w // 4
            pygame.draw.circle(screen, (220, 50, 50), (x + r + 2, y + r + 3), r)
            pygame.draw.circle(screen, (220, 50, 50), (x + w - r - 2, y + r + 3), r)
            pygame.draw.polygon(screen, (220, 50, 50), [(x + 2, y + r + 4), (x + w - 2, y + r + 4), (x + w // 2, y + h - 2)])
        else:
            pygame.draw.circle(screen, self.color, (x + w // 2, y + h // 2), w // 2)