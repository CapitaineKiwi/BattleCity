"""Contrat commun des objets utilisant une boucle de jeu."""
from abc import ABC, abstractmethod
from pygame import Event


class GameLoopInterface(ABC):
    @abstractmethod
    def handle_events(self, event: Event):
        pass

    @abstractmethod
    def handle_inputs(self):
        pass

    @abstractmethod
    def update_dt(self, delta: float):
        pass

    @abstractmethod
    def render(self):
        pass

    @abstractmethod
    def get_surface(self):
        pass
    