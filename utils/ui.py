import pygame

from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from classes.text import Text
from utils.helpers import wave

# Desenhos de interface no mesmo estilo da tela inicial (madeira, emblema azul e dourado).
# Usados pela tela de apresentacao da fase e pela tela de vitoria.

# Cores no mesmo estilo da tela inicial
GOLD = (255, 214, 70)
GOLD_DARK = (200, 140, 30)
NAVY = (18, 26, 52)
WOOD = (122, 74, 36)
WOOD_DARK = (70, 40, 18)
WOOD_LIGHT = (158, 102, 52)
METAL = (165, 170, 182)
GREEN = (60, 185, 75)
GREEN_LIGHT = (105, 220, 110)
GREEN_DARK = (22, 80, 34)

# Pontos de uma estrela de 5 pontas (raio 1), calculados a mao para nao precisar de math
STAR_POINTS = [(0, -1), (0.265, -0.364), (0.951, -0.309), (0.428, 0.139), (0.588, 0.809),
               (0, 0.45), (-0.588, 0.809), (-0.428, 0.139), (-0.951, -0.309), (-0.265, -0.364)]

def outlined_text(screen, text, x, y, size, color=(255, 255, 255), outline=(15, 15, 30), px=2):
    """Texto centralizado em (x, y) com contorno escuro, igual ao da tela inicial."""
    for dx in (-px, 0, px):
        for dy in (-px, 0, px):
            if dx or dy:
                Text(x + dx, y + dy, size=size, color=outline, bold=True).display(screen, text, center=True)
    Text(x, y, size=size, color=color, bold=True).display(screen, text, center=True)


def fit_size(text, size, max_width):
    """Diminui a fonte ate o texto caber na largura."""
    while size > 14 and Text(0, 0, size=size, bold=True).get_font().size(text)[0] > max_width:
        size -= 1
    return size


def draw_star(screen, cx, cy, radius, color):
    points = [(cx + px * radius, cy + py * radius) for px, py in STAR_POINTS]
    pygame.draw.polygon(screen, (40, 30, 10), [(x + 1, y + 2) for x, y in points])
    pygame.draw.polygon(screen, color, points)


