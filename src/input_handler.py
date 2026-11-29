import pygame


class InputHandler:
    def __init__(self, game):
        self.game = game

    def handle(self, event):
        if event.type == pygame.QUIT:
            self.game.quit_game()
            return

        if event.type != pygame.KEYDOWN:
            return

        if event.key == pygame.K_ESCAPE:
            self.handle_escape()
            return

        if self.game.state == "menu":
            self.handle_menu(event.key)

        elif self.game.state == "playing":
            self.handle_playing(event.key)

        elif self.game.state == "paused":
            self.handle_paused(event.key)

        elif self.game.state in ("game_over", "victory"):
            self.handle_result(event.key)

    def handle_escape(self):
        if self.game.state == "menu":
            self.game.quit_game()
        else:
            self.game.finish_attempt("menu")

    def handle_menu(self, key):
        if key == pygame.K_RETURN:
            self.game.restart()

    def handle_playing(self, key):
        if key in (pygame.K_SPACE, pygame.K_UP):
            player = self.game.session.player

            if player.on_ground:
                player.jump()
                self.game.audio.play("jump")

        elif key == pygame.K_p:
            self.game.pause()

    def handle_paused(self, key):
        if key == pygame.K_p:
            self.game.resume()

    def handle_result(self, key):
        if key == pygame.K_r:
            self.game.restart()