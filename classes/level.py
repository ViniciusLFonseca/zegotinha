import pygame

from constants import (BLOCK_SIZE, ENEMY_KINDS, ITEM_KINDS, GROUND_Y, ITEM_SIZE, LEVEL_TIME, LEVELS, PLAYER_X,
                       PLATFORM_Y, QUESTION_CHANCE, SCREEN_HEIGHT, SCREEN_WIDTH, SPEED_GAIN)
from classes.coin import Item
from classes.enemy import Enemy
from classes.goal import Goal
from classes.obstacle import Obstacle
from classes.platform import Platform
from classes.popup import Popup
from classes.projectile import Projectile
from classes.player import Player
from utils.collision import check_collision
from utils.helpers import load_image, play_sound, random_choice, random_float, random_int, seed_random
from constants import LABCOAT_DURATION
from classes import player

#Achei melhor adiciona uma varivael de chance de sair cada item, assim fica mais facil de alterar no futuro
HEART_CHANCE = 0.03    # 3% de chance de sair coracao
JALECO_CHANCE = 0.05   # 5% de chance de sair jaleco
VACCINE_CHANCE = 0.20  # 20% de chance de sair vacina
SYRINGE_CHANCE = 0.72  # 72% de chance de sair seringa 


def pick_item_kind():
    roll = random_float()
    if roll < HEART_CHANCE:
        return "heart"
    if roll < HEART_CHANCE + JALECO_CHANCE:
        return "jaleco"
    if roll < HEART_CHANCE + JALECO_CHANCE + VACCINE_CHANCE:
        return "vaccine"
    return "syringe"


