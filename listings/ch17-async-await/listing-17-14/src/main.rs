extern crate trpl; // требуется для теста mdbook

use std::{thread, time::Duration};

fn main() {
    trpl::block_on(async {
        // Позже мы вызовем здесь `slow`
    });
}

// ANCHOR: slow
fn slow(name: &str, ms: u64) {
    thread::sleep(Duration::from_millis(ms));
    println!("'{name}' ran for {ms}ms");
}
// ANCHOR_END: slow
