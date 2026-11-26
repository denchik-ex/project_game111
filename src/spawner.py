from src.level import LEVEL_OBSTACLES
from src.obstacles import Obstacle


class ObstacleSpawner:
    def __init__(self):
        self.obstacles = []
        self.next_index = 0
        self.last_spawn_distance = -1000
        self.difficulty = 0

    def reset(self):
        self.obstacles = []
        self.next_index = 0
        self.last_spawn_distance = -1000
        self.difficulty = 0

    def update(self, distance):
        self.increase_difficulty(distance)
        self.spawn_obstacles(distance)
        self.remove_off_screen_obstacles()

        return self.obstacles

    def increase_difficulty(self, distance):
        new_difficulty = distance // 1000

        if new_difficulty > self.difficulty:
            self.difficulty = new_difficulty

    def spawn_obstacles(self, distance):
        while (
            self.next_index < len(LEVEL_OBSTACLES)
            and distance >= LEVEL_OBSTACLES[self.next_index][0]
        ):
            x, kind = LEVEL_OBSTACLES[self.next_index]

            if self.can_spawn(x):
                self.obstacles.append(
                    Obstacle(x, kind)
                )
                self.last_spawn_distance = x

            self.next_index += 1

    def can_spawn(self, x):
        minimum_distance = 150 - self.difficulty * 10

        if minimum_distance < 100:
            minimum_distance = 100

        return x - self.last_spawn_distance >= minimum_distance

    def remove_off_screen_obstacles(self):
        self.obstacles = [
            obstacle
            for obstacle in self.obstacles
            if not obstacle.is_off_screen()
        ]