class Level:
    """Uma fase: gera blocos, obstaculos, virus e itens, e controla tempo e UPA."""

    def __init__(self, number):
        self.number = number
        seed_random(pygame.time.get_ticks() + number * 7919)  # cada partida sai diferente
        self.config = LEVELS[number]
        self.speed = self.config["speed"]
        self.distance = 0.0  # total percorrido, usado no scroll do cenario

        self.player = Player()
        self.obstacles = []
        self.platforms = []
        self.enemies = []
        self.items = []
        self.projectiles = []
        self.popups = []
        self.goal = None

        self.frames = 0
        self.distance_since_spawn = 0
        self.next_gap = 300
        self.won = False

    # ---- estado ----
    @property
    def time_left(self):
        return LEVEL_TIME - self.frames / 60

    @property
    def lost(self):
        return self.player.lives <= 0

    @property
    def vaccines(self):
        """Vacinas que o Ze esta levando. Ao chegar na UPA, elas viram pontos."""
        return self.player.ammo

    # ---- entrada ----
    def jump(self):
        self.player.jump()

    def throw(self):
        if self.player.ammo > 0:
            self.player.ammo -= 1
            play_sound("throw.wav")
            p = self.player
            self.projectiles.append(Projectile(p.x + p.width, p.y + p.height // 2))

    # ---- spawn ----
    def ground_viruses(self):
        kinds = [k for k in self.config["viruses"] if not ENEMY_KINDS[k]["flying"]]
        return kinds or ["corona"]

    def spawn_platform_row(self, x):
        """Fileira de blocos no alto, com itens em cima e virus andando por baixo."""
        count = random_int(3, 7)
        for i in range(count):
            question = random_float() < QUESTION_CHANCE
            self.platforms.append(Platform(x + i * BLOCK_SIZE, PLATFORM_Y, question))

        # 1 ou 2 itens em blocos diferentes
        first = random_int(0, count - 1)
        spots = [first]
        if random_float() < 0.5:
            spots.append((first + random_int(1, count - 1)) % count)
        for i in spots:
            item_x = x + i * BLOCK_SIZE + (BLOCK_SIZE - ITEM_SIZE) // 2
            self.items.append(Item(item_x, PLATFORM_Y - ITEM_SIZE - 8, pick_item_kind()))

        used_width = count * BLOCK_SIZE
        if random_float() < self.config["virus_chance"]:
            # o virus nasce mais atras e passa por baixo dos blocos bem quando o Ze chega neles
            kind = random_choice(self.ground_viruses())
            extra = ENEMY_KINDS[kind]["extra_speed"]
            frames_to_reach = (x + used_width / 2 - PLAYER_X) / self.speed
            virus_x = PLAYER_X + (self.speed + extra) * frames_to_reach
            self.enemies.append(Enemy(virus_x, kind))
            used_width = max(used_width, int(virus_x - x) + 60)
        return used_width

    def spawn_obstacle(self, x):
        """Bloco no chao para pular, as vezes com um item no alto."""
        width = random_choice([BLOCK_SIZE, 2 * BLOCK_SIZE])
        height = random_choice([BLOCK_SIZE, 2 * BLOCK_SIZE])
        self.obstacles.append(Obstacle(x, width, height))
        if random_float() < 0.6:
            item_y = GROUND_Y - height - 70
            self.items.append(Item(x + width // 2 - ITEM_SIZE // 2, item_y, pick_item_kind()))
        return width

    def spawn_virus(self, x):
        """Virus solto (o aedes vem voando), com um item flutuando de vez em quando."""
        self.enemies.append(Enemy(x, random_choice(self.config["viruses"])))
        if random_float() < 0.4:
            self.items.append(Item(x + 140, GROUND_Y - 140, pick_item_kind()))
            return 180
        return 60

    def spawn(self):
        x = SCREEN_WIDTH + 40
        roll = random_float()
        if roll < 0.5:
            return self.spawn_platform_row(x)
        if roll < 0.5 + 0.5 * (1 - self.config["virus_chance"]):
            return self.spawn_obstacle(x)
        return self.spawn_virus(x)

    # ---- loop ----
    def update(self):
        self.frames += 1
        progress = min(1.0, self.frames / 60 / LEVEL_TIME)
        self.speed = self.config["speed"] * (1 + (SPEED_GAIN - 1) * progress)
        self.distance += self.speed

        player = self.player
        bumped = player.update(self.obstacles, self.platforms)
        if bumped and bumped.hit_from_below():
            # a vacina do bloco "?" vai direto para o Ze
            play_sound("question_block.wav")
            amount = ITEM_KINDS["vaccine"]["ammo"]
            player.ammo += amount
            self.popups.append(Popup(bumped.x + (BLOCK_SIZE - ITEM_SIZE) // 2, bumped.y - ITEM_SIZE, amount))

        for popup in self.popups[:]:
            popup.update(self.speed)
            if popup.is_done():
                self.popups.remove(popup)

        # a UPA entra quando o tempo acaba; antes disso continua gerando coisas
        if self.goal is None:
            self.distance_since_spawn += self.speed
            if self.time_left <= 0:
                self.goal = Goal(SCREEN_WIDTH + 100)
            elif self.distance_since_spawn >= self.next_gap:
                used_width = self.spawn()
                self.distance_since_spawn = 0
                self.next_gap = used_width + random_int(*self.config["gap"])
        else:
            self.goal.update(self.speed)
            if self.goal.x <= player.x + player.width:
                self.won = True

        for group in (self.obstacles, self.platforms, self.items):
            for obj in group[:]:
                obj.update(self.speed)
                if obj.is_offscreen():
                    group.remove(obj)

        for enemy in self.enemies[:]:
            enemy.update(self.speed, self.obstacles)
            if enemy.is_offscreen():
                self.enemies.remove(enemy)
            elif check_collision(player, enemy):
                player.take_hit()
                play_sound("enemy_hit.wav")
                self.enemies.remove(enemy)

        for item in self.items[:]:
            if check_collision(player, item):
                sounds = {
                    "heart": "heart_collect.wav",
                    "jaleco": "labcoat_collect.wav",
                    "vaccine": "vaccines_collect.wav",
                    "syringe": "vaccines_collect.wav",
                }
                sound_name = sounds.get(item.kind)
                if sound_name:
                    play_sound(sound_name)

                player.collect(item)
                self.items.remove(item)

        for proj in self.projectiles[:]:
            proj.update()
            hit = False
            for enemy in self.enemies[:]:
                if check_collision(proj, enemy):
                    hit = True
                    if enemy.hit():
                        self.enemies.remove(enemy)
                    break
            if hit or proj.is_offscreen():
                self.projectiles.remove(proj)

    def draw_background(self, screen):
        theme = self.config["theme"]

        # 1 Céu com nuvens (estático na noite e loop lento nas demais)
        sky = load_image(f"backgrounds/{theme}_sky.png")
        if sky is not None:
            if theme in ("noite", "fase3"):
                sky_scaled = pygame.transform.scale(sky, (SCREEN_WIDTH, GROUND_Y))
                screen.blit(sky_scaled, (0, 0))
            else:
                sky_w = max(SCREEN_WIDTH, int(sky.get_width() * (GROUND_Y / sky.get_height())))
                sky_scaled = pygame.transform.scale(sky, (sky_w, GROUND_Y))
                offset = int(self.distance * 0.15) % sky_w
                screen.blit(sky_scaled, (-offset, 0))
                screen.blit(sky_scaled, (sky_w - offset, 0))

        # 2 Comunidade / Bairro (loop continuo sem espelho, crop leve na base do entardecer e tamanhos diferentes do near)
        near = load_image(f"backgrounds/{theme}_near.png")
        if near is not None:
            rect = near.get_bounding_rect()
            if rect.width > 0 and rect.height > 0:
                if theme == "entardecer":
                    bottom_trim = 1
                    if rect.height - bottom_trim > 1:
                        rect = pygame.Rect(rect.x, rect.y, rect.width, rect.height - bottom_trim)
                near = near.subsurface(rect)

            if theme == "entardecer":
                near_h = 235
            elif theme in ("noite", "fase3"):
                near_h = 320
            else:
                near_h = 250

            near_w = int(near.get_width() * (near_h / near.get_height()))
            near_scaled = pygame.transform.scale(near, (near_w, near_h))
            y_near = GROUND_Y - near_h - 4

            offset = int(self.distance * 0.55) % near_w
            x = -offset
            while x < SCREEN_WIDTH:
                screen.blit(near_scaled, (x, y_near))
                x += near_w

        # 3 Chão de pedras e grama 
        ground = load_image(f"ground_{theme}.png")
        if ground is None:
            pygame.draw.rect(screen, (90, 60, 40), (0, GROUND_Y, SCREEN_WIDTH, SCREEN_HEIGHT - GROUND_Y))
            return
        g_rect = ground.get_bounding_rect()
        if g_rect.width > 0 and g_rect.height > 0:
            # Cropa 1px extra do topo para eliminar qualquer pixel branco da grama
            top_trim = min(1, g_rect.height - 1)
            g_rect = pygame.Rect(g_rect.x, g_rect.y + top_trim, g_rect.width, g_rect.height - top_trim)
            ground = ground.subsurface(g_rect)
        ground_h = SCREEN_HEIGHT - GROUND_Y + 6
        ground_w = int(ground.get_width() * (ground_h / ground.get_height()))
        ground_scaled = pygame.transform.scale(ground, (ground_w, ground_h))
        offset = int(self.distance) % ground_w
        for x in range(-offset, SCREEN_WIDTH, ground_w):
            screen.blit(ground_scaled, (x, GROUND_Y - 6))
            

    def draw(self, screen):
        self.draw_background(screen)
        if self.goal:
            self.goal.draw(screen)
        for group in (self.obstacles, self.platforms, self.items, self.enemies, self.projectiles, self.popups):
            for obj in group:
                obj.draw(screen)
        self.player.draw(screen)