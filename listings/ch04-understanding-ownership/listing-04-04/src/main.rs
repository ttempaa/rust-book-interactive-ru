fn main() {
    let s1 = gives_ownership();        // gives_ownership перемещает своё возвращаемое
                                       // значение в s1

    let s2 = String::from("hello");    // s2 входит в область видимости

    let s3 = takes_and_gives_back(s2); // s2 перемещается в
                                       // takes_and_gives_back, которая также
                                       // перемещает своё возвращаемое значение в s3
} // Здесь s3 выходит из области видимости и удаляется. s2 была перемещена, поэтому ничего
  // не происходит. s1 выходит из области видимости и удаляется.

fn gives_ownership() -> String {       // gives_ownership переместит своё
                                       // возвращаемое значение в функцию,
                                       // которая её вызывает

    let some_string = String::from("yours"); // some_string входит в область видимости

    some_string                        // some_string возвращается и
                                       // перемещается в вызывающую
                                       // функцию
}

// Эта функция принимает String и возвращает String.
fn takes_and_gives_back(a_string: String) -> String {
    // a_string входит в
    // область видимости

    a_string  // a_string возвращается и перемещается в вызывающую функцию
}
