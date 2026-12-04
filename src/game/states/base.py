from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from pygame import Surface

try:
    from ...commons import SCREEN_HEIGHT, SCREEN_WIDTH
    from ...engine.gameloop_interface import GameLoopInterface
except ImportError:
    from commons import SCREEN_HEIGHT, SCREEN_WIDTH
    from engine.gameloop_interface import GameLoopInterface

if TYPE_CHECKING:
    from . import GameStateName
    from .managers.states import GameStatesManager

class BaseState(GameLoopInterface, ABC):
    def __init__(self, manager: GameStatesManager, name: GameStateName):
        self.name = name
        self.manager = manager
        self._game_state_surface = Surface((SCREEN_WIDTH, SCREEN_HEIGHT))

    @abstractmethod
    def handle_events(self, event):
        """Traite un Event brut - contrat à implémenter par chaque état"""
        pass

    @abstractmethod
    def handle_inputs(self):
        """Lit les touches de la frame - contrat à implémenter à chaque état"""
        pass

    @abstractmethod
    def update_dt(self, delta: float):
        """Fait avancer l'état d'un pas de temps - contrat a implementer par chaque état"""
        pass

    @abstractmethod
    def render(self):
        """dessine sur la surface de l'état - a implémenter a chaque état"""
        pass

    def get_surface(self) -> Surface:
        return self._game_state_surface
