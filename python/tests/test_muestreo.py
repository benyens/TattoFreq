from analisis.muestreo import frecuencia_aparente, seno
import numpy as np

def test_consistencia_seno():
    """Probar que 7000 Hz es 1000 Hz invertido"""
    fs = 8000
    n = 64
    assert np.allclose(seno(1000, fs, n), -seno(7000, fs, n))


def test_frecuencia_aparente():
    """ Probar que la frecuencia aparente es la correcta"""
    fs = 8000
    assert frecuencia_aparente(7000, fs) == 1000
    assert frecuencia_aparente(9000, fs) == 1000
    assert frecuencia_aparente(5000, fs) == 3000
    assert frecuencia_aparente(15300, fs) == 700
    assert frecuencia_aparente(8000, fs) == 0