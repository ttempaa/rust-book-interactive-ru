// ANCHOR: here
//! # Art
//!
//! Библиотека для моделирования художественных концепций.

pub use self::kinds::PrimaryColor;
pub use self::kinds::SecondaryColor;
pub use self::utils::mix;

pub mod kinds {
    // --snip--
    // ANCHOR_END: here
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
    // ANCHOR: here
}

pub mod utils {
    // --snip--
    // ANCHOR_END: here
    use crate::kinds::*;

    /// Смешивает два основных цвета в равных количествах для создания
    /// дополнительного цвета.
    pub fn mix(c1: PrimaryColor, c2: PrimaryColor) -> SecondaryColor {
        SecondaryColor::Orange
    }
    // ANCHOR: here
}
// ANCHOR_END: here
