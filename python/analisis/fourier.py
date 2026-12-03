"""DFT y STFT (fase 2)."""

import numpy as np


def dft(x: np.ndarray) -> np.ndarray:
    """DFT directa: X[k] = suma de x[n] * exp(-2j * pi * k * n / N).

    Lenta a propósito, para entenderla. Compárala con np.fft.fft.

    TODO:
    1. Primera versión con dos loops.
    2. Segunda versión con una matriz de exponenciales de N x N.
    """
    raise NotImplementedError("TODO: dft")


def bin_a_hz(k: int, sr: int, n_fft: int) -> float:
    """Frecuencia en Hz del bin k de una FFT de n_fft puntos."""
    raise NotImplementedError("TODO: bin_a_hz")


def stft(x: np.ndarray, n_fft: int, hop: int) -> np.ndarray:
    """STFT con ventana de Hann. Devuelve una matriz compleja de (1 + n_fft // 2, n_frames).

    Misma orientación que librosa: frecuencias en filas y frames en columnas.

    TODO:
    1. Usa tu enmarcar (de energia.py) con frame = n_fft.
    2. Multiplica cada frame por una ventana de Hann. Revisa si librosa usa la versión periódica.
    3. Aplica np.fft.rfft a cada frame y traspone el resultado.
    """
    raise NotImplementedError("TODO: stft")
