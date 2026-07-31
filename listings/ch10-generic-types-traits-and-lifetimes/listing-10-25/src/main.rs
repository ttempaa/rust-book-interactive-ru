// ANCHOR: here
fn first_word(s: &str) -> &str {
    let bytes = s.as_bytes();

    for (i, &item) in bytes.iter().enumerate() {
        if item == b' ' {
            return &s[0..i];
        }
    }

    &s[..]
}
// ANCHOR_END: here

fn main() {
    let my_string = String::from("hello world");

    // first_word работает со срезами `String`
    let word = first_word(&my_string[..]);

    let my_string_literal = "hello world";

    // first_word работает со срезами строковых литералов
    let word = first_word(&my_string_literal[..]);

    // Поскольку строковые литералы *уже* являются строковыми срезами,
    // это тоже работает, без синтаксиса срезов!
    let word = first_word(my_string_literal);
}
