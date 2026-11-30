import pygame
import os

from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from classes.text import Text
from utils.helpers import wave 


class LevelIntro:

    """página de aprensentação do nível para explicar ao usuario as teclas que serão utilizadas por eles e o(s) enemy(s) da fase e como derrota-lo(s)"""

    FADE_FRAMES = 30
    BLINK_FRAMES = 30

    def __init__(self, data):
        self.title = data["title"]
        self.lines = data["lines"]
        self.image = None
        path = data.get("image")
        if path and os.path.exists(path):
            self.image = pygame.image.load(path).convert_alpha()
        self.ticks = 0
        self.button = pygame.Rect(SCREEN_WIDTH // 2 - 230, 455, 460, 66 )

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

        Text(SCREEN_WIDTH // 2, 32, size=40, bold=True).display(screen, self.title, center=True, shadow=True)

        #imagem
        alpha = min(255, int(255 * self.ticks / self.FADE_FRAMES))
        img = self.image.copy()
        img.set_alpha(alpha)
        bob = int(wave(self.ticks, 90) * 6)
        rect = img.get_rect(midtop=(SCREEN_WIDTH // 2, 70 + bob))
        pygame.draw.rect(screen, (255, 255, 255), rect.inflate(10, 10), border_radius=8)
        screen.blit(img, rect)

        #texto que explica
        for i, line in enumerate(self.lines):
            Text(SCREEN_WIDTH // 2, rect.bottom + 30 + i * 32, size=24, bold=True, color=(255, 240, 160)).display(screen, line, center=True, shadow=True)

        #botao
        hover = self.button.collidepoint(pygame.mouse.get_pos())
        if hover:
            body = (90, 215, 100)
        else: 
            body = (60, 190, 80)
        pygame.draw.rect(screen, (25, 90, 40), self.button.move(0, 6), border_radius=16 )
        pygame.draw.rect(screen, body, self.button, border_radius=16 )
        pygame.draw.rect(screen, (255, 255, 255), self.button, 3, border_radius=16)
        Text(self.button.centerx, self.button.centery - 8 , size=28, bold=True ).display(screen, "INICIAR FASE", center=True, shadow=True)

        #aperte enter piscando
        if self.ticks > self.FADE_FRAMES:
            if (self.ticks // self.BLINK_FRAMES) % 2 == 0:

                Text(self.button.centerx, self.button.centery + 19, size=15).display(screen, "(Aperte ENTER)", center=True)
                