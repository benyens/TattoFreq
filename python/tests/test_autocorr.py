"""Tests de autocorr.py. Quita el skip de cada test cuando lo escribas."""

import numpy as np
import pytest

from analisis.autocorr import autocorrelacion, elegir_retardo


@pytest.mark.skip(reason="TODO")
def test_r0_es_uno():
    ...


@pytest.mark.skip(reason="TODO")
def test_picos_en_multiplos_del_periodo():
    """Un seno de período T muestras tiene máximos locales en T, 2T y 3T."""
    ...


@pytest.mark.skip(reason="TODO")
def test_retardo_de_un_seno():
    """Para un seno de período T, el primer cruce por cero de r está cerca de T / 4."""
    ...
