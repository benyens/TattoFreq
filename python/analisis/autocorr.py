"""Autocorrelación (fase 2)."""

import numpy as np


def autocorrelacion(x: np.ndarray, max_retardo: int | None = None) -> np.ndarray:
    """Autocorrelación normalizada, con r[0] = 1.

    TODO:
    1. Resta la media.
    2. Para cada retardo tau, suma x[n] * x[n + tau].
    3. Divide todo por el valor en tau = 0.
    Después compara la velocidad con una versión vía FFT.
    """
    raise NotImplementedError("TODO: autocorrelacion")


def elegir_retardo(r: np.ndarray) -> int:
    """Retardo para el espacio de fase: el primer cruce por cero de r.

    TODO: recorre r desde tau = 1 y devuelve el primer índice donde cambia de signo.
    """
    raise NotImplementedError("TODO: elegir_retardo")
