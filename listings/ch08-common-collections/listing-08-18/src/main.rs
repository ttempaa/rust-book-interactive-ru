fn main() {
    // ANCHOR: here
    let s1 = String::from("Hello, ");
    let s2 = String::from("world!");
    let s3 = s1 + &s2; // обратите внимание, s1 была перемещена сюда и больше не может использоваться
    // ANCHOR_END: here
}
