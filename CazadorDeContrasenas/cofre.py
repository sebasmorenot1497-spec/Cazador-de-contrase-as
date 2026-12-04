
from abc import ABC, abstractmethod
import secrets


class Cofre(ABC):

    def __init__(self, puntos):

        self._puntos = puntos

    @property
    def puntos(self):
        return self._puntos

    @abstractmethod
    def abrir(self):
        pass


class CofreComun(Cofre):

    def __init__(self):
        super().__init__(10)

    def abrir(self):
        return "¡Has encontrado un cofre común!"


class CofreRaro(Cofre):

    def __init__(self):
        super().__init__(25)

    def abrir(self):
        return "¡Has encontrado un cofre raro!"


class CofreLegendario(Cofre):

    def __init__(self):
        super().__init__(50)

    def abrir(self):
        return "¡Has encontrado un cofre legendario!"


class CofreMaldito(Cofre):

    def __init__(self):
        super().__init__(-20)

    def abrir(self):
        return "¡Cofre maldito! Has perdido 20 puntos."


class FabricaCofres:

    @staticmethod
    def obtener_cofre_aleatorio():

        cofres = [
            CofreComun,
            CofreRaro,
            CofreLegendario
        ]

        tipo_cofre = secrets.choice(cofres)

        return tipo_cofre()

    @staticmethod
    def obtener_cofre_maldito():

        return CofreMaldito()
