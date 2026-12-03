"""Tests de croma.py. Quita el skip de cada test cuando lo escribas."""

import numpy as np
import pytest

from analisis.croma import CLASES, croma


@pytest.mark.skip(reason="TODO")
def test_la_440():
    """Un seno de 440 Hz pone la energía máxima en CLASES.index("La")."""
    ...


@pytest.mark.skip(reason="TODO")
def test_acorde_do_mayor():
    """Do4 + Mi4 + Sol4 (261,63 + 329,63 + 392,00 Hz) marca Do, Mi y Sol como las tres clases más altas."""
    ...
