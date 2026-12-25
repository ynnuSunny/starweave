import random
import pygame
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH, SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_event


class Asteroid(CircleShape):
    def draw(self, screen):
        p = self.position
        pygame.draw.circle(screen, '#302445', p, self.radius)
        pygame.draw.circle(screen, '#ef9298', p, self.radius, LINE_WIDTH)
        cut = [p + pygame.Vector2(0, self.radius * 0.81).rotate(a)
               for a in range(0, 360, 60)]
        pygame.draw.polygon(screen, '#a35f86', cut, 1)
        pygame.draw.lines(screen, '#ef9298', False, [cut[1], cut[3], cut[5]], 1)

    def update(self, dt):
        super().update(dt)
        if not pygame.Rect(-100, -100, SCREEN_WIDTH + 200, SCREEN_HEIGHT + 200).collidepoint(self.position):
            self.kill()

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        for turn in (angle, -angle):
            child = Asteroid(*self.position, self.radius - ASTEROID_MIN_RADIUS)
            child.velocity = self.velocity.rotate(turn) * 1.2
