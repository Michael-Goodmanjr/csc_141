import sys 

import pygame 
from settings import Settings
from ship import Ship

class AlienInvasion:
    """Overall class to manage game assets and behavior."""

    def __init__(self): 
        """Initialize the game, and create resources."""
        pygame.init() 

     
        pygame.display.set_caption("Alien Invasion")
        self.settings = Settings()
        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        self.ship = Ship(self)
     
        
     
     

    def run_game(self):
        """Start the main loop for the game."""
        while True: 
            #Watch for kepboard and mouse events. 
            def _check_events(self):
               for event in pygame.event.get(): 
                  if event.type == pygame.QUIT:
                     sys.exit() 

                     
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RIGHT:
                        # Move the ship to the right.
                        self.ship.moving_right = True
                elif event.type == pygame.KEYUP:
                     if event.key == pygame.K_RIGHT:
                           self.ship.moving_right = False                     

            self.screen.fill(self.settings.bg_color)
            self.ship.update()
            # Make the most recently drawn screen visible.
            pygame.display.flip() 
         
if __name__ == '__main__':
    # Make a game instance, and run the game. 
    ai = AlienInvasion()
    print("test")
    ai.run_game()       