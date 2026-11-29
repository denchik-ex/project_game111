import pygame

from src.audio import AudioManager
from src.input_handler import InputHandler
from src.progress import Progress
from src.session import GameSession
from src.settings import (
    FONT_SIZE,
    FPS,
    HUD_MARGIN,
    TEXT_COLOR,
)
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

        self.session = GameSession()

        self.state = "menu"
        self.running = True

    def get_percent(self):
        return self.session.get_percent()

    def quit_game(self):
        self.progress.save(self.get_percent())
        self.running = False

    def pause(self):
        self.state = "paused"
        self.audio.pause_music()

    def resume(self):
        self.state = "playing"
        self.audio.resume_music()

    def restart(self):
        self.session = GameSession()
        self.state = "playing"
        self.audio.start_music()

    def finish_attempt(self, state):
        self.progress.save(self.get_percent())
        self.state = state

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

        result = self.session.update()

        if result != "playing":
            self.finish_attempt(result)

    def draw_world(self):
        self.window.draw_ground()

        for obstacle in self.session.obstacles:
            obstacle.draw(self.window.screen)

        self.session.player.draw(self.window.screen)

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

    def draw(self):
        self.window.clear()
        screen = self.window.screen

        if self.state == "menu":
            self.ui.draw_menu(screen)

        elif self.state == "game_over":
            self.ui.draw_game_over(screen)

        elif self.state == "victory":
            self.ui.draw_victory(
                screen,
                self.get_percent(),
                self.progress.best,
            )

        else:
            self.draw_world()

            if self.state == "paused":
                self.ui.draw_pause(screen)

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