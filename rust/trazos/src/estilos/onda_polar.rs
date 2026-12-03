//! La envolvente RMS enrollada en un círculo.

use crate::Trazo;
use crate::features::Features;
use crate::params::{Estilo, Param};

pub struct OndaPolar;

impl Estilo for OndaPolar {
    fn nombre(&self) -> &'static str {
        "onda_polar"
    }

    fn params(&self) -> Vec<Param> {
        vec![
            Param { nombre: "vueltas", min: 1.0, max: 8.0, defecto: 3.0 },
            Param { nombre: "radio_mm", min: 5.0, max: 40.0, defecto: 15.0 },
            Param { nombre: "escala_mm", min: 0.0, max: 20.0, defecto: 6.0 },
        ]
    }

    fn generar(&self, f: &Features, inicio_s: f32, fin_s: f32, valores: &[f32], _semilla: u64) -> Vec<Trazo> {
        // TODO 1: let rango = f.ventana(inicio_s, fin_s); n = rango.len().
        // TODO 2: normaliza el rms del rango a su máximo (cuidado con dividir por cero).
        // TODO 3: para cada frame i: ángulo = 2π · vueltas · i / n,
        //         radio = radio_mm + escala_mm · rms_normalizado[i].
        // TODO 4: punto = (radio · cos(ángulo), radio · sin(ángulo)); devuelve vec![trazo].
        let _ = (f, inicio_s, fin_s, valores);
        todo!("OndaPolar::generar")
    }
}

#[cfg(test)]
mod tests {
    // TODO: con un rms constante, todos los puntos quedan a la misma distancia del centro.
    // TODO: el número de puntos es igual al número de frames del fragmento.
}