def draw_heart(screen, cx, cy, size, color=(230, 50, 70)):
    r = size // 4
    pygame.draw.circle(screen, color, (cx - r, cy - r // 2), r + 1)
    pygame.draw.circle(screen, color, (cx + r, cy - r // 2), r + 1)
    pygame.draw.polygon(screen, color, [(cx - 2 * r - 1, cy - r // 2), (cx + 2 * r + 1, cy - r // 2), (cx, cy + 2 * r)])


def draw_metal_corners(screen, rect, size=10):
    for x, y in (rect.topleft, (rect.right - size, rect.top), (rect.left, rect.bottom - size),
                 (rect.right - size, rect.bottom - size)):
        pygame.draw.rect(screen, METAL, (x, y, size, size))
        pygame.draw.rect(screen, (60, 62, 70), (x, y, size, size), 2)
        pygame.draw.rect(screen, (230, 232, 240), (x + size // 2 - 1, y + size // 2 - 1, 2, 2))


def draw_wood_panel(screen, rect):
    """Painel de madeira com tabuas e cantos de metal (como o do podio)."""
    pygame.draw.rect(screen, (0, 0, 0), rect.move(0, 5), border_radius=6)
    pygame.draw.rect(screen, WOOD, rect, border_radius=6)
    for y in range(rect.top + 22, rect.bottom - 6, 22):
        pygame.draw.line(screen, WOOD_DARK, (rect.left + 4, y), (rect.right - 5, y), 2)
        pygame.draw.line(screen, WOOD_LIGHT, (rect.left + 4, y + 2), (rect.right - 5, y + 2), 1)
    pygame.draw.rect(screen, WOOD_DARK, rect, 4, border_radius=6)
    pygame.draw.rect(screen, WOOD_LIGHT, rect.inflate(-8, -8), 1, border_radius=4)
    draw_metal_corners(screen, rect)



def draw_shade(screen):
    """Escurece a fase atras da tela, em azul-noite."""
    shade = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    shade.fill((8, 12, 30, 215))
    screen.blit(shade, (0, 0))


def draw_title_badge(screen, title, subtitle, ticks):
    """Emblema azul com o titulo dourado e uma faixa com o subtitulo. Retorna onde a faixa termina."""
    badge = pygame.Rect(0, 0, 520, 64)
    badge.midtop = (SCREEN_WIDTH // 2, 10)
    pygame.draw.rect(screen, (0, 0, 0), badge.move(0, 5), border_radius=14)
    pygame.draw.rect(screen, (90, 200, 255), badge, border_radius=14)
    inner = badge.inflate(-8, -8)
    pygame.draw.rect(screen, (24, 64, 150), inner, border_radius=10)
    pygame.draw.rect(screen, (34, 86, 185), (inner.x, inner.y, inner.w, inner.h // 2), border_radius=10)
    pygame.draw.rect(screen, GOLD, inner, 2, border_radius=10)

    size = fit_size(title, 40, badge.width - 90)
    outlined_text(screen, title, badge.centerx, badge.centery, size, GOLD, (20, 24, 60), 3)

    twinkle = 11 + int(abs(wave(ticks, 50)) * 4)
    draw_star(screen, badge.left - 4, badge.centery, twinkle, GOLD)
    draw_star(screen, badge.right + 4, badge.centery, twinkle, GOLD)

    ribbon = pygame.Rect(0, 0, 420, 30)
    ribbon.midtop = (SCREEN_WIDTH // 2, badge.bottom + 8)
    pygame.draw.rect(screen, NAVY, ribbon, border_radius=8)
    pygame.draw.rect(screen, GOLD, ribbon, 2, border_radius=8)
    draw_heart(screen, ribbon.left + 20, ribbon.centery + 1, 14)
    draw_heart(screen, ribbon.right - 20, ribbon.centery + 1, 14)
    outlined_text(screen, subtitle, ribbon.centerx, ribbon.centery, fit_size(subtitle, 18, 350))
    return ribbon.bottom


def draw_green_button(screen, button, label, ticks):
    """Botao verde dentro de uma moldura de madeira, com "aperte ENTER" piscando."""
    frame = button.inflate(20, 16)
    draw_wood_panel(screen, frame)

    hover = button.collidepoint(pygame.mouse.get_pos())
    glow = int(abs(wave(ticks, 60)) * 25)
    base = (GREEN[0] + glow, GREEN[1] + glow // 2, GREEN[2]) if not hover else GREEN_LIGHT
    pygame.draw.rect(screen, base, button, border_radius=10)
    top_half = pygame.Rect(button.x + 4, button.y + 4, button.w - 8, button.h // 2 - 4)
    pygame.draw.rect(screen, GREEN_LIGHT, top_half, border_radius=8)
    pygame.draw.rect(screen, GREEN_DARK, button, 3, border_radius=10)

    outlined_text(screen, label, button.centerx, button.centery - 7,
                  fit_size(label, 28, button.w - 40), (255, 255, 255), GREEN_DARK)
    if (ticks // 30) % 2 == 0:
        outlined_text(screen, "aperte ENTER", button.centerx, button.centery + 18, 14,
                      (230, 255, 230), GREEN_DARK, 1)


def draw_plate(screen, center, width, label):
    """Plaquinha de madeira com titulo dourado (como a do "PODIO")."""
    plate = pygame.Rect(0, 0, width, 34)
    plate.center = center
    pygame.draw.rect(screen, (0, 0, 0), plate.move(0, 3), border_radius=6)
    pygame.draw.rect(screen, WOOD_LIGHT, plate, border_radius=6)
    pygame.draw.rect(screen, WOOD_DARK, plate, 3, border_radius=6)
    outlined_text(screen, label, plate.centerx, plate.centery, fit_size(label, 20, width - 18), GOLD, WOOD_DARK)
