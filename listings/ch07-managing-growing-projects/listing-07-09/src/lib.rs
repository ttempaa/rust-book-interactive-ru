mod back_of_house {
    pub struct Breakfast {
        pub toast: String,
        seasonal_fruit: String,
    }

    impl Breakfast {
        pub fn summer(toast: &str) -> Breakfast {
            Breakfast {
                toast: String::from(toast),
                seasonal_fruit: String::from("peaches"),
            }
        }
    }
}

pub fn eat_at_restaurant() {
    // Заказываем завтрак летом с ржаным тостом.
    let mut meal = back_of_house::Breakfast::summer("Rye");
    // Меняем своё мнение о том, какой хлеб мы хотим.
    meal.toast = String::from("Wheat");
    println!("I'd like {} toast please", meal.toast);

    // Следующая строка не скомпилируется, если мы её раскомментируем; нам не разрешено
    // видеть или изменять сезонный фрукт, который идёт с блюдом.
    // meal.seasonal_fruit = String::from("blueberries");
}
