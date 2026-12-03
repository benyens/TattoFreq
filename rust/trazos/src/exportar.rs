//! SVG para el tatuador, PNG con alfa para la cámara y la receta de cada export.

use crate::Trazo;
use serde::{Deserialize, Serialize};
use std::collections::BTreeMap;
use std::path::Path;

/// SVG de líneas en mm, un `<polyline>` por trazo, en un cuadrado de `tam_mm` centrado en el origen.
pub fn a_svg(trazos: &[Trazo], grosor_mm: f32, tam_mm: f32) -> String {
    // TODO 1: <svg xmlns="http://www.w3.org/2000/svg" width="{tam}mm" height="{tam}mm"
    //         viewBox="{-tam / 2} {-tam / 2} {tam} {tam}">
    // TODO 2: por trazo, <polyline points="x1,y1 x2,y2 ..." fill="none" stroke="black"
    //         stroke-width="{grosor}" stroke-linecap="round" stroke-linejoin="round"/>
    // TODO 3: </svg>
    let _ = (trazos, grosor_mm, tam_mm);
    todo!("a_svg")
}

/// PNG con alfa de `px` x `px`. Escribe `ruta` con extensión .tmp y después lo renombra,
/// así la cámara nunca lee un PNG a medias.
pub fn a_png(trazos: &[Trazo], grosor_mm: f32, tam_mm: f32, px: u32, ruta: &Path) -> std::io::Result<()> {
    // TODO: agrega tiny-skia (o resvg para rasterizar el SVG de a_svg) a Cargo.toml cuando llegues aquí.
    let _ = (trazos, grosor_mm, tam_mm, px, ruta);
    todo!("a_png")
}

/// Todo lo necesario para regenerar un diseño igual. Se guarda como JSON junto al SVG.
#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct Receta {
    pub audio_hash: String,
    pub inicio_s: f32,
    pub fin_s: f32,
    pub estilo: String,
    pub parametros: BTreeMap<String, f32>,
    pub semilla: u64,
    pub contrato: u32,
}
