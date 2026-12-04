try:
    from ..engine.gameloop_interface import GameLoopInterface
    from ..commons import FPS, SCREEN_WIDTH, SCREEN_HEIGHT
    from ..commons import COLOR_BLACK
    from ..commons.exceptions import InitException
    from ..engine.display import Display
    from .states import GameStateName
    from .states.managers.states import GameStatesManager
except ImportError:
    from engine.gameloop_interface import GameLoopInterface
    from commons import FPS, SCREEN_WIDTH, SCREEN_HEIGHT
    from commons import COLOR_BLACK
    from commons.exceptions import InitException
    from engine.display import Display
    from game.states import GameStateName
    from game.states.managers.states import GameStatesManager
from pygame import Surface, Clock, Color
import pygame
from time import time

class Game(GameLoopInterface):
    def __init__(self):
        pygame.init()
        self.__display = Display(self)

        self.__state_manager = GameStatesManager(self)

        self.__clock = Clock()
        self.__running = False
        #équivalence de pygame.time.Clock() pour gérer le temps entre les frames
        self.__previous_time = time()
        self.__current_time = 0


        self.__rects_mur = []
        try:
            self.__state_manager.current_state = GameStateName.PLAY
        except ValueError as e:
            raise InitException(e)
        
        pygame.display.set_caption("Battle City")

        self.__keys_press = set()
        self.__keys_pressed_on_last_frame = set()
        self.__keys_removed_on_last_frame = set()

    @property
    def running(self):
        return self.__running
    
    def __get_delta(self) -> float:
        """ Donne une version beaucoup plus précise du delta que pygame.time.Clock().tick() 
        Le delta avec CLcok est un entier, ce qui est très approximatif. Ici on a un float, plus précis. 
        delta poss_de un garde-fou pour éviter les valeurs aberrantes (ex: si le jeu est mis en pause, le delta peut être énorme). 
        """
        current_time = time()
        delta = min(current_time - self.__previous_time, 0.1)
        self.__previous_time = current_time
        return delta
    
    def run(self):
        self.__running = True

    def stop(self):
        self.__running = False

    def handle_events(self, _event):
        for evenement in pygame.event.get():
            if evenement.type == pygame.QUIT:
                self.stop()
            elif evenement.type == pygame.KEYDOWN:
                self.__keys_press.add(evenement.key)
                self.__keys_pressed_on_last_frame.add(evenement.key)
            elif evenement.type == pygame.KEYUP:
                self.__keys_press.discard(evenement.key)
                self.__keys_removed_on_last_frame.add(evenement.key)
            current_state = self.__state_manager.current_state
            if current_state is not None:
                current_state.handle_events(evenement)

    def handle_inputs(self):
        """Méthode de GameLoopinterface
        Inputs globaux, prioriataires sur ceux de l'état courant : KP_PLUS/KP_MINUS pour changer l'état courant, ESCAPE pour quitter le jeu"""
        if self.is_key_pressed(pygame.K_ESCAPE):
            self.stop()
        current_state = self.__state_manager.current_state
        if current_state is not None:
            current_state.handle_inputs()

    def update_dt(self, delta: float):
        current_state = self.__state_manager.current_state
        if current_state is not None:
            current_state.update_dt(delta)

    def is_key_press(self, key: int) ->bool:
        return key in self.__keys_press

    def is_key_pressed(self, key: int) -> bool:
        return key in self.__keys_press
    
    def render(self):
        self.__display.screen.fill(COLOR_BLACK)
        for rect_mur in self.__rects_mur:
            pygame.draw.rect(self.__display.screen, (150, 75, 0), rect_mur)
        current_state = self.__state_manager.current_state
        if current_state is not None:
            current_state.render()
            self.__display.screen.blit(current_state.get_surface(), (0, 0))
        pygame.display.flip()


    def get_surface(self) -> Surface:
        return pygame.display.get_surface()

    def loop(self):
        self.handle_events(None)
        self.handle_inputs()
        self.__clock.tick(FPS)  # limite à FPS fps
        delta = self.__get_delta()
        self.update_dt(delta)
        self.render()