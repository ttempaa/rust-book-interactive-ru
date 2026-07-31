// ANCHOR: here
fn first_word(s: &str) -> &str {
    // ANCHOR_END: here
    let bytes = s.as_bytes();

    for (i, &item) in bytes.iter().enumerate() {
        if item == b' ' {
            return &s[0..i];
        }
    }

    &s[..]
}

// ANCHOR: usage
fn main() {
    let my_string = String::from("hello world");

    // `first_word` работает со срезами `String`, как частичными, так и целыми.
    let word = first_word(&my_string[0..6]);
    let word = first_word(&my_string[..]);
    // `first_word` также работает со ссылками на `String`, которые эквивалентны
    // целым срезам `String`.
    let word = first_word(&my_string);

    let my_string_literal = "hello world";

    // `first_word` работает со срезами строковых литералов, как частичными,
    // так и целыми.
    let word = first_word(&my_string_literal[0..6]);
    let word = first_word(&my_string_literal[..]);

    // Поскольку строковые литералы *уже* являются строковыми срезами,
    // это тоже работает, без синтаксиса срезов!
    let word = first_word(my_string_literal);
}
// ANCHOR_END: usage
