"""Cuantización (fase 0)."""

import numpy as np


def cuantizar(x: np.ndarray, bits: int) -> np.ndarray:
    """Cuantiza x (valores entre -1 y 1) a `bits` bits y lo devuelve entre -1 y 1.

    TODO:
    1. Calcula cuántos niveles quedan a cada lado del cero con `bits`.
    2. Escala x a ese rango, redondea al entero más cercano y vuelve a escalar.
    3. Decide qué pasa con los valores que caen justo en -1 y en 1.
    """
    raise NotImplementedError("TODO: cuantizar")


def escalon(bits: int) -> float:
    """Tamaño de un escalón de cuantización con `bits` bits.

    TODO: tiene que ser coherente con cómo escalaste en cuantizar.
    """
    raise NotImplementedError("TODO: escalon")
