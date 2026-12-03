"""Filtros simples (fase 0)."""

import numpy as np


def media_movil(x: np.ndarray, n: int) -> np.ndarray:
    """Promedia cada muestra con sus vecinas: el filtro pasa bajos más simple.

    Devuelve un arreglo del mismo largo que x.

    TODO:
    1. Arma un kernel de n valores iguales a 1/n.
    2. Convoluciona x con el kernel, eligiendo el modo que mantiene el largo.
    """
    raise NotImplementedError("TODO: media_movil")
