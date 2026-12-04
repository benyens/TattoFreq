"""Submuestreo y remuestreo (fases 0 y 1).

Archivo nuevo para no pisar tu muestreo.py. Si prefieres, mueve estas
funciones a muestreo.py y actualiza el import de tests/test_remuestreo.py.
"""

import numpy as np
import math
from scipy.signal import resample_poly
SR_ANALISIS = 22050  # sr de todo el análisis; el mismo que escribe el contrato


def submuestrear_ingenuo(x: np.ndarray, q: int) -> np.ndarray:
    """Se queda con una de cada q muestras, sin filtrar antes.

    Sirve para escuchar y ver el aliasing. `analisis` nunca debe bajar audio así.

    TODO:
    1. Devuelve una muestra de cada q, empezando por la primera.
    """
    return x[::q] # TODO: submuestrear_ingenuo

    raise NotImplementedError("TODO: submuestrear_ingenuo")


def a_sr_analisis(x: np.ndarray, sr: int) -> np.ndarray:
    """Lleva x desde sr hasta SR_ANALISIS, filtrando antes para no crear alias.

    TODO:
    1. Si sr ya es SR_ANALISIS, devuelve x tal cual.
    2. Con g = math.gcd(SR_ANALISIS, sr): up = SR_ANALISIS // g y down = sr // g.
    3. Usa scipy.signal.resample_poly(x, up, down).
    Ejemplos: de 44.100 a 22.050 da up = 1 y down = 2; de 48.000 a 22.050, up = 147 y down = 320.
    """
    if sr == SR_ANALISIS:
        return x

    g = math.gcd(SR_ANALISIS, sr)
    up = SR_ANALISIS // g
    down = sr // g
    resampled = resample_poly(x, up, down)

    return resampled

    raise NotImplementedError("TODO: a_sr_analisis")
