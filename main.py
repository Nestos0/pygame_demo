from typing import override
import pygame
from scripts.pybabilion import PyBabilon, HeroShip, HeroShipFrames, SpriteSheet
from scripts.pybabilion.instance import Entity, EntityManager

class Game(PyBabilon):
    heroship_em: EntityManager[HeroShip]
    key_map: dict[int, str]
    entity: Entity
    player: Entity

    def __init__(self) -> None:
        super().__init__(1200, 800, "Space Invasion")
        sheet = SpriteSheet("./assets/img/ships-sheet.png", "./assets/img/ships-hero.json", 0)

        ship_frames = HeroShipFrames(sheet.get_frames())
        ship = HeroShip(self.screen, ship_frames)
        all_ships = [ship]

        self.player = ship

        self.heroship_em = EntityManager(self.screen, all_ships)

        self.key_map = {
            pygame.K_UP: "moving_up",
            pygame.K_DOWN: "moving_down",
            pygame.K_LEFT: "moving_left",
            pygame.K_RIGHT: "moving_right",
        }

    @override
    def handle_events(self, event: pygame.event.Event) -> None:
        if event.type == pygame.KEYDOWN:
            key_code = event.key  # pyright: ignore[reportAny]
            if key_code in self.key_map:
                setattr(self.player, self.key_map[key_code], True)
        elif event.type == pygame.KEYUP:
            key_code = event.key  # pyright: ignore[reportAny]
            if key_code in self.key_map:
                setattr(self.player, self.key_map[key_code], False)

    @override
    def update(self, dt: float = 0.016) -> None:
        self.screen.fill((30, 30, 30))
        self.player.update(delta_time=dt)
        self.heroship_em.draw()

if __name__ == "__main__":
    Game().run()
