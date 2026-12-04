"""Exceptions du projet, regroupées par des sous-système"""

class InitException(Exception):
    def __init__(self,message):
        super().__init__(message)