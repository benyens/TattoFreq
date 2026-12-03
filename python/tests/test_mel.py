"""Tests de mel.py. Quita el skip de cada test cuando lo escribas."""

import numpy as np
import pytest

from analisis.mel import banco_mel, hz_a_mel, mel_a_hz


@pytest.mark.skip(reason="TODO")
def test_ida_y_vuelta():
    """mel_a_hz(hz_a_mel(f)) devuelve f para varias frecuencias."""
    ...


@pytest.mark.skip(reason="TODO")
def test_banco_igual_que_librosa():
    """Coincide con librosa.filters.mel(sr=..., n_fft=..., n_mels=..., htk=True, norm=None)."""
    ...
