
import pygame
from circleshape import CircleShape
class Shot(CircleShape):   
    def __init__(self, position, velocity, radius):
        super().__init__(position.x, position.y, radius)
        self.velocity = velocity
    def draw(self, screen):
        pygame.draw.circle(screen, (255, 255, 255), (int(self.position.x), int(self.position.y)), self.radius)
        return
    def update(self, dt,dt2 = 0):
        self.position += self.velocity * dt