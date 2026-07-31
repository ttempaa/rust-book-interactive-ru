fn main() {
    // ANCHOR: here
    let mut s = String::from("hello");

    let r1 = &s; // нет проблем
    let r2 = &s; // нет проблем
    let r3 = &mut s; // БОЛЬШАЯ ПРОБЛЕМА

    println!("{r1}, {r2}, and {r3}");
    // ANCHOR_END: here
}
