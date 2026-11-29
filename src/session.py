from src.player import Player
from src.settings import LEVEL_LENGTH, OBSTACLE_SPEED
from src.spawner import ObstacleSpawner


class GameSession:
    # состояние и логика одной попытки

    def __init__(self):
        self.player = Player()
        self.spawner = ObstacleSpawner()
        self.obstacles = []
        self.distance = 0

    def get_percent(self):
        return min(
            100,
            self.distance * 100 // LEVEL_LENGTH,
        )

    def update(self):
        self.player.update()

        self.distance = min(
            self.distance + OBSTACLE_SPEED,
            LEVEL_LENGTH,
        )

        self.obstacles = self.spawner.update(self.distance)

        for obstacle in self.obstacles:
            obstacle.update()

            if self.player.rect.colliderect(obstacle.rect):
                return "game_over"

        if self.distance >= LEVEL_LENGTH:
            return "victory"

        return "playing"