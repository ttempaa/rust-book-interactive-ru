fn main() {
    // ANCHOR: here
    let mut s = String::from("hello");

    s.push_str(", world!"); // push_str() добавляет литерал в String

    println!("{s}"); // это выведет `hello, world!`
    // ANCHOR_END: here
}
