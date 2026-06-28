import pygame
from pygame import Vector2
import math
from math import degrees, atan2
from typing import override, TypeVar, Generic

class Entity(pygame.sprite.Sprite):
    image: pygame.Surface
    rect: pygame.Rect

    def __init__(self):
        super().__init__()

    def update(self, *args: float, **kwargs: float) -> None:
        pass

T = TypeVar('T', bound=Entity)

class EntityManager(Generic[T]):
    _current_index: int

    def __init__(self, screen: pygame.Surface, entity_collection: list[T]):
        self.screen = screen
        self.e: list[T] = entity_collection
        self._current_index = 0

    def draw(self):
        for entity in self.e:
            _ = self.screen.blit(entity.image, entity.rect)

    def get_entity(self) -> T:
        if self._current_index < len(self.e):
            self._current_index += 1
        else:
            self._current_index = 1
        return self.e[self._current_index - 1]



class HeroShipFrames:
    main: pygame.Surface
    left: pygame.Surface
    right: pygame.Surface

    def __init__(self, frames: dict[str, list[pygame.Surface]]) -> None:
        self.main = frames["main"][0]
        self.left = frames["left"][0]
        self.right = frames["right"][0]


class HeroShip(Entity):
    screen: pygame.Surface
    image: pygame.Surface

    ship_frames: HeroShipFrames
    original_main: pygame.Surface
    original_left: pygame.Surface
    original_right: pygame.Surface

    rect: pygame.Rect
    screen_rect: pygame.Rect

    current_angle: float
    vel_angle: float

    speed: Vector2
    mass: float
    thrust: int

    moving_up: bool
    moving_down: bool
    moving_left: bool
    moving_right: bool

    def __init__(
        self,
        screen: pygame.Surface,
        ship_frames: HeroShipFrames,
    ) -> None:
        super().__init__()

        self.screen = screen
        self.ship_frames = ship_frames

        vec2 = (36, 36)
        self.original_main = pygame.transform.scale(ship_frames.main, vec2)
        self.original_left = pygame.transform.scale(ship_frames.left, vec2)
        self.original_right = pygame.transform.scale(ship_frames.right, vec2)
        self.image = self.original_main.copy()

        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()
        self.rect.centerx = self.screen_rect.centerx
        self.rect.centery = self.screen_rect.centery

        self.moving_up = False
        self.moving_down = False
        self.moving_left = False
        self.moving_right = False
        self.speed = Vector2(x=0.0, y=0.0)
        self.current_angle = 0.0
        self.vel_angle = 0.0

        self.mass = 5.0
        self.thrust = 50

    def get_image(self) -> pygame.Surface:
        return self.image

    def blitme(self) -> None:
        _ = self.screen.blit(self.image, self.rect)

    @override
    def update(self, *args: float, **kwargs: float) -> None:
        delta_time: float = args[0] if args else kwargs.get("delta_time", 0.016)

        move = Vector2(x=0.0, y=0.0)

        if self.moving_up and self.rect.top > 0:
            move.y = -1.0
        if self.moving_down and self.rect.bottom < self.screen_rect.bottom:
            move.y = 1.0
        if self.moving_left and self.rect.left > 0:
            move.x = -1.0
        if self.moving_right and self.rect.right < self.screen_rect.right:
            move.x = 1.0

        lenth = math.hypot(move.x, move.y)
        if lenth > 1.0:
            move.x /= lenth
            move.y /= lenth

        if move.x != 0.0 or move.y != 0.0:
            angle_rad = atan2(move.y, move.x)
            self.vel_angle = -degrees(angle_rad) - 90.0

            angle_diff = (self.vel_angle - self.current_angle + 180.0) % 360.0 - 180.0
            rotate_speed = 0.15

            if abs(angle_diff) < 0.1:
                self.current_angle = self.vel_angle
            else:
                self.current_angle += angle_diff * rotate_speed

            self.image = pygame.transform.rotate(self.original_main, self.current_angle)
            old_center = self.rect.center
            self.rect = self.image.get_rect(center=old_center)

        accleration = self.thrust / self.mass

        self.speed.x += delta_time * accleration * move.x
        self.speed.y += delta_time * accleration * move.y

        drag = 0.008
        self.speed.x *= 1.0 - drag
        self.speed.y *= 1.0 - drag

        if move.x == 0.0 and move.y == 0.0:
            self.image = pygame.transform.rotate(self.original_main, self.current_angle)
            old_center_idle = self.rect.center
            self.rect = self.image.get_rect(center=old_center_idle)

        self.rect.x += int(self.speed.x)
        self.rect.y += int(self.speed.y)
