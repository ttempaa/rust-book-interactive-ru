fn main() {
    // ANCHOR: here
    let mut s = String::from("hello");

    {
        let r1 = &mut s;
    } // здесь r1 выходит из области видимости, поэтому мы можем создать новую ссылку без проблем.

    let r2 = &mut s;
    // ANCHOR_END: here
}
