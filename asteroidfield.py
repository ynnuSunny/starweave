import random
import pygame
from asteroid import Asteroid
from constants import (ASTEROID_KINDS, ASTEROID_MIN_RADIUS, ASTEROID_MAX_RADIUS,
                       ASTEROID_SPAWN_RATE_SECONDS, SCREEN_WIDTH, SCREEN_HEIGHT)


class AsteroidField(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__(*self.containers)
        self.spawn_timer = 0

    def update(self, dt):
        self.spawn_timer += dt
        if self.spawn_timer < ASTEROID_SPAWN_RATE_SECONDS:
            return
        self.spawn_timer -= ASTEROID_SPAWN_RATE_SECONDS
        side = random.randrange(4)
        width, height = SCREEN_WIDTH, SCREEN_HEIGHT
        r = ASTEROID_MAX_RADIUS
        t = random.random()
        x, y = [(-r, t*height), (width+r, t*height), (t*width, -r), (t*width, height+r)][side]
        target = pygame.Vector2(width/2, height/2)
        direction = (target - (x, y)).normalize().rotate(random.uniform(-12, 12))
        rock = Asteroid(x, y, random.randint(1, ASTEROID_KINDS)*ASTEROID_MIN_RADIUS)
        rock.velocity = direction * random.randint(40, 100)
