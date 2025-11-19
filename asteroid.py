import pygame 
from constants import *
from circleshape import CircleShape
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.rotation = 0
    def draw(self, screen):
        pygame.draw.circle(screen, (255, 255, 255), (int(self.position.x), int(self.position.y)), self.radius, width=LINE_WIDTH)
        return
    def update(self, dt,dt2 = 0):
        self.position += self.velocity * dt
    def split(self):
        if self.radius / 2 >= ASTEROID_MIN_RADIUS:
            from asteroid import Asteroid
            a = Asteroid(self.position.x, self.position.y, self.radius - ASTEROID_MIN_RADIUS)
            b = Asteroid(self.position.x, self.position.y, self.radius - ASTEROID_MIN_RADIUS)
            import random
            c = random.randint(20,30)
            a.velocity = 1.2 * self.velocity.rotate(c)
            b.velocity = 1.2 * self.velocity.rotate(-c)
        self.kill()