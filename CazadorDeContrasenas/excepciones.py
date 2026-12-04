
class ErrorJuego(Exception):
    """Excepción base del juego."""
    pass


class LongitudInvalidaError(ErrorJuego):
    """Error cuando la longitud no cumple los requisitos."""
    pass


class DatoNoNumericoError(ErrorJuego):
    """Error cuando el usuario ingresa datos no numéricos."""
    pass


class ContrasenaInvalidaError(ErrorJuego):
    """Error cuando la contraseña no cumple los requisitos."""
    pass
