"""Frecuencia fundamental con YIN (fase 3).

Paper: de Cheveigné y Kawahara (2002), https://doi.org/10.1121/1.1458024
"""

import numpy as np


def yin_frame(frame: np.ndarray, sr: int, fmin: float, fmax: float, umbral: float = 0.1) -> float:
    """f0 en Hz de un frame, o np.nan si no hay una periodicidad clara.

    TODO:
    1. Diferencia: d(tau) = suma de (x[j] - x[j + tau])^2, para tau entre 0 y sr / fmin.
    2. Normaliza: d'(0) = 1 y d'(tau) = d(tau) / promedio de d(1) ... d(tau).
    3. Busca el primer tau >= sr / fmax donde d' baja de `umbral` y es mínimo local.
    4. Afina tau con interpolación parabólica entre tau - 1, tau y tau + 1.
    5. Devuelve sr / tau.
    """
    raise NotImplementedError("TODO: yin_frame")


def yin(x: np.ndarray, sr: int, frame: int, hop: int, fmin: float = 65.0, fmax: float = 1000.0) -> np.ndarray:
    """Aplica yin_frame a cada frame de x. Compárala con librosa.yin."""
    raise NotImplementedError("TODO: yin")
