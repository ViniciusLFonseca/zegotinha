import pygame

from constants import (
    FPS,
    LEVELS,
    LEVEL_INTROS,
    MENU_MUSIC,
    MUSIC_BY_LEVEL,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
    VICTORY_VIDEOS,
    WINDOW_TITLE,
)
from classes.hud import Hud
from classes.level import Level
from classes.levelintro import LevelIntro
from classes.menu import Menu
from classes.text import Text
from classes.victory import Victory
from utils.ranking import save_score
from utils.helpers import play_music, stop_music, play_sound


def draw_message(screen, title, lines):
    overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 160))
    screen.blit(overlay, (0, 0))

    Text(SCREEN_WIDTH // 2, 200, size=52, bold=True).display(screen, title, center=True, shadow=True)
    for i, line in enumerate(lines):
        Text(SCREEN_WIDTH // 2, 270 + i * 36, size=26).display(screen, line, center=True, shadow=True)


def main():
    pygame.init()
    pygame.font.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption(WINDOW_TITLE)
    clock = pygame.time.Clock()

    hud = Hud()
    menu = Menu()
    level_number = 0
    level = Level(level_number)

    # menu | intro | playing | level_won | game_over | finished
    state = "menu"
    player_name = ""
    total_vaccines = 0      # seringas pegas nesta partida
    total_antibiotics = 0   # frascos verdes pegos nesta partida
    ranking_position = None
    victory = None        # tela do Ze dancando ao chegar na UPA
    intro = None

    running = True
    paused = False
    current_music_track = None

    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif state == "menu":
                if menu.handle_event(event):
                    player_name = menu.name
                    total_vaccines = 0
                    total_antibiotics = 0
                    level_number = 0
                    level = Level(level_number)
                    paused = False
                    if LEVEL_INTROS:
                        intro = LevelIntro(LEVEL_INTROS[level_number % len(LEVEL_INTROS)])
                        state = "intro"
                    else:
                        state = "playing"

            elif state == "intro":
                if intro.handle_event(event):
                    state = "playing"

            elif state in ("level_won", "finished"):
                if victory.handle_event(event):
                    if state == "level_won":
                        level_number += 1
                        level = Level(level_number)
                        paused = False
                        if LEVEL_INTROS:
                            intro = LevelIntro(LEVEL_INTROS[level_number % len(LEVEL_INTROS)])
                            state = "intro"
                        else:
                            state = "playing"
                    else:
                        menu = Menu(player_name)
                        level = Level(0)
                        paused = False
                        state = "menu"

            elif event.type == pygame.KEYDOWN:
                # atalhos para pular direto para as fases (para testes)
                if event.key == pygame.K_F2:
                    level_number = 1  # Fase 2
                    level = Level(level_number)
                    paused = False
                    state = "playing"
                elif event.key == pygame.K_F3:
                    level_number = 2  # Fase 3
                    level = Level(level_number)
                    paused = False
                    state = "playing"
                # -----------------------------------------------------------

                elif state == "playing":
                    if event.key == pygame.K_ESCAPE:
                        paused = not paused
                    elif paused and event.key == pygame.K_m:
                        paused = False
                        menu = Menu(player_name)
                        level = Level(0)
                        state = "menu"
                    elif not paused:
                        if event.key == pygame.K_SPACE:
                            level.jump()
                        elif event.key == pygame.K_x:
                            level.throw()
                elif state == "game_over" and event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    menu = Menu(player_name)
                    level = Level(0)
                    state = "menu"

        if state == "menu":
            if current_music_track != "menu":
                if current_music_track is not None:
                    stop_music()
                play_music(MENU_MUSIC, loops=-1, volume=0.5)
                current_music_track = "menu"

        elif state == "playing":
            track = f"level-{level_number}"
            if current_music_track != track:
                if current_music_track is not None:
                    stop_music()
                play_music(MUSIC_BY_LEVEL[level_number], loops=-1, volume=0.5)
                current_music_track = track

        elif state not in ("level_won", "finished"):
            if current_music_track is not None:
                stop_music()
                current_music_track = None

        if state == "playing" and not paused:
            level.update()
            if level.lost:
                state = "game_over"
                play_sound("game_over.mp3")
                ranking_position = save_score(player_name, total_vaccines, total_antibiotics)
            elif level.won:
                level_vaccines = level.player.vaccines
                level_antibiotics = level.player.antibiotics
                total_vaccines += level_vaccines
                total_antibiotics += level_antibiotics
                video = VICTORY_VIDEOS[level_number % len(VICTORY_VIDEOS)]
                if level_number == len(LEVELS) - 1:
                    state = "finished"
                    ranking_position = save_score(player_name, total_vaccines, total_antibiotics)
                    victory = Victory(f"PARABÉNS, {player_name.upper()}!", f"{ranking_position}º LUGAR NO RANKING", [
                        ("ANTIBIÓTICOS", str(total_antibiotics), "no total", "vaccine"),
                        ("VACINAS", str(total_vaccines), "no total", "syringe")], "VOLTAR AO INÍCIO", video)
                else:
                    state = "level_won"
                    victory = Victory("CHEGOU NA UPA!", f"FASE {level_number + 1} CONCLUÍDA", [
                        ("ANTIBIÓTICOS", str(level_antibiotics), "pegos", "vaccine"),
                        ("VACINAS", str(level_vaccines), "pegas", "syringe")], "IR PARA A PRÓXIMA FASE", video)

        if state == "menu":
            menu.draw(screen)
        elif state == "intro":
            intro.draw(screen)
        else:
            level.draw(screen)
            hud.draw(screen, level.player, level.time_left)

        if state == "playing" and paused:
            draw_message(screen, "Jogo Pausado", [
                "ESC: continuar partida",
                "M: voltar ao menu inicial"])
        elif state in ("level_won", "finished"):
            victory.draw(screen)
        elif state == "game_over":
            draw_message(screen, "Fim de Jogo", [
                f"Total: {total_vaccines} vacinas e {total_antibiotics} antibióticos  -  {ranking_position}º lugar",
                "ENTER: voltar ao início"])

        pygame.display.update()

    pygame.quit()


if __name__ == "__main__":
    main()