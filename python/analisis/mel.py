"""Escala mel y banco de filtros (fase 2)."""

import numpy as np


def hz_a_mel(f):
    """Fórmula HTK: 2595 * log10(1 + f / 700)."""
    raise NotImplementedError("TODO: hz_a_mel")


def mel_a_hz(m):
    """Inversa de hz_a_mel."""
    raise NotImplementedError("TODO: mel_a_hz")


def banco_mel(sr: int, n_fft: int, n_mels: int, fmin: float = 0.0, fmax: float | None = None) -> np.ndarray:
    """Matriz de (n_mels, 1 + n_fft // 2) con un filtro triangular por fila.

    Compárala con librosa.filters.mel(sr=sr, n_fft=n_fft, n_mels=n_mels, htk=True, norm=None).
    Con norm=None, librosa deja los triángulos con altura 1; por defecto los normaliza.

    TODO:
    1. n_mels + 2 puntos equiespaciados en mel entre fmin y fmax; pásalos a Hz.
    2. Calcula la frecuencia de cada bin de la FFT.
    3. Para la banda i, un triángulo que sube del punto i al i + 1 y baja hasta el i + 2.
    """
    raise NotImplementedError("TODO: banco_mel")
