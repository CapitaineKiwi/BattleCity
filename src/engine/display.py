from __future__ import annotations
from typing import TYPE_CHECKING

import pygame

try:
    from ..commons import SCREEN_HEIGHT, SCREEN_WIDTH, singleton
except ImportError:
    from commons import SCREEN_HEIGHT, SCREEN_WIDTH, singleton

if TYPE_CHECKING:
    try:
        from ..game.game import Game
    except ImportError:
        from game.game import Game

@singleton
class Display:
    """Possede la fenetre du jeu et le facteur d'écehlle entre lej eu et l'écran
    le jeu rend toujours en 256x224, mais l'écran peut être plus grand, donc on scale le rendu du jeu pour l'adapter à l'écran
    """
    def __init__(self, game: Game):
        self._game = game
        self.__screen = None
        self.__scale = 1
        self.__monitor_info = pygame.display.get_desktop_sizes()
        self.__monitor_width, self.__monitor_height = self.__monitor_info[0]

        self.resize_screen()

    @property
    def screen(self):
        return self.__screen
    @property
    def scale(self):
        return self.__scale

    def resize_screen(self):
        self.__screen = pygame.display.set_mode((SCREEN_WIDTH * self.__scale, SCREEN_HEIGHT * self.__scale))
        