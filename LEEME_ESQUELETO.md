# Esqueleto de TattooFreq

Archivos con TODOs para seguir el roadmap. Las funciones de DSP traen la firma, lo que deben devolver y los pasos del algoritmo, pero el código lo escribes tú. Rust y la cámara traen más estructura, porque esas partes se pueden apoyar en IA.

## Cómo copiarlo a tu repo

Descomprime el zip y copia el contenido de `TattooFreq/` encima de tu carpeta `TattooFreq/`.

Archivos que ya tenías y **no** vienen en el zip, así que no se tocan: `python/analisis/__init__.py`, `python/analisis/muestreo.py`, `python/camara/__init__.py`, `python/tests/test_muestreo.py`, `python/pyproject.toml`, los notebooks 01 y 02, `rust/Cargo.toml` y tu `.gitignore`.

Archivos que **sí reemplazan** a los que generó `cargo init`, que eran plantillas vacías:

- `rust/trazos/Cargo.toml` y `rust/trazos/src/lib.rs`
- `rust/estudio/Cargo.toml` y `rust/estudio/src/main.rs`

Si ya habías escrito algo en esos cuatro, cópialo antes.

## Qué trae

| Dónde | Qué |
| --- | --- |
| `contrato/` | `features.ejemplo.json` (lo leen los tests de Python y de Rust) y un README con los campos |
| `python/analisis/` | Un módulo por tema: remuestreo, cuantizacion, filtros, energia, fourier, mel, autocorr, pitch, croma, onsets, contrato y el CLI `__main__.py` |
| `python/tests/` | Un archivo de tests por módulo, todos en `skip` hasta que los escribas |
| `python/notebooks/` | Del 03 al 11, uno por tema, con celdas TODO y su checkpoint |
| `python/camara/__main__.py` | La ventana de cámara con sus funciones en TODO |
| `python/modelos/` | Dónde dejar los modelos de MediaPipe |
| `rust/trazos/` | `Features`, el trait `Estilo`, la onda polar, modificadores, exportar y la `Receta` |
| `rust/estudio/` | Una app egui que ya abre una ventana con los sliders de la onda polar |

`submuestrear_ingenuo` y `cuantizar` quedaron en archivos nuevos (`remuestreo.py` y `cuantizacion.py`) para no pisar tu `muestreo.py`. Si prefieres, muévelas.

## Cómo comprobar que quedó bien

```bash
cd python && uv run pytest        # 1 test pasa y el resto queda en skip
cd ../rust && cargo test          # 1 test pasa y 2 quedan ignorados
cargo run -p estudio              # abre la ventana con los sliders
```

## Cómo se trabaja con los TODOs

1. Abre el notebook del tema y haz sus celdas.
2. Pasa la función a su módulo de `analisis/`, reemplazando el `raise NotImplementedError`.
3. Escribe su test y quita el `@pytest.mark.skip`.
4. `uv run pytest` hasta que pase, y commit.

En Rust es igual: reemplaza cada `todo!()` y quita el `#[ignore]` de su test.
