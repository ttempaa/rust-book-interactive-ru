fn main() {
    let s1 = String::from("hello");

    let len = calculate_length(&s1);

    println!("The length of '{s1}' is {len}.");
}

// ANCHOR: here
fn calculate_length(s: &String) -> usize { // s это ссылка на String
    s.len()
} // Здесь s выходит из области видимости. Но поскольку s не владеет тем,
  // на что указывает, String не удаляется.
// ANCHOR_END: here
