fn main() {
    // ANCHOR: here
    use std::collections::HashMap;

    let field_name = String::from("Favorite color");
    let field_value = String::from("Blue");

    let mut map = HashMap::new();
    map.insert(field_name, field_value);
    // field_name и field_value недействительны на этом этапе, попробуйте их использовать и
    // посмотрите, какую ошибку компилятора вы получите!
    // ANCHOR_END: here
}
