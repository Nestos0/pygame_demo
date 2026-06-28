import pygame
import sys

class PyBabilon:
    screen: pygame.Surface
    clock: pygame.time.Clock
    running: bool

    def __init__(self, width: int =1200, height: int =800, title: str ="PyBabilon Game", fps: int =60):
        pygame.init()
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption(title)
        self.clock = pygame.time.Clock()
        self.running = False
        self.fps = fps

    def handle_events(self, event: pygame.event.Event):
        pass

    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            self.handle_events(event)

    def run(self):
        self.running = True
        while self.running:
            self._handle_events()
            dt = self.clock.tick(self.fps) / 1000.0
            self.update(dt)
            pygame.display.flip()
        self.exit()

    def update(self, dt: float):
        pass

    def exit(self):
        pygame.quit()
        sys.exit()
