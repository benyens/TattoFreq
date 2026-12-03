"""Ventana de cámara: pega salida/actual.png sobre tu antebrazo.

Correr desde python/: uv run python -m camara
Antes: uv add mediapipe opencv-python y descarga el modelo a python/modelos/ (ver su README).

Se puede vibecodear, pero lee cada pieza hasta entenderla.
"""

from pathlib import Path

RUTA_PNG = Path("../salida/actual.png")
RUTA_MODELO = Path("modelos/pose_landmarker_lite.task")

CODO, MUNECA = 13, 15  # brazo izquierdo; para el derecho, 14 y 16


def cargar_png(ruta: Path):
    """PNG con alfa como arreglo BGRA.

    TODO: cv2.imread(str(ruta), cv2.IMREAD_UNCHANGED); devuelve None si no existe todavía.
    """
    raise NotImplementedError("TODO: cargar_png")


def matriz_antebrazo(codo_px, muneca_px, t: float, escala: float, tam_png: tuple[int, int]):
    """Matriz afín de 2 x 3 que lleva el PNG al antebrazo.

    TODO:
    1. centro = codo + t * (muñeca - codo)
    2. ángulo del vector codo→muñeca con atan2, en grados
    3. lado = escala * largo del antebrazo en píxeles
    4. cv2.getRotationMatrix2D en el centro del PNG, con ese ángulo y con lado / ancho del PNG
       como escala; súmale la traslación que lleva el centro del PNG al centro calculado.
    """
    raise NotImplementedError("TODO: matriz_antebrazo")


def mezclar_tinta(frame_bgr, tatuaje_bgra):
    """Oscurece la piel donde hay tinta, en vez de pegar el PNG encima.

    TODO:
    1. alfa = canal 3 del tatuaje / 255
    2. tinta = 1 - (gris del tatuaje / 255)
    3. resultado = frame * (1 - alfa * tinta), canal por canal
    """
    raise NotImplementedError("TODO: mezclar_tinta")


def main() -> None:
    # TODO 1: crea el PoseLandmarker de MediaPipe en modo VIDEO con RUTA_MODELO.
    # TODO 2: cap = cv2.VideoCapture(0); t = 0.5; escala = 0.8; ultimo_mtime = 0.
    # TODO 3: en el loop, si cambió RUTA_PNG.stat().st_mtime, recarga el PNG.
    # TODO 4: frame BGR → RGB → mp.Image; detect_for_video(imagen, tiempo_ms).
    # TODO 5: si hay pose, pasa codo y muñeca a píxeles, arma la matriz, aplica cv2.warpAffine
    #         al PNG con el tamaño del frame y mezcla con mezclar_tinta.
    # TODO 6: cv2.imshow; con cv2.waitKey, flechas mueven t, + y - cambian la escala y q sale.
    raise NotImplementedError("TODO: main")


if __name__ == "__main__":
    main()
