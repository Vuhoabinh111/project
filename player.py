from circleshape import CircleShape
from constants import *
import pygame
class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation  = 0
        self.cooldown = 0
    # in the Player class
    def draw(self, screen):
        pygame.draw.polygon(screen, (255, 255, 255), self.triangle(), width=LINE_WIDTH)
        return
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    def rotate(self,  dt):
        self.rotation += PLAYER_TURN_SPEED * dt 
    def move(self, dt):
        direction = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += direction * PLAYER_SPEED * dt
    def update(self, dt1,dt2):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            dt1 = abs(dt1) * -1
            self.rotate(dt1)
        if keys[pygame.K_d]:
            dt1 = abs(dt1)
            self.rotate(dt1)
        if keys[pygame.K_w]:
            dt2 = abs(dt2)
            self.move(dt2)
        if keys[pygame.K_s]:
            dt2 = abs(dt2) * -1
            self.move(dt2)
        if keys[pygame.K_SPACE] and self.cooldown <= 0:
            from shot import Shot
            forward = pygame.Vector2(0, 1).rotate(self.rotation)
            position = self.position + forward * self.radius
            velocity = forward * PLAYER_SHOOT_SPEED
            Shot(position, velocity, SHOOT_RADIUS)
            # global cooldown
            self.cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS
    def set_cooldown(self,value):
        self.cooldown = value
        