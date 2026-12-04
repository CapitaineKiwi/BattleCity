from configparser import ConfigParser
from pathlib import Path

from src.commons import singleton


@singleton
class Configuration:
    """Configuration persistante du jeu, stockée dans ./config.ini"""

    def __init__(self):
        self.__parser = ConfigParser()
        self.__file_path = Path("./config.ini")
        self.__read_config_file()


    def __read_config_file(self):
        if not self.__file_path.exists():
            self.__parser[OPTIONS] = OPTIONS_DEFAULT
            # self.restore_default_controls()
            self.__write_config_file()

        self.__parser.read(self.__file_path)

