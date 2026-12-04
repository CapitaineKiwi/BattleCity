from __future__ import annotations
from typing import TYPE_CHECKING

try:
    from ....commons import singleton
except ImportError:
    from commons import singleton

from .. import GameStateName
from ..base import BaseState
from ..play.play import PlayState

if TYPE_CHECKING:
    from ...game import Game

@singleton
class GameStatesManager:
    """Possède, instancie et fait transiter tous les états du jeu"""

    def __init__(self,game:Game):
        """Args:
            game (Game): le jeu qui possède le GameStatesManager
        """
        self.game = game
        self.__states = {
            GameStateName.PLAY: PlayState(self)
        }
        
        self.__last_state: BaseState | None = None
        self.__current_state: BaseState | None = None

    @property
    def play(self) -> PlayState:
        return self.__states[GameStateName.PLAY]
    
    @property
    def current_state(self) -> BaseState | None:
        return self.__current_state

    @property
    def last_state(self) -> BaseState | None:
        return self.__last_state

    @current_state.setter
    def current_state(self, state_name: GameStateName):
        if not isinstance(state_name, GameStateName):
            raise ValueError(f"state_name doit être une instance de GameStateName, pas {type(state_name)}")
        if state_name not in self.__states:
            raise ValueError(f"L'état {state_name} n'est pas enregistré dans le GameStatesManager")
        self.__last_state = self.__current_state
        self.__current_state = self.__states[state_name]

        
    def is_current_state(self, name: GameStateName) -> bool:
        """Vérifie si l'état courant est celui passé en paramètre"""
        if self.__current_state is None:
            return False
        return self.__current_state.name == name

    def is_last_state(self, name: GameStateName) -> bool:
        """Vérifie si l'état précédent est celui passé en paramètre"""
        if self.__last_state is None:
            return False
        return self.__last_state.name == name