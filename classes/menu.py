import pygame

from constants import (
    CONTROLS_BOX_H,
    CONTROLS_BOX_W,
    CONTROLS_BOX_X,
    CONTROLS_BOX_Y,
    CONTROLS_TIP_SIZE,
    CONTROLS_TITLE_SIZE,
    LEVELS,
    MENU_VOICE,
    NAME_MAX_LENGTH,
    RANKING_SHOW,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
    WHITE,
)
from classes.text import Text
from utils.helpers import load_image, play_sound
from utils.ranking import load_ranking


def _load_any_image(candidates):
    for path in candidates:
        img = load_image(path)
        if img is not None:
            return img
    for path in candidates:
        try:
            return pygame.image.load(path).convert_alpha()
        except (FileNotFoundError, pygame.error):
            pass
    return None


def _load_sky_night():
    return _load_any_image([
        "assets/images/backgrounds/noite_sky.png",
        "assets/images/backgrounds/noite_sky",
        "backgrounds/noite_sky.png",
        "backgrounds/noite_sky",
    ])


def _load_near_night():
    return _load_any_image([
        "assets/images/backgrounds/noite_near.png",
        "assets/images/backgrounds/noite_near",
        "backgrounds/noite_near.png",
        "backgrounds/noite_near",
    ])


def _load_sticker_overlay():
    """Imagem estática redefinida como adesivo (com transparência)."""
    return _load_any_image([
        "assets/images/menu_adesivo.png",
        "assets/images/menu_sticker.png",
        "assets/images/menu_bg.png",
        "menu_bg.png",
    ])


