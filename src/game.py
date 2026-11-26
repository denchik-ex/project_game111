import pygame

from src.audio import AudioManager
from src.input_handler import InputHandler
from src.level import LEVEL_OBSTACLES
from src.obstacles import Obstacle
from src.player import Player
from src.progress import Progress
from src.settings import (
    FONT_SIZE,
    FPS,
    HEIGHT,
    HUD_MARGIN,
    LEVEL_LENGTH,
    OBSTACLE_SPEED,
    TEXT_COLOR,
    WIDTH,
)
from src.spawner import ObstacleSpawner
from src.ui import UI
from src.window import Window


class Game:
    def __init__(self):
        pygame.init()

        self.window = Window()
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("arial", FONT_SIZE)
        self.progress = Progress()

        self.ui = UI()

        self.audio = AudioManager()
        self.input_handler = InputHandler(self)

        self.player = Player()
        self.spawner = ObstacleSpawner()
        self.obstacles = []
        self.distance = 0

        self.state = "menu"
        self.running = True

    def quit_game(self):
        self.progress.save(self.get_percent())
        self.running = False

    def pause(self):
        self.state = "paused"
        self.audio.pause_music()

    def resume(self):
        self.state = "playing"
        self.audio.resume_music()

    def get_percent(self):
        return min(
            100,
            self.distance * 100 // LEVEL_LENGTH,
        )

    def restart(self):
        self.player = Player()

        self.distance = 0
        self.state = "playing"

        self.spawner.reset()
        self.obstacles = []

        self.audio.start_music()

    def finish_attempt(self, state):
        self.progress.save(self.get_percent())
        self.state = state

        self.obstacles = []

        self.audio.stop_music()

        if state == "game_over":
            self.audio.play("fail")

        elif state == "victory":
            self.audio.play("victory")

    def handle_events(self):
        for event in pygame.event.get():
            self.input_handler.handle(event)

    def update(self):
        if self.state != "playing":
            return

        self.player.update()

        self.distance = min(
            self.distance + OBSTACLE_SPEED,
            LEVEL_LENGTH,
        )

        self.obstacles = self.spawner.update(
            self.distance
        )

        for obstacle in self.obstacles:
            obstacle.update()

            if self.player.rect.colliderect(
                obstacle.rect
            ):
                self.finish_attempt("game_over")
                return

        if self.distance >= LEVEL_LENGTH:
            self.finish_attempt("victory")

    def draw_centered_text(self, text, font, y):
        image = font.render(text, True, TEXT_COLOR)
        rect = image.get_rect(
            center=(WIDTH // 2, y)
        )

        self.window.screen.blit(image, rect)

    def draw_world(self):
        self.window.draw_ground()

        for obstacle in self.obstacles:
            obstacle.draw(self.window.screen)

        self.player.draw(self.window.screen)

        current = self.get_percent()
        best = max(current, self.progress.best)

        image = self.font.render(
            f"Прогресс: {current}%   Рекорд: {best}%",
            True,
            TEXT_COLOR,
        )

        self.window.screen.blit(
            image,
            (HUD_MARGIN, HUD_MARGIN),
        )

    def draw_pause_screen(self):
        self.draw_centered_text(
            "Пауза",
            self.font,
            HEIGHT // 2,
        )

        self.draw_centered_text(
            "P — продолжить",
            self.font,
            HEIGHT // 2 + 40,
        )

        self.draw_centered_text(
            "Esc — главное меню",
            self.font,
            HEIGHT // 2 + 80,
        )

    def draw_victory_screen(self):
        self.draw_centered_text(
            "Уровень пройден!",
            self.font,
            HEIGHT // 2 - 120,
        )

        self.draw_centered_text(
            f"Пройдено: {self.get_percent()}%",
            self.font,
            HEIGHT // 2 - 60,
        )

        self.draw_centered_text(
            f"Рекорд: {self.progress.best}%",
            self.font,
            HEIGHT // 2,
        )

        self.draw_centered_text(
            "R — попробовать снова",
            self.font,
            HEIGHT // 2 + 60,
        )

        self.draw_centered_text(
            "Esc — главное меню",
            self.font,
            HEIGHT // 2 + 120,
        )

    def draw(self):
        self.window.clear()

        if self.state == "menu":
            self.ui.draw_menu(self.window.screen)

        elif self.state == "game_over":
            self.ui.draw_game_over(self.window.screen)

        elif self.state == "victory":
            self.draw_victory_screen()

        else:
            self.draw_world()

            if self.state == "paused":
                self.draw_pause_screen()

        self.window.update()

    def run(self):
        while self.running:
            self.handle_events()

            if not self.running:
                break

            self.update()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()