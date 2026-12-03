"""Tests de filtros.py. Quita el skip de cada test cuando lo escribas."""

import numpy as np
import pytest

from analisis.filtros import media_movil


@pytest.mark.skip(reason="TODO")
def test_media_movil_mantiene_el_largo():
    ...


@pytest.mark.skip(reason="TODO")
def test_media_movil_atenua_agudos():
    """Con n = 8 a 8000 Hz, un seno de 100 Hz casi no cambia y uno de 3000 Hz pierde amplitud."""
    ...
