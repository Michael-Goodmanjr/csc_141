import pygame


class Ship:
    """Manage the player's spaceship."""

    def __init__(self, ai_game):
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = self.screen.get_rect()

        # Load the ship image.
        self.image = pygame.image.load(
            'assignments/12_a_ship_that_fires_bullets/media/ship.png'
        )
        self.rect = self.image.get_rect()

        # Place the ship at the bottom center.
        self.rect.midbottom = self.screen_rect.midbottom

        # Store the horizontal position.
        self.x = float(self.rect.x)

        # Movement flags.
        self.moving_right = False
        self.moving_left = False

    def update(self):
        """Move the ship within the window."""
        if self.moving_right:
            self.x += self.settings.ship_speed

        if self.moving_left:
            self.x -= self.settings.ship_speed

        self.x = max(0, min(self.x,
                     self.screen_rect.width - self.rect.width))

        self.rect.x = int(self.x)

    def blitme(self):
        """Display the ship."""
        self.screen.blit(self.image, self.rect)
