fn main() {
    // ANCHOR: here
    let mut s = String::from("hello");

    let r1 = &s; // нет проблем
    let r2 = &s; // нет проблем
    println!("{r1} and {r2}");
    // Переменные r1 и r2 не будут использоваться после этой точки.

    let r3 = &mut s; // нет проблем
    println!("{r3}");
    // ANCHOR_END: here
}
