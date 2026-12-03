
class Settings:
    """Store the game's settings."""

    def __init__(self):
        # Screen settings
        self.screen_width = 640
        self.screen_height = 480
        self.bg_color = (100, 100, 250)

        # Ship settings
        self.ship_speed = 1.5

        # Bullet settings
        self.bullet_speed = 2.0
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 3