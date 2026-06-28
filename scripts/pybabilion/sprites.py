import json
import pygame
from typing import TypedDict, cast

class RectDict(TypedDict):
    x: int
    y: int
    w: int
    h: int

class SizeDict(TypedDict):
    w: int
    h: int

class FrameData(TypedDict):
    id: int
    anims: dict[str, list[RectDict]]
    rotated: bool
    trimmed: bool
    duration: int

class DefaultData(TypedDict):
    w: int
    h: int
    rotated: bool
    trimmed: bool
    duration: int

class SpriteSheetJson(TypedDict):
    defaults: dict[str, object]
    entities: list[FrameData]

class SpriteSheet:
    surface: pygame.Surface
    _current_index: int
    _default: DefaultData
    _id: int
    _frames: dict[str ,list[pygame.Surface]]

    def __init__(self, sheet_path: str, json_path: str, id: int) -> None:
        with open(json_path) as f:
            data: SpriteSheetJson = cast(SpriteSheetJson, json.load(f))
        self.surface = pygame.image.load(sheet_path).convert_alpha()
        self._frames = {}
        self._default = cast(DefaultData ,{})
        self._id = id
        self._current_index = 0

        self._parse_default(data)
        self._parse(data)

    def _parse_default(self, json: SpriteSheetJson) -> None:
        for k, v in json["defaults"].items():
            self._default[k] = v

    def _parse(self, data: SpriteSheetJson,) -> None:
        for frame_data in data["entities"]:
            if frame_data["id"] == self._id:
                anims = frame_data.get("anims", {})

                for part, frames in anims.items():
                    for sequence in range(len(frames)):
                        rect = self._get_frame_rect(frames, sequence)

                        self._frames.setdefault(part, []).append(self.surface.subsurface(rect))


    def get_frame(self, part: str, sequence: int) -> pygame.Surface:
        return self._frames[part][sequence]

    def get_frames(self) -> dict[str, list[pygame.Surface]]:
        return self._frames

    def _get_frame_rect(self, frame_data: list[RectDict], sequence: int) -> pygame.Rect:
        frame = frame_data[sequence]

        return pygame.Rect(
            frame.get("x", 0),
            frame.get("y", 0),
            frame.get("w", self._default.get("w", 0)),
            frame.get("h", self._default.get("h", 0)),
        )

