// ANCHOR: here
#[derive(Debug)] // чтобы мы могли увидеть состояние через минуту
enum UsState {
    Alabama,
    Alaska,
    // --snip--
}

enum Coin {
    Penny,
    Nickel,
    Dime,
    Quarter(UsState),
}
// ANCHOR_END: here

fn main() {}
