import pygame
from constants import *
from circleshape import *


class Shot(CircleShape):

    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, surface: pygame.Surface) -> None:
        pygame.draw.circle(surface, "white", self.position, SHOT_RADIUS, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt