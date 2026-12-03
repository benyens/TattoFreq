"""Croma: energía por clase de altura (fase 3)."""

import numpy as np

CLASES = ["Do", "Do#", "Re", "Re#", "Mi", "Fa", "Fa#", "Sol", "Sol#", "La", "La#", "Si"]


def croma(S: np.ndarray, sr: int, n_fft: int) -> np.ndarray:
    """Croma de 12 x n_frames a partir de una magnitud de STFT S (bins x frames).

    TODO:
    1. Calcula la frecuencia de cada bin y salta el bin 0 (0 Hz).
    2. Nota MIDI p = 69 + 12 * log2(f / 440); clase = round(p) mod 12, con 0 = Do.
    3. Suma la energía (S al cuadrado) de los bins de cada clase.
    4. Normaliza cada frame para que su máximo sea 1.
    Prueba: 440 Hz cae en La, que es el índice 9 de CLASES.
    """
    raise NotImplementedError("TODO: croma")
