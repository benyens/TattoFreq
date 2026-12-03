//! El mismo ejemplo que leen los tests de Python.

use std::path::{Path, PathBuf};
use trazos::features::Features;

fn ejemplo() -> PathBuf {
    Path::new(env!("CARGO_MANIFEST_DIR")).join("../../contrato/features.ejemplo.json")
}

#[test]
fn el_struct_coincide_con_el_contrato() {
    let texto = std::fs::read_to_string(ejemplo()).unwrap();
    let f: Features = serde_json::from_str(&texto).unwrap();
    assert_eq!(f.version, 1);
    assert_eq!(f.sr, 22050);
}

#[test]
#[ignore = "TODO: implementa Features::cargar y quita este ignore"]
fn cargar_lee_el_ejemplo() {
    let f = Features::cargar(&ejemplo()).unwrap();
    assert!(!f.rms.is_empty());
}

#[test]
#[ignore = "TODO: implementa Features::ventana y quita este ignore"]
fn ventana_completa() {
    let f = Features::cargar(&ejemplo()).unwrap();
    assert_eq!(f.ventana(0.0, f.duracion_s), 0..f.rms.len());
}
