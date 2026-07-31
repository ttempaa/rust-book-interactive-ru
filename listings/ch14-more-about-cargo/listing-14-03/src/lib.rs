// ANCHOR: here
//! # Art
//!
//! Библиотека для моделирования художественных концепций.

pub mod kinds {
    /// Основные цвета по цветовой модели RYB.
    pub enum PrimaryColor {
        Red,
        Yellow,
        Blue,
    }

    /// Дополнительные цвета по цветовой модели RYB.
    pub enum SecondaryColor {
        Orange,
        Green,
        Purple,
    }
}

pub mod utils {
    use crate::kinds::*;

    /// Смешивает два основных цвета в равных количествах для создания
    /// дополнительного цвета.
    pub fn mix(c1: PrimaryColor, c2: PrimaryColor) -> SecondaryColor {
        // --snip--
        // ANCHOR_END: here
        unimplemented!();
        // ANCHOR: here
    }
}
// ANCHOR_END: here
