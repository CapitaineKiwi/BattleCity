try:
    from .game.game import Game
except ImportError:
    from game.game import Game

def main():
    game = Game()
    game.run()

    while game.running:
        game.loop()


if __name__ == "__main__":
    main()