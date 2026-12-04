from enum import Enum

class GameStateName(Enum):
    """Les noms des états de jeu, clés du GameStatesManager
    Un état de jeu est un singleton qui possède sa propre surface, et qui est responsable de gérer ses propres entités, inputs, etc.
    """
    TITLE = "title"
    PLAY = "play"
    CONSTRUCTION = "construction"
    OPTIONS = "options"
    LEVEL_TRANSITION = "level_transition"
    BODY_COUNT = "body_count"
    GAME_OVER = "game_over"