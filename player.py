from shot import Shot
from constants import PLAYER_SHOOT_SPEED, PLAYER_SHOOT_COOLDOWN_SECONDS, SCREEN_WIDTH, SCREEN_HEIGHT
import pygame
from circleshape import CircleShape
from constants import PLAYER_RADIUS, PLAYER_SPEED, PLAYER_TURN_SPEED, LINE_WIDTH


class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0.0
        self.keys = set()
        self.shoot_timer = 0

    def forward(self):
        return pygame.Vector2(0, 1).rotate(self.rotation)

    def triangle(self):
        nose = self.forward() * self.radius
        wing = nose.rotate(90) / 1.5
        return [self.position + nose, self.position - nose + wing,
                self.position - nose - wing]

    def draw(self, screen):
        tail = self.position - self.forward() * 22
        for side in (-1, 1):
            wing = self.forward().rotate(90) * side
            pygame.draw.lines(screen, "#55ebd2", False, [tail + wing*9, self.position + wing*21, self.position + self.forward()*7 + wing*10], 3)
        pygame.draw.polygon(screen, 'white', self.triangle(), LINE_WIDTH)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt):
        self.position += self.forward() * PLAYER_SPEED * dt

    def update(self, dt):
        self.rotate(dt * ((pygame.K_d in self.keys) - (pygame.K_a in self.keys)))
        self.move(dt * ((pygame.K_w in self.keys) - (pygame.K_s in self.keys)))
        self.position.x %= SCREEN_WIDTH
        self.position.y %= SCREEN_HEIGHT
        self.shoot_timer -= dt
        if pygame.K_SPACE in self.keys:
            self.shoot()

    def shoot(self):
        if self.shoot_timer > 0:
            return
        self.shoot_timer = PLAYER_SHOOT_COOLDOWN_SECONDS
        pulse = Shot(*self.position)
        pulse.velocity = self.forward() * PLAYER_SHOOT_SPEED
