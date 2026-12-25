from weave import Weave
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from logger import log_event
from player import Player
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, ASTEROID_MIN_RADIUS
from logger import log_state


def main():
    pygame.init()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Starweave")
    weave = Weave()
    result = None
    clock = pygame.time.Clock()
    dt = 0.0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = (updatable,)
    AsteroidField()
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return
                if result and event.key == pygame.K_r:
                    return True
                player.keys.add(event.key)
            elif event.type == pygame.KEYUP:
                player.keys.discard(event.key)
            elif event.type == pygame.WINDOWFOCUSLOST:
                player.keys.clear()
        if result:
            clock.tick(30)
            continue
        updatable.update(dt)
        for rock in asteroids:
            if rock.collides_with(player):
                log_event("player_hit")
                result = "Signal lost"
                break
            for pulse in shots:
                if rock.collides_with(pulse):
                    log_event("asteroid_shot")
                    pulse.kill()
                    if rock.radius <= ASTEROID_MIN_RADIUS:
                        weave.light.append(rock.position.copy())
                    rock.split()
                    break
        if not result and weave.collect(player.position):
            result = "Constellation complete"
        weave.draw(screen)
        for obj in drawable:
            obj.draw(screen)
        if result:
            banner = pygame.font.Font(None, 48).render(result + "    /    R to replay", True, "#ffdc74", "#091329")
            screen.blit(banner, banner.get_rect(center=screen.get_rect().center))
        pygame.display.flip()
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    while main():
        pass
    pygame.quit()
