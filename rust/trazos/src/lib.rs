//! trazos: features → trazos → modificadores → SVG/PNG.
//!
//! No tiene interfaz, así se prueba con `cargo test` sin abrir la app.
//! Unidades: todo en milímetros, con el origen en el centro del diseño.

pub mod estilos;
pub mod exportar;
pub mod features;
pub mod modificadores;
pub mod params;

/// Un punto en milímetros.
pub type Punto = (f32, f32);

/// Una polilínea.
pub type Trazo = Vec<Punto>;
