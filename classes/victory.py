import pygame

from constants import SCREEN_HEIGHT, SCREEN_WIDTH, VIDEO_FPS
from classes.text import Text
from utils.helpers import (load_image, load_video_frames, play_music, random_choice, random_float,
                           random_int, stop_music)
from utils.ui import (GOLD, WOOD_DARK, draw_green_button, draw_plate, draw_shade, draw_star,
                      draw_title_badge, draw_wood_panel, outlined_text)

CONFETTI_COLORS = [(255, 90, 90), (255, 220, 70), (90, 200, 255), (120, 230, 120), (255, 255, 255)]
VIDEO_HEIGHT = 300

class Victory:
    """Tela de quando o Ze chega na UPA: passa o video do Ze dancando o funk da vacina.

    stats: lista de (titulo, numero, legenda, icone). Ex: ("ENTREGOU", "12", "vacinas", "vaccine")
    """

    def __init__(self, title, subtitle, stats, button_label, video_name):
        self.title = title
        self.subtitle = subtitle
        self.stats = stats
        self.button_label = button_label
        self.frames = load_video_frames(video_name)
        self.start_time = pygame.time.get_ticks()
        self.ticks = 0
        self.button = pygame.Rect(SCREEN_WIDTH // 2 - 210, 464, 420, 60)
        self.confetti = [self.new_confetti(random_int(-SCREEN_HEIGHT, 0)) for _ in range(60)]
        play_music(f"{video_name}.ogg", loops=0, volume=0.9)

    def new_confetti(self, y):
        return [random_int(0, SCREEN_WIDTH), y, 1.5 + random_float() * 2, random_choice(CONFETTI_COLORS)]

    def handle_event(self, event):
        """Retorna True quando o jogador quer continuar (ENTER ou clique no botao)."""
        pressed_enter = event.type == pygame.KEYDOWN and event.key in (pygame.K_RETURN, pygame.K_KP_ENTER)
        clicked = (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1
                   and self.button.collidepoint(event.pos))
        if pressed_enter or clicked:
            stop_music()
            return True
        return False

    def current_frame(self):
        """Quadro do video de acordo com o tempo (fica no ultimo quando acaba)."""
        if not self.frames:
            return None
        elapsed = (pygame.time.get_ticks() - self.start_time) / 1000
        index = min(int(elapsed * VIDEO_FPS), len(self.frames) - 1)
        return self.frames[index]

    # ------------------------------------------------------------------ partes da tela
    def draw_video(self, screen, top):
        frame = self.current_frame()
        if frame is None:
            return pygame.Rect(SCREEN_WIDTH // 2 - 150, top, 300, VIDEO_HEIGHT)
        width = frame.get_width() * VIDEO_HEIGHT // frame.get_height()
        video = pygame.transform.smoothscale(frame, (width, VIDEO_HEIGHT))
        rect = video.get_rect(midtop=(SCREEN_WIDTH // 2, top))

        border = rect.inflate(26, 26)
        draw_wood_panel(screen, border)
        pygame.draw.rect(screen, WOOD_DARK, rect.inflate(6, 6))
        screen.blit(video, rect)
        return border

    def draw_stat(self, screen, center_x, top, stat):
        label, number, caption, icon_name = stat
        panel = pygame.Rect(0, 0, 196, 176)
        panel.midtop = (center_x, top)
        draw_wood_panel(screen, panel)

        draw_plate(screen, (panel.centerx, panel.top), 150, label)

        icon_y = panel.top + 52
        if icon_name == "star":
            draw_star(screen, panel.centerx, icon_y, 20, GOLD)
        else:
            icon = load_image(f"item_{icon_name}.png")
            if icon:
                icon = pygame.transform.scale(icon, (icon.get_width() * 2, icon.get_height() * 2))
                screen.blit(icon, icon.get_rect(center=(panel.centerx, icon_y)))

        outlined_text(screen, number, panel.centerx, panel.top + 108, 46, (255, 255, 255), (20, 15, 10), 3)
        outlined_text(screen, caption, panel.centerx, panel.top + 146, 20, (220, 255, 220), (20, 15, 10))

    def draw(self, screen):
        self.ticks += 1

        draw_shade(screen)

        for c in self.confetti:
            c[1] += c[2]
            if c[1] > SCREEN_HEIGHT:
                c[:] = self.new_confetti(-10)
            pygame.draw.rect(screen, c[3], (c[0], c[1], 6, 10))

        ribbon_bottom = draw_title_badge(screen, self.title, self.subtitle, self.ticks)
        video_box = self.draw_video(screen, ribbon_bottom + 26)

        sides = [video_box.left // 2, (video_box.right + SCREEN_WIDTH) // 2]
        for stat, center_x in zip(self.stats, sides):
            self.draw_stat(screen, center_x, 200, stat)

        draw_green_button(screen, self.button, self.button_label, self.ticks)
