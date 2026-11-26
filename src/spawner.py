from src.level import LEVEL_OBSTACLES
from src.obstacles import Obstacle
from src.settings import WIDTH


class ObstacleSpawner:
    def __init__(self):
        self.obstacles = []
        self.next_index = 0

    def reset(self):
        self.obstacles = []
        self.next_index = 0

    def update(self, distance):
        self.spawn_obstacles(distance)
        self.remove_off_screen_obstacles()

        return self.obstacles

    def spawn_obstacles(self, distance):
        while (
            self.next_index < len(LEVEL_OBSTACLES)
            and distance >= LEVEL_OBSTACLES[self.next_index][0] - WIDTH
        ):
            x, kind = LEVEL_OBSTACLES[self.next_index]

            current_x = x - distance

            self.obstacles.append(
                Obstacle(current_x, kind)
            )

            self.next_index += 1

    def remove_off_screen_obstacles(self):
        self.obstacles = [
            obstacle
            for obstacle in self.obstacles
            if not obstacle.is_off_screen()
        ]