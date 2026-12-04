from __future__ import annotations
from pathlib import Path
from typing import TYPE_CHECKING

import pygame

try:
    from ....commons import SCREEN_HEIGHT, SCREEN_WIDTH
except ImportError:
    from commons import SCREEN_HEIGHT, SCREEN_WIDTH

from .. import GameStateName
from ..base import BaseState

if TYPE_CHECKING:
    from ..managers.states import GameStatesManager

class PlayState(BaseState):
    def __init__(self, manager: GameStatesManager):
        super().__init__(manager, GameStateName.PLAY)

        project_root = Path(__file__).resolve().parents[4]
        tank_root = project_root / "assets" / "images" / "animations" / "tanks" / "gold" / "type_0"
        self.__images_tank = {}
        self.__directions_tank = {
            pygame.K_DOWN: ("down", pygame.Vector2(0, 1)),
            pygame.K_UP: ("up", pygame.Vector2(0, -1)),
            pygame.K_LEFT: ("left", pygame.Vector2(-1, 0)),
            pygame.K_RIGHT: ("right", pygame.Vector2(1, 0)),
        }
        for key, (folder, _) in self.__directions_tank.items():
            tank_path = tank_root / folder / "0.gif"
            image = pygame.image.load(str(tank_path)).convert_alpha()
            image.set_colorkey(pygame.Color(255, 0, 255))
            self.__images_tank[key] = image

        self.__tank_direction = pygame.K_DOWN
        self.__image_tank = self.__images_tank[self.__tank_direction]
        self.__rect_tank = self.__image_tank.get_rect()
        self.__rect_tank.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        self.__position_tank = pygame.Vector2(self.__rect_tank.topleft)
        self.__direction = pygame.Vector2()

    def handle_events(self, event):
        pass

    def handle_inputs(self):
        game = self.manager.game
        self.__direction.update(0, 0)
        for key, (_, direction) in self.__directions_tank.items():
            if game.is_key_pressed(key):
                self.__direction.update(direction)
                self.__set_tank_direction(key)
                break

    def __set_tank_direction(self, direction: int):
        if direction == self.__tank_direction:
            return
        center = self.__rect_tank.center
        self.__tank_direction = direction
        self.__image_tank = self.__images_tank[direction]
        self.__rect_tank = self.__image_tank.get_rect(center=center)
        self.__position_tank.update(self.__rect_tank.topleft)

    def update_dt(self, delta: float):
        self.__position_tank += self.__direction * 120 * delta
        self.__rect_tank.topleft = round(self.__position_tank.x), round(self.__position_tank.y)

    def render(self):
        self._game_state_surface.fill((0, 0, 0))
        self._game_state_surface.blit(self.__image_tank, self.__rect_tank)