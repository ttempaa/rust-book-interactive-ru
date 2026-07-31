fn main() {
    let reference_to_nothing = dangle();
}

// ANCHOR: here
fn dangle() -> &String { // dangle возвращает ссылку на String

    let s = String::from("hello"); // s это новый String

    &s // мы возвращаем ссылку на String, s
} // Здесь s выходит из области видимости и удаляется, поэтому её память освобождается.
  // Опасно!
  // ANCHOR_END: here
