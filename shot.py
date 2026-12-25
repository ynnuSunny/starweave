import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, SHOT_RADIUS
from circleshape import CircleShape


class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)

    def update(self, dt):
        super().update(dt)
        if not pygame.Rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT).collidepoint(self.position):
            self.kill()

    def draw(self, screen):
        pygame.draw.line(screen, '#49cdb9', self.position, self.position-self.velocity*0.04, 3)
        pygame.draw.circle(screen, '#fff0ac', self.position, self.radius)
