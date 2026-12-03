"""Tests de contrato.py. Quita el skip de cada test cuando lo escribas."""

import json
from pathlib import Path

import pytest

from analisis.contrato import VERSION_CONTRATO, construir, hash_audio

EJEMPLO = Path(__file__).resolve().parents[2] / "contrato" / "features.ejemplo.json"


def test_el_ejemplo_del_contrato_existe():
    """El ejemplo que también lee Rust está en contrato/ y es JSON válido."""
    datos = json.loads(EJEMPLO.read_text())
    assert datos["version"] == VERSION_CONTRATO


@pytest.mark.skip(reason="TODO")
def test_construir_tiene_las_mismas_claves_que_el_ejemplo():
    """construir(...) devuelve exactamente las claves de contrato/features.ejemplo.json."""
    ...


@pytest.mark.skip(reason="TODO")
def test_tiempos_en_segundos():
    """Con sr = 22050 y hop = 512, hop_s vale 512 / 22050."""
    ...
