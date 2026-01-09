import pygame
from logger import log_event
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player
from asteroidfield import AsteroidField
from asteroid import Asteroid
import sys
from shot import Shot

# Initialize pygame and create the main window
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
game_active = True

# Handle the fps
clock = pygame.time.Clock()
dt = 0

# Groups for managing updatable and drawable objects
updatable = pygame.sprite.Group()
drawable = pygame.sprite.Group()

# Assign the player to the groups
Player.containers = (updatable, drawable)

# Instantiate the player
player = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

# Assign the asteroid to the groups
asteroids = pygame.sprite.Group()
Asteroid.containers = (asteroids, updatable, drawable)

# Instantiate the asteroid field
AsteroidField.containers = (updatable)
asteroid_field = AsteroidField()

# Create shot group
shots = pygame.sprite.Group()
# Assign the shot to the groups
Shot.containers = (shots, updatable, drawable)

while(game_active):
    log_state()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_active = False

    updatable.update(dt)
    for asteroid in asteroids:
        if player.collides_with(asteroid):
            log_event("player_hit")
            print("Game Over!")
            sys.exit()
        for shot in shots:
            if shot.collides_with(asteroid):
                log_event("asteroid_shot")
                shot.kill()
                asteroid.split()

    screen.fill("black")

    for sprite in drawable:
        sprite.draw(screen)
    pygame.display.flip()
    dt = clock.tick(60) / 1000  # dt in seconds
    



def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")

print(f"Screen width: {SCREEN_WIDTH}")
print(f"Screen height: {SCREEN_HEIGHT}")

if __name__ == "__main__":
    main()