class Menu:
    """Tela inicial com céu noturno estático, camada near em loop, adesivo nítido e UI calibrada."""

    def __init__(self, name=""):
        self.name = name
        self.ranking = load_ranking()

        # Caixas interativas calibradas na arte 16:9
        self.input_box = self._rect_from_norm(0.242, 0.625, 0.176, 0.050)
        self.button = self._rect_from_norm(0.218, 0.706, 0.209, 0.112)

        # Centros dos degraus do podio (2°, 1°, 3°) abaixo do emblema/trofeu
        # Centro da frente de cada degrau (2°, 1°, 3°), medido na arte: o texto fica dentro do bloco
        self.podium_slots = {
            1: (0.625, 0.694),  # 2° lugar (prata)
            0: (0.749, 0.694),  # 1° lugar (ouro), abaixo do trofeu
            2: (0.874, 0.694),  # 3° lugar (bronze)
        }
        # Largura util da frente de cada degrau (o bloco tem ~117px em 960)
        self.podium_text_width = 0.100
        self.podium_center_x = 0.735
        self.extra_ranking_start_y = 0.805

        # Velocidade suave do loop da camada near (Fase 3)
        phase3 = LEVELS[2] if len(LEVELS) >= 3 else {"speed": 7}
        base_speed = phase3.get("speed", 7)
        self.near_speed = base_speed * 0.22
        self.near_scroll = 0.0

        self.warning = 0
        self.frames = 0

        self.sky_image = _load_sky_night()
        self.near_image = _load_near_night()
        self.sticker_image = _load_sticker_overlay()

        self._cached_sky = None
        self._cached_near = None
        self._cached_sticker = None
        self._cached_size = None
        self._input_fonts = {}

        play_sound(MENU_VOICE)

    def _get_input_font(self, size):
        if size not in self._input_fonts:
            self._input_fonts[size] = pygame.font.SysFont("arial", size, bold=True)
        return self._input_fonts[size]

    def _rect_from_norm(self, nx, ny, nw, nh):
        return pygame.Rect(
            int(SCREEN_WIDTH * nx),
            int(SCREEN_HEIGHT * ny),
            int(SCREEN_WIDTH * nw),
            int(SCREEN_HEIGHT * nh),
        )

    def _pos_from_norm(self, nx, ny):
        return int(SCREEN_WIDTH * nx), int(SCREEN_HEIGHT * ny)

    def _scale_sharp(self, img, supersample=False):
        if img is None:
            return None
        target = (SCREEN_WIDTH, SCREEN_HEIGHT)
        if img.get_size() == target:
            return img
        if supersample:
            hi_size = (SCREEN_WIDTH * 2, SCREEN_HEIGHT * 2)
            hi = pygame.transform.smoothscale(img, hi_size)
            return pygame.transform.smoothscale(hi, target)
        return pygame.transform.smoothscale(img, target)

    def _refresh_scaled_cache(self):
        size = (SCREEN_WIDTH, SCREEN_HEIGHT)
        if self._cached_size != size:
            self._cached_sky = self._scale_sharp(self.sky_image, supersample=False)
            self._cached_near = self._scale_sharp(self.near_image, supersample=False)
            self._cached_sticker = self._scale_sharp(self.sticker_image, supersample=True)
            self._cached_size = size

    def _draw_horizontal_loop(self, screen, surf, scroll_value):
        if surf is None:
            return
        offset = -int(scroll_value)
        screen.blit(surf, (offset, 0))
        screen.blit(surf, (offset + SCREEN_WIDTH, 0))

    def _draw_night_background(self, screen):
        self._refresh_scaled_cache()

        if self._cached_sky is None and self._cached_near is None:
            screen.fill((10, 14, 28))
            return

        # 1. Céu noturno (com a lua) estático no fundo
        if self._cached_sky is not None:
            screen.blit(self._cached_sky, (0, 0))
        else:
            screen.fill((10, 14, 28))

        # 2. Apenas a camada near em loop horizontal
        if self._cached_near is not None:
            self.near_scroll = (self.near_scroll + self.near_speed) % SCREEN_WIDTH
            self._draw_horizontal_loop(screen, self._cached_near, self.near_scroll)

    def _draw_sticker_layer(self, screen):
        self._refresh_scaled_cache()
        if self._cached_sticker is not None:
            screen.blit(self._cached_sticker, (0, 0))

    def _draw_outlined_text(
        self,
        screen,
        text,
        x,
        y,
        size,
        color=WHITE,
        outline_color=(15, 15, 20),
        outline_px=2,
        center=True,
    ):
        for dx in (-outline_px, 0, outline_px):
            for dy in (-outline_px, 0, outline_px):
                if dx != 0 or dy != 0:
                    Text(x + dx, y + dy, size=size, color=outline_color, bold=True).display(
                        screen, text, center=center, shadow=False
                    )
        Text(x, y, size=size, color=color, bold=True).display(
            screen, text, center=center, shadow=False
        )

    def handle_event(self, event):
        """Retorna True quando o jogador pede para comecar."""
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.button.collidepoint(event.pos):
                return self.try_start()

        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                return self.try_start()
            if event.key == pygame.K_BACKSPACE:
                self.name = self.name[:-1]
            elif event.unicode and event.unicode.isprintable() and len(self.name) < NAME_MAX_LENGTH:
                self.name += event.unicode
        return False

    def try_start(self):
        if self.name.strip():
            self.name = self.name.strip()
            return True
        self.warning = 60
        return False

    def draw(self, screen):
        self.frames += 1
        if self.warning > 0:
            self.warning -= 1

        # 1. Céu noturno estático + camada near noturna em loop suave
        self._draw_night_background(screen)

        # 2. Camada estática / adesivo nítido por cima do cenário
        self._draw_sticker_layer(screen)

        # 3. Elementos interativos e textos
        self.draw_name_input(screen)
        self.draw_controls_info(screen)
        self.draw_warning_feedback(screen)
        self.draw_podium(screen)

    def draw_name_input(self, screen):
        if self.warning > 0 and (self.warning // 8) % 2 == 0:
            pygame.draw.rect(screen, (235, 55, 55), self.input_box.inflate(4, 4), 3, border_radius=6)

        font_size = max(26, int(self.input_box.height * 0.95))
        font = self._get_input_font(font_size)
        text_color = (20, 30, 60)
        box_center = (self.input_box.centerx + int(SCREEN_WIDTH * 0.008), self.input_box.centery)

        if self.name:
            surf = font.render(self.name, True, text_color)
            rect = surf.get_rect(center=box_center)
            screen.blit(surf, rect)
            cursor_x = rect.right + 4
        else:
            cursor_x = box_center[0]

        if (self.frames // 30) % 2 == 0:
            cursor_surf = font.render("|", True, text_color)
            cursor_rect = cursor_surf.get_rect(midleft=(cursor_x, box_center[1]))
            screen.blit(cursor_surf, cursor_rect)

    def _fit_text_size(self, text, base_size, max_width):
        size = max(10, base_size)
        while size > 10:
            font = self._get_input_font(size)
            if font.size(text)[0] <= max_width:
                return size
            size -= 1
        return size

    def draw_controls_info(self, screen):
        box = self._rect_from_norm(
            CONTROLS_BOX_X,
            CONTROLS_BOX_Y,
            CONTROLS_BOX_W,
            CONTROLS_BOX_H,
        )

        overlay = pygame.Surface((box.width, box.height), pygame.SRCALPHA)
        pygame.draw.rect(overlay, (14, 20, 36, 240), overlay.get_rect(), border_radius=8)
        pygame.draw.rect(overlay, (240, 200, 75, 255), overlay.get_rect(), width=2, border_radius=8)
        screen.blit(overlay, box.topleft)

        title_text = "CONTROLES: ESPAÇO: pula  •  X: joga vacina"
        tip_text = "Chegue na UPA com o máximo de vacinas!"
        max_text_w = max(40, box.width - 16)

        base_title = max(12, int(SCREEN_HEIGHT * (CONTROLS_TITLE_SIZE / 540)))
        base_tip = max(11, int(SCREEN_HEIGHT * (CONTROLS_TIP_SIZE / 540)))

        title_size = self._fit_text_size(title_text, base_title, max_text_w)
        tip_size = self._fit_text_size(tip_text, base_tip, max_text_w)

        line_offset = max(10, int(box.height * 0.22))

        self._draw_outlined_text(
            screen,
            title_text,
            box.centerx,
            box.centery - line_offset,
            size=title_size,
            color=(255, 235, 110),
            outline_color=(10, 12, 20),
            outline_px=2,
            center=True,
        )
        self._draw_outlined_text(
            screen,
            tip_text,
            box.centerx,
            box.centery + line_offset - tip_size // 2,
            size=tip_size,
            color=WHITE,
            outline_color=(10, 12, 20),
            outline_px=2,
            center=True,
        )

    def draw_warning_feedback(self, screen):
        if self.warning > 0:
            wx, wy = self._pos_from_norm(0.322, 0.845)
            self._draw_outlined_text(
                screen,
                "Digite seu nome antes de jogar!",
                wx,
                wy,
                size=max(16, int(SCREEN_HEIGHT * 0.026)),
                color=(255, 110, 110),
                outline_px=2,
                center=True,
            )

    def draw_podium(self, screen):
        name_size = max(14, int(SCREEN_HEIGHT * 0.028))
        score_size = max(12, int(SCREEN_HEIGHT * 0.024))
        line_gap = max(14, int(SCREEN_HEIGHT * 0.028))
        max_w = int(SCREEN_WIDTH * self.podium_text_width)

        for rank_idx, (nx, ny) in self.podium_slots.items():
            if rank_idx < len(self.ranking):
                entry = self.ranking[rank_idx]
                px, py = self._pos_from_norm(nx, ny)
                lines = [
                    (entry["name"], name_size, WHITE),
                    (f"{entry['vaccines']} vacinas", score_size, (220, 255, 220)),
                    (f"e {entry['antibiotics']} antibióticos", score_size, (190, 240, 255)),
                ]
                for i, (text, size, color) in enumerate(lines):
                    # diminui a letra ate caber na frente do degrau (com o contorno)
                    self._draw_outlined_text(
                        screen,
                        text,
                        px,
                        py + i * line_gap,
                        size=self._fit_text_size(text, size, max_w - 4),
                        color=color,
                        outline_px=1 if i else 2,
                        center=True,
                    )

        extra_x, start_y = self._pos_from_norm(self.podium_center_x, self.extra_ranking_start_y)
        extra_size = max(15, int(SCREEN_HEIGHT * 0.025))
        row_gap = max(21, int(SCREEN_HEIGHT * 0.033))
        for i in range(3, RANKING_SHOW):
            if i < len(self.ranking):
                entry = self.ranking[i]
                self._draw_outlined_text(
                    screen,
                    f"{i + 1}º  {entry['name']}  -  {entry['vaccines']} vacinas e {entry['antibiotics']} antibióticos",
                    extra_x,
                    start_y + (i - 3) * row_gap,
                    size=extra_size,
                    color=WHITE,
                    outline_px=2,
                    center=True,
                )

        if not self.ranking:
            self._draw_outlined_text(
                screen,
                "Ainda não há recordes. Seja o primeiro!",
                extra_x,
                start_y + 8,
                size=extra_size,
                color=WHITE,
                outline_px=2,
                center=True,
            )