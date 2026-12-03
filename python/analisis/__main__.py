"""CLI: uv run python -m analisis AUDIO [--salida ../salida/cache]

Lo lanza el estudio una vez por audio. Escribe <salida>/<hash>.json.
"""

import argparse
from pathlib import Path


def main() -> None:
    p = argparse.ArgumentParser(description="Analiza un audio y escribe features.json")
    p.add_argument("audio", type=Path)
    p.add_argument("--salida", type=Path, default=Path("../salida/cache"))
    p.add_argument("--frame", type=int, default=1024)
    p.add_argument("--hop", type=int, default=512)
    args = p.parse_args()

    # TODO 1: h = contrato.hash_audio(args.audio); si <salida>/<h>.json ya existe, termina.
    # TODO 2: lee el audio con soundfile.read y pásalo a mono promediando los canales.
    # TODO 3: llévalo a 22.050 Hz con remuestreo.a_sr_analisis.
    # TODO 4: calcula energia.rms con args.frame y args.hop.
    # TODO 5: arma el dict con contrato.construir y guárdalo con contrato.guardar.
    raise NotImplementedError("TODO: main")


if __name__ == "__main__":
    main()
