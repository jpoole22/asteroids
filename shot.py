from circleshape import CircleShape
from constants import LINE_WIDTH
from constants import PLAYER_SHOOT_SPEED
import pygame

class Shot(CircleShape):

    def __init__(self, x, y, radius, rotation):
        super().__init__(x, y, radius)

        self.velocity = pygame.Vector2 (0, 1) * PLAYER_SHOOT_SPEED
        self.rotation = rotation

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SHOOT_SPEED * dt
        self.position += rotated_with_speed_vector