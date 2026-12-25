import pygame


class CircleShape(pygame.sprite.Sprite):
    containers = ()

    def __init__(self, x, y, radius):
        super().__init__(*self.containers)
        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2()
        self.radius = radius

    def draw(self, screen):
        raise NotImplementedError

    def update(self, dt):
        self.position += self.velocity * dt

    def collides_with(self, other):
        return self.position.distance_to(other.position) <= self.radius + other.radius
