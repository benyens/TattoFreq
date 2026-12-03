"""Onsets y tempo (fase 3).

Paper: Bello et al. (2005), https://doi.org/10.1109/TSA.2005.851998
"""

import numpy as np


def flujo_espectral(S: np.ndarray, gamma: float = 100.0) -> np.ndarray:
    """Curva de novedad a partir de una magnitud S (bins x frames): un valor por frame.

    TODO:
    1. Comprime la magnitud: log(1 + gamma * S).
    2. Resta a cada frame el anterior.
    3. Quédate solo con las diferencias positivas y súmalas sobre las frecuencias.
    """
    raise NotImplementedError("TODO: flujo_espectral")


def elegir_picos(novedad: np.ndarray, ventana: int = 8, delta: float = 0.1) -> np.ndarray:
    """Índices de los frames donde hay un onset.

    TODO: un frame es pico si es máximo local y supera la media móvil local más delta.
    """
    raise NotImplementedError("TODO: elegir_picos")


def tempo(novedad: np.ndarray, sr: int, hop: int, bpm_min: float = 60.0, bpm_max: float = 200.0) -> float:
    """Tempo en BPM.

    TODO:
    1. Autocorrelación de la curva de novedad (reutiliza autocorr.py).
    2. Pasa cada retardo en frames a BPM: 60 * sr / (hop * retardo).
    3. Devuelve el BPM del pico más alto dentro de [bpm_min, bpm_max].
    """
    raise NotImplementedError("TODO: tempo")
