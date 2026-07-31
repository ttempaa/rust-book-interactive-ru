fn first_word(s: &String) -> usize {
    let bytes = s.as_bytes();

    for (i, &item) in bytes.iter().enumerate() {
        if item == b' ' {
            return i;
        }
    }

    s.len()
}

// ANCHOR: here
fn main() {
    let mut s = String::from("hello world");

    let word = first_word(&s); // word получит значение 5

    s.clear(); // это очищает String, делая его равным ""

    // word всё ещё имеет значение 5, но s больше не содержит содержимого, которое мы
    // могли бы осмысленно использовать со значением 5, поэтому word теперь полностью недействителен!
}
// ANCHOR_END: here
