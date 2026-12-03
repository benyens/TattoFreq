"""Frames y envolvente RMS (fase 1)."""

import numpy as np


def enmarcar(x: np.ndarray, frame: int, hop: int, centrar: bool = True) -> np.ndarray:
    """Corta x en frames y devuelve una matriz de forma (n_frames, frame).

    Con centrar=True, el frame i queda centrado en la muestra i * hop, como en librosa.

    TODO:
    1. Si centrar, rellena frame // 2 muestras a cada lado. Revisa en la documentación
       de librosa con qué rellena y replica eso, o tus resultados no van a coincidir.
    2. Calcula cuántos frames completos caben con ese hop.
    3. Llena la matriz fila por fila. Después prueba np.lib.stride_tricks.sliding_window_view.
    """
    raise NotImplementedError("TODO: enmarcar")


def rms(x: np.ndarray, frame: int, hop: int) -> np.ndarray:
    """Raíz del promedio de los cuadrados de cada frame. Devuelve un valor por frame.

    TODO:
    1. Usa enmarcar.
    2. Eleva al cuadrado, promedia por fila y saca la raíz.
    Prueba: un seno de amplitud A da A / sqrt(2) en los frames completos.
    """
    raise NotImplementedError("TODO: rms")
