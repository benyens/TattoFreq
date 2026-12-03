//! Parámetros como datos: el estudio arma un slider por cada uno
//! y las mutaciones los perturban dentro de su rango.

use crate::Trazo;
use crate::features::Features;

#[derive(Debug, Clone, Copy)]
pub struct Param {
    pub nombre: &'static str,
    pub min: f32,
    pub max: f32,
    pub defecto: f32,
}

/// Todo estilo implementa esto. `valores` llega en el mismo orden que `params()`.
pub trait Estilo {
    fn nombre(&self) -> &'static str;
    fn params(&self) -> Vec<Param>;
    fn generar(&self, f: &Features, inicio_s: f32, fin_s: f32, valores: &[f32], semilla: u64) -> Vec<Trazo>;
}

/// Valores por defecto de un estilo, en el orden de `params()`.
pub fn por_defecto(estilo: &dyn Estilo) -> Vec<f32> {
    estilo.params().iter().map(|p| p.defecto).collect()
}
