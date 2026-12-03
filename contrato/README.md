# Contrato `features.json`

Lo único que Python (`analisis`) le entrega a Rust (`trazos` y `estudio`). Los tests de los dos lados leen `features.ejemplo.json`.

## Reglas

- Tiempos siempre en segundos. El frame `i` está centrado en `i * hop_s`.
- Sumar un campo no cambia `version`; cambiar el significado de uno existente sí.
- En Rust los campos nuevos son `Option`, así el estudio sigue abriendo contratos viejos.
- El archivo en `salida/cache/` se llama `<audio_hash>.json`.

## Campos de la versión 1

| Campo | Tipo | Qué es |
| --- | --- | --- |
| `version` | entero | Versión del contrato |
| `audio_hash` | texto | sha256 del archivo de audio |
| `sr` | entero | Frecuencia de muestreo del análisis (22.050) |
| `hop_s` | real | Separación entre frames, en segundos |
| `frame_s` | real | Largo de cada frame, en segundos |
| `duracion_s` | real | Duración del audio, en segundos |
| `rms` | lista de reales | Envolvente RMS, un valor por frame |

## Campos que vienen

| Campo | Fase | Qué será |
| --- | --- | --- |
| `mel` | Febrero | Energía por banda mel, frames x bandas |
| `fase` | Febrero | Señal filtrada y submuestreada para el espacio de fase, con su propio `sr_fase` |
| `croma` | Marzo | 12 valores por frame |
| `f0` | Marzo | Frecuencia fundamental por frame, o null |
| `onsets_s` | Marzo | Instantes de los onsets, en segundos |
| `beats_s` | Marzo | Instantes de los beats, en segundos |
| `tempo_bpm` | Marzo | Tempo estimado |
