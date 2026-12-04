from pygame import Color


FPS = 60


TILE_SIZE = 16
MID_TILE_SIZE = TILE_SIZE // 2

# Ecran NES (256x224), soit 16x14 tuiles de 16px
SCREEN_WIDTH = TILE_SIZE * 16
SCREEN_HEIGHT = TILE_SIZE * 14

# Couleurs

COLOR_BLACK =  Color(0, 0, 0)
COLOR_ALPHA = Color(255, 0, 255)
def singleton(cls):
    """Décorateur : garantit qu'une classe n'a qu'une seule instance."""
    """A reserver aux objets qui vivent toute la partie (Game, Display, etc.)"""
    instances = {}

    def get_instance(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]

    return get_instance