import sys
import pygame
from asteroid import Asteroid
from asteroidsfeild import AsteroidField
from logger import *
from constants import *
from player import *
from shot import  Shot
def main():
    # Initialize pygame and create the sprite groups first so
    # that sprites added during construction are registered.
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    running = True
    clock = pygame.time.Clock() 

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    # Set containers on the Player class so instances add themselves
    # to the groups during their __init__.
    
    Player.containers = (updatable, drawable)
    AsteroidField.containers = (updatable)
    Asteroid.containers = (asteroids,drawable,updatable)
    Shot.containers = (shots,drawable,updatable)
    dt = 0
    player = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
    asteroid_field = AsteroidField()
    while running:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 
        screen.fill((0, 0, 0))
        for sprite in drawable:
            sprite.draw(screen)
        pygame.display.flip()
        for sprite in updatable:
            sprite.update(dt,dt)
            player.set_cooldown(player.cooldown - 0.001)
            if isinstance(sprite, Asteroid):
                if player.collides_with(sprite):
                    log_event("player_hit")
                    print("Player hit an asteroid!")
                    sys.exit()
            if isinstance(sprite, Shot):
                for sprite2 in updatable:
                    if isinstance(sprite2,Asteroid):
                        if sprite.collides_with(sprite2):
                            log_event("asteroid_shot")
                            log_event("asteroid_split")
                            sprite2.split()
                            sprite.kill()

        # Convert milliseconds returned by tick() to seconds
        # (game constants expect seconds-based dt).
        dt = clock.tick(60) / 1000.0
if __name__ == "__main__":
    main()
