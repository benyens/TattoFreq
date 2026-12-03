"""Tests de fourier.py. Quita el skip de cada test cuando lo escribas."""

import numpy as np
import pytest

from analisis.fourier import bin_a_hz, dft, stft


@pytest.mark.skip(reason="TODO")
def test_dft_igual_que_numpy():
    """Con 64 muestras aleatorias, dft(x) coincide con np.fft.fft(x)."""
    ...


@pytest.mark.skip(reason="TODO")
def test_pico_en_440():
    """Un seno de 440 Hz con N = sr tiene su pico en el bin 440, y bin_a_hz(440, sr, sr) da 440."""
    ...


@pytest.mark.skip(reason="TODO")
def test_stft_igual_que_librosa():
    """La magnitud de tu stft coincide con np.abs(librosa.stft(...)) con los mismos parámetros."""
    ...
