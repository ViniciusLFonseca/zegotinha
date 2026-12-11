import pygame
import os

from constants import FONT_STYLE, SCREEN_HEIGHT, SCREEN_WIDTH
from classes.text import Text
from utils.helpers import wave


class LevelIntro:

    """página de aprensentação do nível para explicar ao usuario as teclas que serão utilizadas por eles e o(s) enemy(s) da fase e como derrota-lo(s)"""

    FADE_FRAMES = 30
    BLINK_FRAMES = 30
    TITLE_SIZE = 40
    LINE_SIZE = 24
    LINE_STEP = 32

    def __init__(self, data):
        self.title = data["title"]
        self.lines = data["lines"]
        self.image = None
        path = data.get("image")
        if path and os.path.exists(path):
            self.image = pygame.image.load(path).convert_alpha()
        self.ticks = 0
        self.button = pygame.Rect(SCREEN_WIDTH // 2 - 230, 455, 460, 66)

    def _font_height(self, size, bold=True):
        return pygame.font.SysFont(FONT_STYLE, size, bold=bold).get_height()

    def handle_event(self, event):

        pressed_enter = False
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                pressed_enter = True

        clicked = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and self.button.collidepoint(event.pos):
                clicked = True

        return pressed_enter or clicked

    def draw(self, screen):
        self.ticks += 1

        panel = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        panel.fill((15, 100, 120, 225))
        screen.blit(panel, (0, 0))

        center_x = SCREEN_WIDTH // 2

        title_h = self._font_height(self.TITLE_SIZE, bold=True)
        gap_title_img = 22

        img_h = 0
        gap_img_text = 0
        if self.image is not None:
            img_h = self.image.get_height() + 10  # considera a borda/respiro do card branco
            gap_img_text = 28

        num_lines = len(self.lines)
        text_h = 0
        if num_lines > 0:
            line_h = self._font_height(self.LINE_SIZE, bold=True)
            text_h = (num_lines - 1) * self.LINE_STEP + line_h

        total_block_h = title_h + gap_title_img + img_h + gap_img_text + text_h

        # Centraliza todo o conjunto (título + imagem + texto) entre o topo e o botão
        top_limit = 16
        bottom_limit = self.button.top - 18
        avail_h = max(total_block_h, bottom_limit - top_limit)
        current_y = top_limit + (avail_h - total_block_h) // 2

        # 1. Título da fase
        title_center_y = current_y + title_h // 2
        Text(center_x, title_center_y, size=self.TITLE_SIZE, bold=True).display(
            screen, self.title, center=True, shadow=True
        )
        current_y += title_h + gap_title_img

        # 2. Imagem / desenho da fase
        if self.image is not None:
            alpha = min(255, int(255 * self.ticks / self.FADE_FRAMES))
            img = self.image.copy()
            img.set_alpha(alpha)
            bob = int(wave(self.ticks, 90) * 5)
            img_center_y = current_y + img_h // 2 + bob
            rect = img.get_rect(center=(center_x, img_center_y))
            pygame.draw.rect(screen, (255, 255, 255), rect.inflate(10, 10), border_radius=8)
            screen.blit(img, rect)
            current_y += img_h + gap_img_text

        # 3. Linhas de texto
        if num_lines > 0:
            line_h = self._font_height(self.LINE_SIZE, bold=True)
            first_line_y = current_y + line_h // 2
            for i, line in enumerate(self.lines):
                y = first_line_y + i * self.LINE_STEP
                Text(
                    center_x,
                    y,
                    size=self.LINE_SIZE,
                    bold=True,
                    color=(255, 240, 160),
                ).display(screen, line, center=True, shadow=True)

        # 4. Botão
        hover = self.button.collidepoint(pygame.mouse.get_pos())
        if hover:
            body = (90, 215, 100)
        else:
            body = (60, 190, 80)
        pygame.draw.rect(screen, (25, 90, 40), self.button.move(0, 6), border_radius=16)
        pygame.draw.rect(screen, body, self.button, border_radius=16)
        pygame.draw.rect(screen, (255, 255, 255), self.button, 3, border_radius=16)
        Text(self.button.centerx, self.button.centery - 8, size=28, bold=True).display(
            screen, "INICIAR FASE", center=True, shadow=True
        )

        # 5. Aperte enter piscando
        if self.ticks > self.FADE_FRAMES:
            if (self.ticks // self.BLINK_FRAMES) % 2 == 0:
                Text(self.button.centerx, self.button.centery + 19, size=15).display(
                    screen, "(Aperte ENTER)", center=True
                )