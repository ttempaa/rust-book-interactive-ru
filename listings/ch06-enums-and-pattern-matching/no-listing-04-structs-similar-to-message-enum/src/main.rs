// ANCHOR: here
struct QuitMessage; // структурный аналог unit-типа
struct MoveMessage {
    x: i32,
    y: i32,
}
struct WriteMessage(String); // кортежная структура
struct ChangeColorMessage(i32, i32, i32); // кортежная структура
// ANCHOR_END: here

fn main() {}
