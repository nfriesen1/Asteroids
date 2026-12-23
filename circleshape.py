from __future__ import annotations

from typing import Any

import pygame

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.AbstractGroup[Any], ...]

    def __init__(self, x: float, y: float, radius: float) -> None:
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.position: pygame.Vector2 = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, _screen: pygame.Surface) -> None:
        # must override
        del _screen

    def update(self, _dt: float) -> None:
        # must override
        del _dt

    def collides_with(self, other: "CircleShape"):
        return self.position.distance_to(other.position) <= (self.radius + other.radius)