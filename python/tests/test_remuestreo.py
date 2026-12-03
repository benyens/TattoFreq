"""Tests de remuestreo.py. Quita el skip de cada test cuando lo escribas."""

import numpy as np
import pytest

from analisis.remuestreo import a_sr_analisis, submuestrear_ingenuo


@pytest.mark.skip(reason="TODO")
def test_submuestreo_ingenuo_produce_alias():
    """Un seno de 15 kHz a 44.100 Hz, bajado con q = 2, aparece donde predice frecuencia_aparente."""
    # TODO: genera el seno con seno() de muestreo.py y bájalo con submuestrear_ingenuo.
    # TODO: estima su frecuencia con el pico de np.abs(np.fft.rfft(...)) (caja negra hasta febrero).
    # TODO: compárala con frecuencia_aparente(15000, 22050).
    ...


@pytest.mark.skip(reason="TODO")
def test_a_sr_analisis_largo_correcto():
    """Un segundo a 44.100 Hz queda en 22.050 muestras, y un segundo a 48.000 Hz también."""
    ...
