
from contrasena import Contrasena 
from cofre import FabricaCofres

from excepciones import (
    LongitudInvalidaError,
    DatoNoNumericoError,
    ContrasenaInvalidaError
)


class JuegoCazador:

    def __init__(self):

        self._puntaje = 0
        self._rondas = 0

    @property
    def puntaje(self):
        return self._puntaje

    @property
    def rondas(self):
        return self._rondas

    # Sobrecarga simulada mediante un parámetro opcional
    def actualizar_puntaje(self, puntos, bonificacion=0):

        self._puntaje += puntos + bonificacion

    def mostrar_puntaje(self):

        print("\nPuntaje acumulado:", self._puntaje)

    def jugar_ronda(self):

        try:

            entrada = input(
                "\nIngrese la longitud de la contraseña: "
            )

            try:
                longitud = int(entrada)

            except ValueError as error:
                raise DatoNoNumericoError(
                    "Debe ingresar un número entero."
                ) from error

            contrasena = Contrasena(longitud)

            generada = contrasena.generar()

            print("\nContraseña generada:", generada)

            contrasena.validar()

        except DatoNoNumericoError as error:

            print("\nError:", error)
            return

        except LongitudInvalidaError as error:

            print("\nError:", error)
            return

        except ContrasenaInvalidaError as error:

            print("\n¡Contraseña inválida!")
            print("Motivo:", error)

            cofre = FabricaCofres.obtener_cofre_maldito()

        else:

            print("\n¡Contraseña válida!")

            cofre = FabricaCofres.obtener_cofre_aleatorio()

        finally:

            print("\nProceso de validación finalizado.")

        self._rondas += 1

        self.actualizar_puntaje(cofre.puntos)

        print("\n", cofre.abrir())
        print("Puntos obtenidos:", cofre.puntos)

        self.mostrar_puntaje()

    def iniciar(self):

        print("=" * 45)
        print("          CAZADOR DE CONTRASEÑAS")
        print("=" * 45)

        continuar = "s"

        while continuar == "s":

            self.jugar_ronda()

            continuar = input(
                "\n¿Desea jugar otra ronda? (s/n): "
            ).strip().lower()

            while continuar not in ("s", "n"):

                print("\nOpción inválida.")

                continuar = input(
                    "Ingrese s para continuar o n para salir: "
                ).strip().lower()

        print("\n" + "=" * 45)
        print("              FIN DEL JUEGO")
        print("=" * 45)

        print("Rondas completadas:", self._rondas)
        print("Puntaje final:", self._puntaje)
        print("\n¡Gracias por jugar!")
