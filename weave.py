"""Collect starlight to draw a new constellation each round."""
import random
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT


class Weave:
    def __init__(self):
        rng = random.Random(72)
        self.sky = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.sky.fill('#091329')
        for _ in range(460):
            x, y = rng.randrange(SCREEN_WIDTH), rng.randrange(SCREEN_HEIGHT)
            pygame.draw.circle(self.sky, rng.choice(['#537599', '#38506e', '#93b4de']), (x, y), rng.choice([1, 1, 1, 2]))
        self.nodes = []
        self.light = []
        self.font = pygame.font.Font(None, 26)

    def collect(self, position):
        for point in self.light.copy():
            if point.distance_to(position) < 38:
                self.nodes.append(point)
                self.light.remove(point)
                if len(self.nodes) == 5:
                    return True
        return False

    def draw(self, screen):
        screen.blit(self.sky, (0, 0))
        if len(self.nodes) > 1:
            pygame.draw.lines(screen, '#73e8cd', len(self.nodes) == 5, self.nodes, 2)
        for point in self.nodes:
            pygame.draw.circle(screen, '#73e8cd', point, 6)
        for point in self.light:
            pygame.draw.circle(screen, '#614c38', point, 15)
            pygame.draw.circle(screen, '#ffdc74', point, 15, 1)
            tips = [point + pygame.Vector2(0, 12 if i % 2 == 0 else 4).rotate(i * 45) for i in range(8)]
            pygame.draw.polygon(screen, '#ffdc74', tips)
        label = f"STARWEAVE     /     {len(self.nodes)} OF 5     /     Gather golden stars"
        screen.blit(self.font.render(label, True, '#ffdc74'), (26, 22))
        screen.blit(self.font.render("A D  turn     W S  thrust     SPACE  fire     ESC  exit", True, '#b8cde4'), (26, SCREEN_HEIGHT-38))
