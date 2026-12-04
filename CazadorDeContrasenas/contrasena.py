
import string
import secrets

from excepciones import (
    LongitudInvalidaError,
    ContrasenaInvalidaError
)


class Contrasena:

    MAYUSCULAS = string.ascii_uppercase
    MINUSCULAS = string.ascii_lowercase
    NUMEROS = string.digits
    ESPECIALES = "¿¡?=)(/¨*+-%&$#!."

    CARACTERES = (
        MAYUSCULAS + MINUSCULAS + NUMEROS + ESPECIALES
    )

    def __init__(self, longitud):

        self._longitud = longitud
        self._contrasena = ""

    @property
    def longitud(self):
        return self._longitud

    @property
    def contrasena(self):
        return self._contrasena

    def validar_longitud(self):

        if isinstance(self._longitud, bool) or not isinstance(
            self._longitud, int
        ):
            raise LongitudInvalidaError(
                "La longitud debe ser un número entero."
            )

        if self._longitud < 8:
            raise LongitudInvalidaError(
                "La longitud mínima es de 8 caracteres."
            )

        if self._longitud > len(self.CARACTERES):
            raise LongitudInvalidaError(
                "La longitud supera la cantidad de caracteres disponibles."
            )

    def generar(self):

        self.validar_longitud()

        generador = secrets.SystemRandom()

        caracteres = generador.sample(
            self.CARACTERES,
            self._longitud
        )

        generador.shuffle(caracteres)

        self._contrasena = "".join(caracteres)

        return self._contrasena

    def validar(self):

        if len(self._contrasena) != self._longitud:
            raise ContrasenaInvalidaError(
                "La longitud de la contraseña es incorrecta."
            )

        if not any(
            c in self.MAYUSCULAS for c in self._contrasena
        ):
            raise ContrasenaInvalidaError(
                "Falta una letra mayúscula."
            )

        if not any(
            c in self.MINUSCULAS for c in self._contrasena
        ):
            raise ContrasenaInvalidaError(
                "Falta una letra minúscula."
            )

        if not any(
            c in self.NUMEROS for c in self._contrasena
        ):
            raise ContrasenaInvalidaError(
                "Falta un número."
            )

        if not any(
            c in self.ESPECIALES for c in self._contrasena
        ):
            raise ContrasenaInvalidaError(
                "Falta un carácter especial."
            )

        if len(set(self._contrasena)) != len(self._contrasena):
            raise ContrasenaInvalidaError(
                "La contraseña contiene caracteres repetidos."
            )

        return True
