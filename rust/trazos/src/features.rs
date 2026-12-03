//! features.json v1. Ver contrato/README.md en la raíz del repo.

use serde::Deserialize;
use std::ops::Range;
use std::path::Path;

/// Lo que escribe `analisis`. Los campos de temas futuros entran como `Option`,
/// así el estudio sigue abriendo contratos viejos.
#[derive(Debug, Clone, Deserialize)]
pub struct Features {
    pub version: u32,
    #[serde(default)]
    pub audio_hash: Option<String>,
    pub sr: u32,
    pub hop_s: f32,
    pub frame_s: f32,
    pub duracion_s: f32,
    pub rms: Vec<f32>,
    // TODO (febrero): #[serde(default)] pub mel: Option<Vec<Vec<f32>>>,
    // TODO (marzo):   #[serde(default)] pub croma: Option<Vec<[f32; 12]>>,
    // TODO (marzo):   #[serde(default)] pub onsets_s: Option<Vec<f32>>,
}

impl Features {
    /// Lee y deserializa un features.json.
    pub fn cargar(ruta: &Path) -> Result<Features, Box<dyn std::error::Error>> {
        // TODO: lee el archivo a String con std::fs::read_to_string y pásalo a serde_json::from_str.
        let _ = ruta;
        todo!("Features::cargar")
    }

    /// Índices de los frames que caen dentro de [inicio_s, fin_s].
    pub fn ventana(&self, inicio_s: f32, fin_s: f32) -> Range<usize> {
        // TODO: el frame i está centrado en i * hop_s. Pasa los segundos a índices
        // y acota el resultado a 0..self.rms.len().
        let _ = (inicio_s, fin_s);
        todo!("Features::ventana")
    }
}
