//! Modificadores: sirven para cualquier estilo porque trabajan sobre trazos.

use crate::Trazo;

/// `k` copias rotadas en torno al origen, separadas por 2π / k.
pub fn simetria_rotacional(trazos: &[Trazo], k: usize) -> Vec<Trazo> {
    // TODO: para cada copia j, rota cada punto en 2π · j / k con la matriz de rotación.
    let _ = (trazos, k);
    todo!("simetria_rotacional")
}

/// Los trazos más su reflejo respecto del eje vertical.
pub fn espejo(trazos: &[Trazo]) -> Vec<Trazo> {
    // TODO: el reflejo de (x, y) es (-x, y).
    let _ = trazos;
    todo!("espejo")
}

/// Suavizado de Chaikin: cada segmento se reemplaza por sus puntos al 25 % y al 75 %.
pub fn chaikin(trazo: &Trazo, iteraciones: usize) -> Trazo {
    // TODO: repite `iteraciones` veces y decide qué hacer con el primer y el último punto.
    let _ = (trazo, iteraciones);
    todo!("chaikin")
}

/// Ramer-Douglas-Peucker con tolerancia en mm. También puedes usar el crate `geo`.
pub fn simplificar(trazo: &Trazo, tolerancia_mm: f32) -> Trazo {
    // TODO: busca el punto más lejano al segmento entre los extremos. Si supera la
    // tolerancia, divide ahí y repite en cada mitad; si no, quédate con los extremos.
    let _ = (trazo, tolerancia_mm);
    todo!("simplificar")
}
