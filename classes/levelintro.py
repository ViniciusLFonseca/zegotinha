import pygame

from constants import ENEMY_KINDS, ENEMY_NAMES, SCREEN_WIDTH
from utils.helpers import load_image, wave
from utils.ui import (GOLD, NAVY, draw_green_button, draw_plate, draw_shade, draw_title_badge,
                      draw_wood_panel, fit_size, outlined_text)

CONTROL_KEYS = ("ESPAÇO", "X")
CARD_W, CARD_H, CARD_GAP = 180, 160, 26
CARDS_TOP = 140


class LevelIntro:
    """Pagina de apresentacao do nivel: mostra os virus da fase, como derrota-los e as teclas."""

    def __init__(self, data):
        # "Fase 3: Dengue, Zika e Coronavirus" -> emblema "FASE 3" e faixa "DENGUE, ZIKA E CORONAVIRUS"
        title = data["title"]
        if ":" in title:
            head, tail = title.split(":", 1)
            self.title, self.subtitle = head.strip().upper(), tail.strip().upper()
        else:
            self.title, self.subtitle = title.upper(), "PREPARE-SE!"

        self.description = []
        self.controls = []
        for line in data["lines"]:
            key = line.split(":", 1)[0].strip()
            if key in CONTROL_KEYS and ":" in line:
                self.controls.append((key, line.split(":", 1)[1].strip()))
            else:
                self.description.append(line)

        self.enemies = data.get("enemies", [])
        self.fallback_image = None
        if not self.enemies and data.get("image"):
            self.fallback_image = load_image(data["image"].replace("assets/images/", ""))

        self.ticks = 0
        self.button = pygame.Rect(SCREEN_WIDTH // 2 - 210, 464, 420, 60)

    def handle_event(self, event):
        pressed_enter = event.type == pygame.KEYDOWN and event.key in (pygame.K_RETURN, pygame.K_KP_ENTER)
        clicked = (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1
                   and self.button.collidepoint(event.pos))
        return pressed_enter or clicked

    # ------------------------------------------------------------------ partes da tela
    def draw_enemy_card(self, screen, center_x, kind, index):
        card = pygame.Rect(0, 0, CARD_W, CARD_H)
        card.midtop = (center_x, CARDS_TOP)
        draw_wood_panel(screen, card)

        # vitrine escura onde o virus fica pulando
        showcase = pygame.Rect(0, 0, 128, 92)
        showcase.midtop = (card.centerx, card.top + 24)
        pygame.draw.rect(screen, NAVY, showcase, border_radius=8)
        pygame.draw.rect(screen, GOLD, showcase, 2, border_radius=8)

        image = load_image(f"enemy_{kind}.png") if kind else self.fallback_image
        if image:
            scale = min(80 / image.get_height(), 112 / image.get_width())
            size = (int(image.get_width() * scale), int(image.get_height() * scale))
            big = pygame.transform.scale(image, size)  # sem suavizar, para manter o pixel art
            bob = int(wave(self.ticks + index * 20, 80) * 5)
            screen.blit(big, big.get_rect(center=(showcase.centerx, showcase.centery + bob)))

        name = ENEMY_NAMES.get(kind, "INIMIGO").upper() if kind else "INIMIGO"
        draw_plate(screen, (card.centerx, card.top), 164, name)

        if kind in ENEMY_KINDS:
            hp = ENEMY_KINDS[kind]["hp"]
            how = f"{hp} vacina" + ("s" if hp > 1 else "")
            outlined_text(screen, "Derrote com", card.centerx, card.top + 130, 15, (235, 225, 200))
            outlined_text(screen, how, card.centerx, card.top + 147, 18, (190, 255, 190))

    def draw_info_box(self, screen, top):
        line_h = 26
        height = len(self.description) * line_h + (56 if self.controls else 0) + 20
        box = pygame.Rect(0, 0, 760, height)
        box.midtop = (SCREEN_WIDTH // 2, top)
        pygame.draw.rect(screen, (0, 0, 0), box.move(0, 4), border_radius=10)
        pygame.draw.rect(screen, (14, 20, 36), box, border_radius=10)
        pygame.draw.rect(screen, GOLD, box, 2, border_radius=10)

        y = box.top + 10 + line_h // 2
        for line in self.description:
            outlined_text(screen, line, box.centerx, y, fit_size(line, 19, box.width - 30), (255, 235, 140))
            y += line_h

        if self.controls:
            self.draw_controls(screen, box.centerx, y + 16)

    def draw_controls(self, screen, center_x, center_y):
        """Teclas desenhadas como teclas de verdade: [ESPACO] Pular   [X] Arremessa vacina"""
        font_key = 17
        font_action = 18
        pieces = []
        total = 0
        for key, action in self.controls:
            key_w = max(40, len(key) * 13 + 20)
            action_w = len(action) * 10 + 10
            pieces.append((key, action, key_w, action_w))
            total += key_w + 10 + action_w + 34
        x = center_x - (total - 34) // 2

        for key, action, key_w, action_w in pieces:
            cap = pygame.Rect(x, center_y - 17, key_w, 34)
            pygame.draw.rect(screen, (120, 125, 145), cap.move(0, 4), border_radius=6)
            pygame.draw.rect(screen, (240, 242, 250), cap, border_radius=6)
            pygame.draw.rect(screen, (40, 45, 70), cap, 2, border_radius=6)
            outlined_text(screen, key, cap.centerx, cap.centery, font_key, (30, 35, 60), (240, 242, 250), 1)
            outlined_text(screen, action, cap.right + 10 + action_w // 2, center_y, font_action)
            x += key_w + 10 + action_w + 34

    def draw(self, screen):
        self.ticks += 1
        draw_shade(screen)
        draw_title_badge(screen, self.title, self.subtitle, self.ticks)

        kinds = self.enemies or [None]
        total_w = len(kinds) * CARD_W + (len(kinds) - 1) * CARD_GAP
        first_x = SCREEN_WIDTH // 2 - total_w // 2 + CARD_W // 2
        for i, kind in enumerate(kinds):
            self.draw_enemy_card(screen, first_x + i * (CARD_W + CARD_GAP), kind, i)

        self.draw_info_box(screen, CARDS_TOP + CARD_H + 18)
        draw_green_button(screen, self.button, "INICIAR FASE", self.ticks)
