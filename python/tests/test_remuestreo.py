"""Tests de remuestreo.py. Quita el skip de cada test cuando lo escribas."""

import numpy as np
import pytest

from analisis.remuestreo import a_sr_analisis, submuestrear_ingenuo
from analisis.muestreo import frecuencia_aparente, seno

def test_submuestreo_ingenuo_produce_alias():
    """Un seno de 15 kHz a 44.100 Hz, bajado con q = 2, aparece donde predice frecuencia_aparente."""
    # TODO: genera el seno con seno() de muestreo.py y bájalo con submuestrear_ingenuo.
    seno_15k = seno(15000, 44100, 44100)
    seno_15k_submuestreado = submuestrear_ingenuo(seno_15k, 2)
    # TODO: estima su frecuencia con el pico de np.abs(np.fft.rfft(...)) (caja negra hasta febrero).
    espectro = np.abs(np.fft.rfft(seno_15k_submuestreado))
    k = np.argmax(espectro)
    # TODO: compárala con frecuencia_aparente(15000, 22050).
    assert k == frecuencia_aparente(15000, 22050) * len(seno_15k_submuestreado) / 22050
    ...


def test_a_sr_analisis_largo_correcto():
    """Un segundo a 44.100 Hz queda en 22.050 muestras, y un segundo a 48.000 Hz también."""
    seno_1k_44 = seno(1000, 44100, 44100)
    seno_1k_48 = seno(1000, 48000, 48000)
    seno_44_resampled = a_sr_analisis(seno_1k_44, 44100)
    seno_48_resampled = a_sr_analisis(seno_1k_48, 48000)

    assert len(seno_48_resampled) == 22050
    assert len(seno_44_resampled) == 22050
    ...
