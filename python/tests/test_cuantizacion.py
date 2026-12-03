"""Tests de cuantizacion.py. Quita el skip de cada test cuando lo escribas."""

import numpy as np
import pytest

from analisis.cuantizacion import cuantizar, escalon


@pytest.mark.skip(reason="TODO")
def test_error_menor_que_medio_escalon():
    """Para x entre -1 y 1, el error |x - cuantizar(x, b)| nunca supera escalon(b) / 2."""
    ...


@pytest.mark.skip(reason="TODO")
def test_snr_sube_unos_6_db_por_bit():
    """La SNR de un seno cuantizado a 9 bits supera en unos 6 dB a la de 8 bits."""
    # TODO: SNR en dB = 10 * log10(potencia de la señal / potencia del error).
    ...
