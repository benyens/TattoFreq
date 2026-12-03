"""features.json: lo único que Python le entrega a Rust.

Ver contrato/features.ejemplo.json y contrato/README.md en la raíz del repo.
"""

import hashlib
import json
from pathlib import Path

VERSION_CONTRATO = 1


def hash_audio(ruta: Path) -> str:
    """sha256 de los bytes del archivo, en hexadecimal.

    TODO: lee el archivo en modo binario y pásalo por hashlib.sha256.
    """
    raise NotImplementedError("TODO: hash_audio")


def construir(audio_hash: str, sr: int, hop: int, frame: int, duracion_s: float, rms) -> dict:
    """Arma el diccionario v1 del contrato.

    TODO:
    1. Tiempos en segundos: hop_s = hop / sr y frame_s = frame / sr.
    2. Convierte los arreglos de numpy a listas, porque json no serializa ndarray.
    3. Incluye "version": VERSION_CONTRATO.
    """
    raise NotImplementedError("TODO: construir")


def guardar(features: dict, ruta: Path) -> None:
    """Escribe el JSON en un temporal y lo renombra, igual que el PNG del estudio.

    TODO: json.dump al archivo ruta.with_suffix(".tmp") y después Path.replace(ruta).
    """
    raise NotImplementedError("TODO: guardar")
