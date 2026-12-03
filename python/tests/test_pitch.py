"""Tests de pitch.py. Quita el skip de cada test cuando lo escribas."""

import numpy as np
import pytest

from analisis.pitch import yin, yin_frame


@pytest.mark.skip(reason="TODO")
def test_yin_440():
    """Un seno de 440 Hz da 440 ± 1 Hz."""
    ...


@pytest.mark.skip(reason="TODO")
def test_yin_silencio_da_nan():
    ...


@pytest.mark.skip(reason="TODO")
def test_yin_parecido_a_librosa():
    """En una nota real, tu yin y librosa.yin difieren menos de un semitono en la mayoría de los frames."""
    ...
