"""Tests de onsets.py. Quita el skip de cada test cuando lo escribas."""

import numpy as np
import pytest

from analisis.onsets import elegir_picos, flujo_espectral, tempo


@pytest.mark.skip(reason="TODO")
def test_clicks_120_bpm_onsets():
    """Clicks a 120 BPM dan un onset cada 0,5 s, con un error de un frame como máximo."""
    # TODO: genera los clicks como impulsos cortos cada 0,5 s sobre ceros.
    ...


@pytest.mark.skip(reason="TODO")
def test_clicks_120_bpm_tempo():
    """Los mismos clicks dan un tempo de 120 ± 2 BPM."""
    ...
