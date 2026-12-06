import pygame, random
from circleshape import CircleShape
from constants import *
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    def draw(self, screen: pygame.display) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return None
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            movement1 = self.velocity.rotate(angle)
            movement2 = self.velocity.rotate(-angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            child1 = Asteroid(self.position[0], self.position[1], new_radius)
            child1.velocity = movement1 * 1.2
            child2 = Asteroid(self.position[0], self.position[1], new_radius)
            child2.velocity = movement2 * 1.2