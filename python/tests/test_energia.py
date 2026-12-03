"""Tests de energia.py. Quita el skip de cada test cuando lo escribas."""

import numpy as np
import pytest

from analisis.energia import enmarcar, rms


@pytest.mark.skip(reason="TODO")
def test_enmarcar_forma():
    """Con centrar=True, el número de frames coincide con el de librosa para la misma señal."""
    ...


@pytest.mark.skip(reason="TODO")
def test_rms_seno():
    """Un seno de amplitud 0,5 da 0,5 / sqrt(2) en los frames completos."""
    ...


@pytest.mark.skip(reason="TODO")
def test_rms_silencio():
    """Una señal de ceros da 0 en todos los frames."""
    ...


@pytest.mark.skip(reason="TODO")
def test_rms_igual_que_librosa():
    """Compara con librosa.feature.rms usando el mismo frame_length y hop_length."""
    ...
