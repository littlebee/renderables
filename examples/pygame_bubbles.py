"""PyGame bubble animation using renderables.

Run:
    python examples/pygame_bubbles.py
"""

from __future__ import annotations

import random
import time
from dataclasses import dataclass

import pygame

from renderables import Renderables


SCREEN_WIDTH = 720
SCREEN_HEIGHT = SCREEN_WIDTH * 9 // 16
BACKGROUND_COLOR = (0, 0, 0)

MIN_DIAMETER = 30
MAX_DIAMETER = 150


@dataclass
class Bubble:
    """A single bubble renderable."""

    surface: pygame.Surface
    width: int
    height: int
    rng: random.Random

    def __post_init__(self) -> None:
        self.diameter = self.rng.randint(MIN_DIAMETER, MAX_DIAMETER)
        self.radius = self.diameter // 2
        self.x = self.rng.uniform(self.radius, self.width - self.radius)
        self.y = self.height + self.rng.uniform(0, self.radius * 2)
        self.start_y = self.y
        self.end_y = -float(self.radius)

        self.color = (
            self.rng.randint(0, 70),
            self.rng.randint(60, 170),
            self.rng.randint(160, 255),
        )

        size_ratio = (self.diameter - MIN_DIAMETER) / (MAX_DIAMETER - MIN_DIAMETER)
        max_speed = 180.0
        min_speed = 45.0
        baseline_speed = max_speed - size_ratio * (max_speed - min_speed)
        self.vertical_speed = baseline_speed * self.rng.uniform(0.85, 1.15)
        self.horizontal_drift = self.rng.uniform(-20.0, 20.0)

        self.sprite = pygame.Surface((self.diameter, self.diameter), pygame.SRCALPHA)
        pygame.draw.circle(
            self.sprite, (*self.color, 255), (self.radius, self.radius), self.radius
        )

        self.last_t: float | None = None

    def render(self, t: float) -> bool:
        dt = 0.0 if self.last_t is None else max(0.0, t - self.last_t)
        self.last_t = t

        self.y -= self.vertical_speed * dt
        self.x += self.horizontal_drift * dt

        if self.x < self.radius:
            self.x = float(self.radius)
            self.horizontal_drift *= -1
        elif self.x > self.width - self.radius:
            self.x = float(self.width - self.radius)
            self.horizontal_drift *= -1

        travel = self.start_y - self.end_y
        progress = 0.0 if travel <= 0 else (self.start_y - self.y) / travel
        clamped_progress = min(1.0, max(0.0, progress))
        alpha = int(255 * (1.0 - clamped_progress))

        if alpha <= 0:
            return False

        self.sprite.set_alpha(alpha)
        self.surface.blit(self.sprite, (int(self.x - self.radius), int(self.y - self.radius)))
        return self.y + self.radius > 0


class BubbleScene:
    """Renderable scene that continuously spawns and renders bubbles."""

    def __init__(self, surface: pygame.Surface, width: int, height: int) -> None:
        self.surface = surface
        self.width = width
        self.height = height
        self.rng = random.Random()
        self.bubbles = Renderables()
        self.next_spawn_at = time.time()

    def render(self, t: float) -> bool:
        self.surface.fill(BACKGROUND_COLOR)

        while t >= self.next_spawn_at:
            self.bubbles.append(Bubble(self.surface, self.width, self.height, self.rng))
            self.next_spawn_at = t + self.rng.uniform(0.03, 0.16)

        self.bubbles.render(t)
        return True


def main() -> None:
    pygame.init()
    pygame.display.set_caption("Renderables + PyGame: Bubbles")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    scene = Renderables()
    scene.append(BubbleScene(screen, SCREEN_WIDTH, SCREEN_HEIGHT))

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        scene.render(time.time())
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
