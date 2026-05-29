from constants import*
import pygame
from circleshape import *
from logger import log_event
import random

class Asteroid(CircleShape):

    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
        #self.position: pygame.Vector2 = pygame.Vector2(x, y)
        #self.radius = radius

    def draw(self, surface: pygame.Surface) -> None:
        pygame.draw.circle(surface, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")

        self.angle = random.uniform(20.0, 50.0)
        self.new_radius = self.radius - ASTEROID_MIN_RADIUS
        self.new_vec1 = self.velocity.rotate(self.angle)
        self.new_vec2 = self.velocity.rotate(-1 * self.angle)

        ast_split1 = Asteroid(self.position.x, self.position.y, self.new_radius)
        ast_split2 = Asteroid(self.position.x, self.position.y, self.new_radius)
        
        ast_split1.velocity = self.new_vec1 * 1.2
        ast_split2.velocity = self.new_vec2 * 1.2