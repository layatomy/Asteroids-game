
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_event
import sys
from circleshape import CircleShape
from shot import Shot

def main():
    pygame.init()
    
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
 
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    
    print(f"Screen width: {SCREEN_WIDTH} \n Screen height: {SCREEN_HEIGHT}")
    
    
    dt = 0.0
    clock = pygame.time.Clock()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    
    Player.containers = (updatable,drawable)
    Player_obj = Player(SCREEN_WIDTH/ 2, SCREEN_HEIGHT / 2)
    
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (updatable,drawable,asteroids)
    
    
    AsteroidField.containers = (updatable,)
    asteroid_field_obj = AsteroidField()
    
    shots = pygame.sprite.Group()
    Shot.containers = (updatable,drawable,shots)
   
    
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        updatable.update(dt)
        for asteroid in asteroids:
           
            if asteroid.collides_with(Player_obj):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
                
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()
                
                
        screen.fill("black")
        for obj in drawable:
           obj.draw(screen)
        pygame.display.flip()
        
            
        dt = clock.tick(60) / 1000
        
if __name__ == "__main__":
    main()
    
    

