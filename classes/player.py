import pygame

from constants import (FONT_STYLE, GRAVITY, GROUND_Y, INVULNERABLE_FRAMES, JUMP_FORCE,
                       LABCOAT_DURATION, MAX_LIVES, PLAYER_COLOR, PLAYER_HEIGHT,
                       PLAYER_WIDTH, PLAYER_X, SCREEN_WIDTH, START_AMMO)
from classes.game_object import GameObject
from utils.helpers import load_image, play_sound


class Player(GameObject):
    """Ze Gotinha: fica parado no eixo X, so pula. O cenario e que corre."""

    def __init__(self):
        super().__init__(PLAYER_X, GROUND_Y - PLAYER_HEIGHT, PLAYER_WIDTH, PLAYER_HEIGHT, PLAYER_COLOR)
        self.vy = 0
        self.on_ground = True
        self.lives = MAX_LIVES
        self.ammo = START_AMMO
        # contagem do que o Ze pegou na fase (vai para a tela de vitoria e para o podio)
        self.antibiotics = 0  # frasco verde (item "vaccine") e bloco "?"
        self.vaccines = 0     # seringa (item "syringe")
        self.invulnerable = 0
        self.shield_frames = 0
        self.frames = 0

    def jump(self):
        if self.on_ground:
            self.vy = JUMP_FORCE
            self.on_ground = False
            play_sound("jump.wav")
            
    def take_hit(self):
        if self.invulnerable == 0 and self.shield_frames == 0:
            self.lives -= 1
            self.invulnerable = INVULNERABLE_FRAMES

    def collect(self, item):
        self.ammo += item.ammo
        if item.kind == "vaccine":
            self.antibiotics += 1
        elif item.kind == "syringe":
            self.vaccines += 1
        if item.shield > 0:
            self.shield_frames = item.shield
        if item.life > 0:
            self.lives = min(MAX_LIVES, self.lives + item.life)

    def update(self, obstacles, platforms):
        self.frames += 1
        if self.invulnerable > 0:
            self.invulnerable -= 1
        if self.shield_frames > 0:
            self.shield_frames -= 1

        was_on_ground = self.on_ground
        prev_top = self.y
        prev_bottom = self.y + self.height
        self.vy += GRAVITY
        self.y += self.vy
        bottom = self.y + self.height

        bumped = None
        if self.vy < 0:
            for pl in platforms:
                overlaps_x = self.x + 8 < pl.x + pl.width and self.x + self.width - 8 > pl.x
                if overlaps_x and prev_top >= pl.y + pl.height - 6 and self.y < pl.y + pl.height:
                    self.y = pl.y + pl.height
                    self.vy = 0
                    bumped = pl
                    break
            bottom = self.y + self.height

        support = GROUND_Y
        for ob in obstacles + platforms:
            overlaps_x = self.x + self.width > ob.x + 4 and self.x < ob.x + ob.width - 4
            if overlaps_x and self.vy >= 0 and prev_bottom <= ob.y + 8 and bottom >= ob.y:
                support = min(support, ob.y)

        if bottom >= support:
            self.y = support - self.height
            self.vy = 0
            self.on_ground = True
        else:
            self.on_ground = False

        if not was_on_ground and self.on_ground:
            play_sound("landing.wav")

        player_rect = pygame.Rect(self.get_rect())
        for pl in platforms:
            pl_rect = pygame.Rect(pl.get_rect())
            if player_rect.colliderect(pl_rect):
                if player_rect.bottom > pl_rect.top + 8 and player_rect.top < pl_rect.bottom - 8:
                    if self.vy < 0:
                        self.vy = 0

        for ob in obstacles[:]:
            ob_rect = pygame.Rect(ob.get_rect())
            if player_rect.colliderect(ob_rect) and player_rect.bottom > ob_rect.top + 8:
                self.take_hit()
                play_sound("batida(obst).wav")
                obstacles.remove(ob)

        return bumped

    def draw(self, screen):
        if self.invulnerable > 0 and (self.invulnerable // 5) % 2 == 0:
            return
        if not self.on_ground:
            image = load_image("player_jump.png")
        else:
            image = load_image("player_run1.png" if (self.frames // 8) % 2 == 0 else "player_run2.png")

        if image:
            screen.blit(image, (self.x, self.y))
        else:
            pygame.draw.rect(screen, self.color, self.get_rect(), border_radius=10)

        # Escudo visual + aviso com timer regressivo de 5.0s na tela
        if self.shield_frames > 0:
            pygame.draw.rect(screen, (120, 210, 255), self.get_rect(), 3, border_radius=10)

            seconds_left = self.shield_frames / 60
            font = pygame.font.SysFont(FONT_STYLE, 20, bold=True)
            label = font.render(f"JALECO IMUNE: {seconds_left:.1f}s", True, (255, 255, 255))

            box_w = label.get_width() + 24
            box_h = 38
            box_x = SCREEN_WIDTH // 2 - box_w // 2
            box_y = 58

            pygame.draw.rect(screen, (25, 95, 180), (box_x, box_y, box_w, box_h), border_radius=8)
            pygame.draw.rect(screen, (150, 225, 255), (box_x, box_y, box_w, box_h), 2, border_radius=8)
            screen.blit(label, (box_x + 12, box_y + 5))

            ratio = self.shield_frames / LABCOAT_DURATION
            bar_w = int((box_w - 16) * ratio)
            pygame.draw.rect(screen, (120, 230, 255), (box_x + 8, box_y + box_h - 7, bar_w, 4), border_radius=2)