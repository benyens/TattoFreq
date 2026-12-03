//! estudio: la app egui. Carga un audio, lanza el análisis, eliges fragmento y estilo,
//! ajustas sliders y exportas. Se puede vibecodear, pero lee cada pieza hasta entenderla.
//!
//! Correr desde rust/: cargo run -p estudio

use eframe::egui;
use trazos::estilos::onda_polar::OndaPolar;
use trazos::params::{Estilo, por_defecto};

fn main() -> eframe::Result {
    let opciones = eframe::NativeOptions::default();
    eframe::run_native("TattooFreq", opciones, Box::new(|_cc| Ok(Box::new(Estudio::default()))))
}

struct Estudio {
    estilo: Box<dyn Estilo>,
    valores: Vec<f32>,
    // TODO: features: Option<trazos::features::Features>,
    // TODO: inicio_s: f32, fin_s: f32,
    // TODO: semilla: u64,
}

impl Default for Estudio {
    fn default() -> Self {
        let estilo: Box<dyn Estilo> = Box::new(OndaPolar);
        let valores = por_defecto(estilo.as_ref());
        Self { estilo, valores }
    }
}

impl eframe::App for Estudio {
    fn ui(&mut self, ui: &mut egui::Ui, _frame: &mut eframe::Frame) {
        egui::Panel::left("controles").show(ui, |ui| {
            ui.heading("TattooFreq");
            // TODO: botón "Abrir audio" (crate rfd); calcula el hash y, si no está en ../salida/cache,
            //       lanza std::process::Command::new("uv").args(["run", "python", "-m", "analisis", ...])
            //       con current_dir("../python").
            ui.separator();
            ui.label(format!("Estilo: {}", self.estilo.nombre()));
            for (p, v) in self.estilo.params().iter().zip(self.valores.iter_mut()) {
                ui.add(egui::Slider::new(v, p.min..=p.max).text(p.nombre));
            }
            // TODO: botón "Exportar": exportar::a_svg, exportar::a_png y la Receta como JSON.
        });
        egui::CentralPanel::default().show(ui, |ui| {
            // TODO: si hay features, dibuja arriba la envolvente RMS, arrastrable para elegir el fragmento,
            //       y al centro los trazos de self.estilo.generar(...) con ui.painter().line(...).
            ui.label("Aquí va la vista previa del tatuaje.");
        });
    }
}
