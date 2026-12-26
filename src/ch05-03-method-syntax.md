## Методы

Методы похожи на функции: мы объявляем их с помощью ключевого слова `fn` и имени, они могут иметь параметры и возвращаемое значение, и они содержат код, который выполняется при вызове метода откуда-то ещё. В отличие от функций, методы определяются в контексте структуры (или перечисления, или объекта-трейта, которые мы рассмотрим в [главе 6][enums]<!-- ignore --> и [главе 18][trait-objects]<!-- ignore --> соответственно), и их первый параметр — всегда `self`, который представляет экземпляр структуры, для которого вызывается метод.

<!-- Old headings. Do not remove or links may break. -->

<a id="defining-methods"></a>

### Синтаксис метода

Давайте изменим функцию `area`, которая принимает экземпляр `Rectangle` в качестве параметра, и вместо этого сделаем метод `area`, определённый на структуре `Rectangle`, как показано в листинге 5-13.

<Listing number="5-13" file-name="src/main.rs" caption="Определение метода `area` на структуре `Rectangle`">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-13/src/main.rs}}
```

</Listing>

Чтобы определить функцию в контексте `Rectangle`, мы начинаем блок `impl` (реализация) для `Rectangle`. Всё внутри этого блока `impl` будет связано с типом `Rectangle`. Затем мы перемещаем функцию `area` внутрь фигурных скобок `impl` и изменяем первый (и в данном случае единственный) параметр на `self` в сигнатуре и везде в теле. В `main`, где мы вызывали функцию `area` и передавали `rect1` в качестве аргумента, мы можем вместо этого использовать _синтаксис метода_ для вызова метода `area` на нашем экземпляре `Rectangle`. Синтаксис метода следует после экземпляра: мы добавляем точку, за которой следует имя метода, круглые скобки и любые аргументы.

В сигнатуре `area` мы используем `&self` вместо `rectangle: &Rectangle`. `&self` на самом деле сокращение от `self: &Self`. Внутри блока `impl` тип `Self` является псевдонимом для типа, для которого этот блок `impl`. Методы должны иметь параметр с именем `self` типа `Self` в качестве первого параметра, поэтому Rust позволяет вам сокращать это, указывая только имя `self` на месте первого параметра. Обратите внимание, что нам всё ещё нужно использовать `&` перед сокращением `self`, чтобы указать, что этот метод заимствует экземпляр `Self`, так же, как мы делали в `rectangle: &Rectangle`. Методы могут забирать владение `self`, заимствовать `self` неизменяемо, как мы сделали здесь, или заимствовать `self` изменяемо, так же, как они могут с любым другим параметром.

Мы выбрали `&self` здесь по той же причине, по которой мы использовали `&Rectangle` в версии с функцией: мы не хотим забирать владение, мы просто хотим читать данные в структуре, а не записывать в неё. Если бы мы хотели изменить экземпляр, для которого вызывается метод, как часть того, что делает метод, мы бы использовали `&mut self` в качестве первого параметра. Наличие метода, который забирает владение экземпляром, используя только `self` в качестве первого параметра, редко; этот приём обычно используется, когда метод преобразует `self` во что-то другое, и вы хотите предотвратить использование исходного экземпляра вызывающей стороной после преобразования.

Основная причина использования методов вместо функций, помимо предоставления синтаксиса метода и отсутствия необходимости повторять тип `self` в сигнатуре каждого метода, — это организация. Мы поместили всё, что можно сделать с экземпляром типа, в один блок `impl`, вместо того чтобы заставлять будущих пользователей нашего кода искать возможности `Rectangle` в разных местах предоставляемой нами библиотеки.

Обратите внимание, что мы можем дать методу то же имя, что и одному из полей структуры. Например, мы можем определить метод на `Rectangle`, который также называется `width`:

<Listing file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/no-listing-06-method-field-interaction/src/main.rs:here}}
```

</Listing>

Здесь мы решили сделать так, чтобы метод `width` возвращал `true`, если значение в поле `width` экземпляра больше `0`, и `false`, если значение равно `0`: мы можем использовать поле внутри метода с тем же именем для любых целей. В `main`, когда мы ставим круглые скобки после `rect1.width`, Rust знает, что мы имеем в виду метод `width`. Когда мы не используем круглые скобки, Rust знает, что мы имеем в виду поле `width`.

Часто, но не всегда, когда мы даём методу то же имя, что и полю, мы хотим, чтобы он только возвращал значение в поле и больше ничего не делал. Такие методы называются _геттерами_, и Rust не реализует их автоматически для полей структуры, как это делают некоторые другие языки. Геттеры полезны, потому что вы можете сделать поле приватным, а метод публичным и таким образом обеспечить доступ только для чтения к этому полю как части публичного API типа. Мы обсудим, что такое публичное и приватное, и как обозначить поле или метод как публичный или приватный в [главе 7][public]<!-- ignore -->.

### Методы с несколькими параметрами

Давайте попрактикуемся в использовании методов, реализовав второй метод на структуре `Rectangle`. На этот раз мы хотим, чтобы экземпляр `Rectangle` принимал другой экземпляр `Rectangle` и возвращал `true`, если второй `Rectangle` может полностью поместиться внутри `self` (первого `Rectangle`); в противном случае он должен возвращать `false`. То есть, как только мы определим метод `can_hold`, мы хотим иметь возможность написать программу, показанную в листинге 5-14.

<Listing number="5-14" file-name="src/main.rs" caption="Использование ещё не написанного метода `can_hold`">

```rust,ignore
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-14/src/main.rs}}
```

</Listing>

Ожидаемый вывод будет выглядеть следующим образом, потому что оба измерения `rect2` меньше, чем измерения `rect1`, но `rect3` шире, чем `rect1`:

```text
Can rect1 hold rect2? true
Can rect1 hold rect3? false
```

Мы знаем, что хотим определить метод, поэтому он будет внутри блока `impl Rectangle`. Имя метода будет `can_hold`, и он будет принимать неизменяемое заимствование другого `Rectangle` в качестве параметра. Мы можем определить тип параметра, посмотрев на код, вызывающий метод: `rect1.can_hold(&rect2)` передаёт `&rect2`, что является неизменяемым заимствованием `rect2`, экземпляра `Rectangle`. Это имеет смысл, потому что нам нужно только читать `rect2` (а не записывать, что означало бы необходимость изменяемого заимствования), и мы хотим, чтобы `main` сохранил владение `rect2`, чтобы мы могли использовать его снова после вызова метода `can_hold`. Возвращаемое значение `can_hold` будет булевым, а реализация будет проверять, превышают ли ширина и высота `self` ширину и высоту другого `Rectangle` соответственно. Давайте добавим новый метод `can_hold` в блок `impl` из листинга 5-13, показанный в листинге 5-15.

<Listing number="5-15" file-name="src/main.rs" caption="Реализация метода `can_hold` на `Rectangle`, который принимает другой экземпляр `Rectangle` в качестве параметра">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-15/src/main.rs:here}}
```

</Listing>

Когда мы запустим этот код с функцией `main` из листинга 5-14, мы получим желаемый вывод. Методы могут принимать несколько параметров, которые мы добавляем в сигнатуру после параметра `self`, и эти параметры работают так же, как параметры в функциях.


### Ассоциированные функции

Все функции, определённые внутри блока `impl`, называются _ассоциированными функциями_, потому что они связаны с типом, указанным после `impl`. Мы можем определить ассоциированные функции как функции, у которых нет `self` в качестве первого параметра (и, следовательно, они не являются методами), потому что им не нужен экземпляр типа для работы. Мы уже использовали одну такую функцию: функцию `String::from`, определённую на типе `String`.

Ассоциированные функции, не являющиеся методами, часто используются для конструкторов, которые будут возвращать новый экземпляр структуры. Их часто называют `new`, но `new` не является специальным именем и не встроено в язык. Например, мы могли бы предоставить ассоциированную функцию с именем `square`, которая будет иметь один параметр размера и использовать его как для ширины, так и для высоты, что упрощает создание квадратного `Rectangle` вместо указания одного и того же значения дважды:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/no-listing-03-associated-functions/src/main.rs:here}}
```

Ключевые слова `Self` в возвращаемом типе и в теле функции являются псевдонимами для типа, который появляется после ключевого слова `impl`, которым в данном случае является `Rectangle`.

Чтобы вызвать эту ассоциированную функцию, мы используем синтаксис `::` с именем структуры; `let sq = Rectangle::square(3);` — это пример. Эта функция находится в пространстве имён структуры: синтаксис `::` используется как для ассоциированных функций, так и для пространств имён, созданных модулями. Мы обсудим модули в [главе 7][modules]<!-- ignore -->.

### Несколько блоков `impl`

Каждая структура может иметь несколько блоков `impl`. Например, листинг 5-15 эквивалентен коду, показанному в листинге 5-16, где каждый метод находится в своём собственном блоке `impl`.

<Listing number="5-16" caption="Переписывание листинга 5-15 с использованием нескольких блоков `impl`">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-16/src/main.rs:here}}
```

</Listing>

Здесь нет причин разделять эти методы на несколько блоков `impl`, но это допустимый синтаксис. Мы увидим случай, в котором несколько блоков `impl` полезны, в главе 10, где мы обсуждаем обобщённые типы и трейты.

### Вызовы методов — это синтаксический сахар для вызовов функций

Используя концепции, которые мы обсудили до сих пор, мы теперь можем увидеть, как вызовы методов являются синтаксическим сахаром для вызовов функций. Например, предположим, у нас есть структура прямоугольника с методами `area` и `set_width`:

```rust,ignore
# struct Rectangle {
#     width: u32,
#     height: u32,
# }
# 
impl Rectangle {
    fn area(&self) -> u32 {
        self.width * self.height
    }

    fn set_width(&mut self, width: u32) {
        self.width = width;
    }
}
```

И предположим, у нас есть прямоугольник `r`. Тогда вызовы методов `r.area()` и `r.set_width(2)` эквивалентны этому:

```rust
# struct Rectangle {
#     width: u32,
#     height: u32,
# }
# 
# impl Rectangle {
#     fn area(&self) -> u32 {
#        self.width * self.height
#      }
# 
#     fn set_width(&mut self, width: u32) {
#         self.width = width;
#     }
# }
# 
# fn main() {
let mut r = Rectangle { 
    width: 1,
    height: 2
};
let area1 = r.area();
let area2 = Rectangle::area(&r);
assert_eq!(area1, area2);

r.set_width(2);
Rectangle::set_width(&mut r, 2);
# }
```

Вызов метода `r.area()` становится `Rectangle::area(&r)`. Имя функции — это ассоциированная функция `Rectangle::area`. Аргумент функции — это параметр `&self`. Rust автоматически вставляет оператор заимствования `&`.

> *Примечание:* если вы знакомы с C или C++, вы привыкли к двум разным синтаксисам для вызовов методов: `r.area()` и `r->area()`. В Rust нет эквивалента оператора стрелки `->`. Rust автоматически ссылается и разыменовывает приёмник метода при использовании оператора точки.

Вызов метода `r.set_width(2)` аналогично становится `Rectangle::set_width(&mut r, 2)`. Этот метод ожидает `&mut self`, поэтому первый аргумент — изменяемое заимствование `&mut r`. Второй аргумент точно такой же, число 2.

Как мы описали в разделе 4.2 [“Разыменование указателя даёт доступ к его данным”](ch04-02-references-and-borrowing.html#%D1%80%D0%B0%D0%B7%D1%8B%D0%BC%D0%B5%D0%BD%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5-%D1%83%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8F-%D0%B4%D0%B0%D1%91%D1%82-%D0%B4%D0%BE%D1%81%D1%82%D1%83%D0%BF-%D0%BA-%D0%B5%D0%B3%D0%BE-%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%BC), Rust вставит столько ссылок и разыменований, сколько необходимо, чтобы типы совпали для параметра `self`. Например, вот два эквивалентных вызова `area` для изменяемой ссылки на прямоугольник в коробке:

```rust
# struct Rectangle {
#     width: u32,
#     height: u32,
# }
# 
# impl Rectangle {
#     fn area(&self) -> u32 {
#        self.width * self.height
#      }
# 
#     fn set_width(&mut self, width: u32) {
#         self.width = width;
#     }
# }
# fn main() {
let r = &mut Box::new(Rectangle { 
    width: 1,
    height: 2
});
let area1 = r.area();
let area2 = Rectangle::area(&**r);
assert_eq!(area1, area2);
# }
```

Rust добавит два разыменования (одно для изменяемой ссылки, одно для коробки), а затем одно неизменяемое заимствование, потому что `area` ожидает `&Rectangle`. Обратите внимание, что это также ситуация, когда изменяемая ссылка «понижается» до общей ссылки, как мы обсуждали в [разделе 4.2](ch04-02-references-and-borrowing.html#%D0%B8%D0%B7%D0%BC%D0%B5%D0%BD%D1%8F%D0%B5%D0%BC%D1%8B%D0%B5-%D1%81%D1%81%D1%8B%D0%BB%D0%BA%D0%B8-%D0%BF%D1%80%D0%B5%D0%B4%D0%BE%D1%81%D1%82%D0%B0%D0%B2%D0%BB%D1%8F%D1%8E%D1%82-%D1%83%D0%BD%D0%B8%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9-%D0%B8-%D0%BD%D0%B5%D0%B2%D0%BB%D0%B0%D0%B4%D0%B5%D1%8E%D1%89%D0%B8%D0%B9-%D0%B4%D0%BE%D1%81%D1%82%D1%83%D0%BF-%D0%BA-%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%BC). И наоборот, вам не будет разрешено вызывать `set_width` на значении типа `&Rectangle` или `&Box<Rectangle>`.

{{#quiz ../quizzes/ch05-03-method-syntax-sec1.toml}}


### Методы и владение

Как мы обсуждали в разделе 4.2 [“Ссылки и заимствование”](ch04-02-references-and-borrowing.html), методы должны вызываться на структурах, имеющих необходимые разрешения. В качестве рабочего примера мы будем использовать эти три метода, которые принимают `&self`, `&mut self` и `self` соответственно.

```rust,ignore
impl Rectangle {    
    fn area(&self) -> u32 {
        self.width * self.height
    }

    fn set_width(&mut self, width: u32) {
        self.width = width;
    }

    fn max(self, other: Rectangle) -> Rectangle {
        Rectangle { 
            width: self.width.max(other.width),
            height: self.height.max(other.height),
        }
    }
}
```

#### Чтение и запись с `&self` и `&mut self`

Если мы создадим прямоугольник, принадлежащий переменной, с помощью `let rect = Rectangle { ... }`, то `rect` будет иметь разрешения @Perm{read} и @Perm{own}. С этими разрешениями можно вызывать методы `area` и `max`:

```aquascope,permissions,boundaries,stepper
#struct Rectangle {
#    width: u32,
#    height: u32,
#}
#impl Rectangle {    
#  fn area(&self) -> u32 {
#    self.width * self.height
#  }
#
#  fn set_width(&mut self, width: u32) {
#    self.width = width;
#  }
#
#  fn max(self, other: Self) -> Self {
#    let w = self.width.max(other.width);
#    let h = self.height.max(other.height);
#    Rectangle { 
#      width: w,
#      height: h
#    }
#  }
#}
#fn main() {
let rect = Rectangle {
    width: 0,
    height: 0
};`(focus,rxpaths:^rect$)`
println!("{}", rect.area());`{}`

let other_rect = Rectangle { width: 1, height: 1 };
let max_rect = rect.max(other_rect);`{}`
#}
```

Однако, если мы попытаемся вызвать `set_width`, нам не хватает разрешения @Perm{write}:

```aquascope,permissions,boundaries,shouldFail
#struct Rectangle {
#    width: u32,
#    height: u32,
#}
#impl Rectangle {    
#  fn area(&self) -> u32 {
#    self.width * self.height
#  }
#
#  fn set_width(&mut self, width: u32) {
#    self.width = width;
#  }
#
#  fn max(self, other: Self) -> Self {
#    let w = self.width.max(other.width);
#    let h = self.height.max(other.height);
#    Rectangle { 
#      width: w,
#      height: h
#    }
#  }
#}
#fn main() {
let rect = Rectangle {
    width: 0,
    height: 0
};
rect.set_width(0);`{}`
#}
```

Rust отклонит эту программу с соответствующей ошибкой:

```text
error[E0596]: cannot borrow `rect` as mutable, as it is not declared as mutable
  --> test.rs:28:1
   |
24 | let rect = Rectangle {
   |     ---- help: consider changing this to be mutable: `mut rect`
...
28 | rect.set_width(0);
   | ^^^^^^^^^^^^^^^^^ cannot borrow as mutable
```

Мы получим аналогичную ошибку, если попытаемся вызвать `set_width` на неизменяемой ссылке на `Rectangle`, даже если сам прямоугольник изменяемый:

```aquascope,permissions,boundaries,stepper,shouldFail
#struct Rectangle {
#    width: u32,
#    height: u32,
#}
#impl Rectangle {    
#  fn area(&self) -> u32 {
#    self.width * self.height
#  }
#
#  fn set_width(&mut self, width: u32) {
#    self.width = width;
#  }
#
#  fn max(self, other: Self) -> Self {
#    let w = self.width.max(other.width);
#    let h = self.height.max(other.height);
#    Rectangle { 
#      width: w,
#      height: h
#    }
#  }
#}
#fn main() {
// Добавлено ключевое слово mut в привязку let
let mut rect = Rectangle {
    width: 0,
    height: 0
};`(focus,rxpaths:^rect$)`
rect.set_width(1);`{}`     // теперь это ок

let rect_ref = &rect;`(focus,rxpaths:^\*rect_ref$)`
rect_ref.set_width(2);`{}` // но это всё ещё не ок
#}
```

#### Перемещения с `self`

Вызов метода, который ожидает `self`, переместит входную структуру (если структура не реализует `Copy`). Например, мы не можем использовать `Rectangle` после передачи его в `max`:

```aquascope,permissions,boundaries,stepper,shouldFail
#struct Rectangle {
#    width: u32,
#    height: u32,
#}
#impl Rectangle {    
#  fn area(&self) -> u32 {
#    self.width * self.height
#  }
#
#  fn set_width(&mut self, width: u32) {
#    self.width = width;
#  }
#
#  fn max(self, other: Self) -> Self {
#    let w = self.width.max(other.width);
#    let h = self.height.max(other.height);
#    Rectangle { 
#      width: w,
#      height: h
#    }
#  }
#}
#fn main() {
let rect = Rectangle {
    width: 0,
    height: 0
};`(focus,rxpaths:^rect$)`
let other_rect = Rectangle { 
    width: 1, 
    height: 1 
};
let max_rect = rect.max(other_rect);`(focus,rxpaths:^rect$)`
println!("{}", rect.area());`{}`
#}
```

Как только мы вызываем `rect.max(..)`, мы перемещаем `rect` и теряем все разрешения на него. Попытка скомпилировать эту программу дала бы следующую ошибку:

```text
error[E0382]: borrow of moved value: `rect`
  --> test.rs:33:16
   |
24 | let rect = Rectangle {
   |     ---- move occurs because `rect` has type `Rectangle`, which does not implement the `Copy` trait
...
32 | let max_rect = rect.max(other_rect);
   |                     --------------- `rect` moved due to this method call
33 | println!("{}", rect.area());
   |                ^^^^^^^^^^^ value borrowed here after move
```

Аналогичная ситуация возникает, если мы попытаемся вызвать метод `self` на ссылке. Например, предположим, мы попытались создать метод `set_to_max`, который присваивает `self` результат `self.max(..)`:

```aquascope,permissions,boundaries,stepper,shouldFail
#struct Rectangle {
#    width: u32,
#    height: u32,
#}
impl Rectangle {    
#  fn area(&self) -> u32 {
#    self.width * self.height
#  }
#
#  fn set_width(&mut self, width: u32) {
#    self.width = width;
#  }
#
#  fn max(self, other: Self) -> Self {
#    let w = self.width.max(other.width);
#    let h = self.height.max(other.height);
#    Rectangle { 
#      width: w,
#      height: h
#    }
#  }
    fn set_to_max(&mut self, other: Rectangle) {`(focus,rxpaths:^\*self$)`
        *self = self.max(other);`{}`
    }
}
```

Тогда мы видим, что `self` не хватает разрешений @Perm{own} в операции `self.max(..)`. Поэтому Rust отклоняет эту программу со следующей ошибкой:

```text
error[E0507]: cannot move out of `*self` which is behind a mutable reference
  --> test.rs:23:17
   |
23 |         *self = self.max(other);
   |                 ^^^^^----------
   |                 |    |
   |                 |    `*self` moved due to this method call
   |                 move occurs because `*self` has type `Rectangle`, which does not implement the `Copy` trait
   |
```

Это тот же вид ошибки, который мы обсуждали в разделе 4.3 [“Копирование vs. Перемещение из коллекции”](ch04-03-fixing-ownership-errors.html#%D0%B8%D1%81%D0%BF%D1%80%D0%B0%D0%B2%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5-%D0%BD%D0%B5%D0%B1%D0%B5%D0%B7%D0%BE%D0%BF%D0%B0%D1%81%D0%BD%D0%BE%D0%B9-%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D1%8B-%D0%BA%D0%BE%D0%BF%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5-vs-%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D1%89%D0%B5%D0%BD%D0%B8%D0%B5-%D0%B8%D0%B7-%D0%BA%D0%BE%D0%BB%D0%BB%D0%B5%D0%BA%D1%86%D0%B8%D0%B8).

#### Хорошие и плохие перемещения

Вы можете задаться вопросом: почему имеет значение, если мы перемещаем данные из `*self`? На самом деле, в случае `Rectangle` это действительно безопасно — перемещать данные из `*self`, даже если Rust не позволяет вам этого делать. Например, если мы смоделируем программу, которая вызывает отклонённый `set_to_max`, вы увидите, что ничего небезопасного не происходит:

```aquascope,interpreter,shouldFail,horizontal
#struct Rectangle {
#    width: u32,
#    height: u32,
#}
impl Rectangle {    
#  fn max(self, other: Self) -> Self {
#    let w = self.width.max(other.width);
#    let h = self.height.max(other.height);
#    Rectangle { 
#      width: w,
#      height: h
#    }
#  }
    fn set_to_max(&mut self, other: Rectangle) {
        let max = self.max(other);`[]`
        *self = max;
    }
}

fn main() {
    let mut rect = Rectangle { width: 0, height: 1 };
    let other_rect = Rectangle { width: 1, height: 0 };`[]`
    rect.set_to_max(other_rect);`[]`
}
```

Причина, по которой безопасно перемещать данные из `*self`, заключается в том, что `Rectangle` не владеет никакими данными в куче.
На самом деле, мы можем заставить Rust скомпилировать `set_to_max`, просто добавив `#[derive(Copy, Clone)]` к определению `Rectangle`:

```aquascope,permissions,boundaries,stepper
\#[derive(Copy, Clone)]
struct Rectangle {
    width: u32,
    height: u32,
}

impl Rectangle {    
#  fn max(self, other: Self) -> Self {
#    let w = self.width.max(other.width);
#    let h = self.height.max(other.height);
#    Rectangle { 
#      width: w,
#      height: h
#    }
#  }
    fn set_to_max(&mut self, other: Rectangle) {`(focus,rxpaths:^\*self$)`
        *self = self.max(other);`{}`
    }
}
```

Обратите внимание, что, в отличие от ранее, `self.max(other)` больше не требует разрешения @Perm{own} на `*self` или `other`. Помните, что `self.max(other)` десахаризуется в `Rectangle::max(*self, other)`. Разыменование `*self` не требует владения над `*self`, если `Rectangle` копируемый.

Вы можете задаться вопросом: почему Rust не выводит автоматически `Copy` для `Rectangle`? Rust не выводит `Copy` автоматически для стабильности при изменениях API. Представьте, что автор типа `Rectangle` решил добавить поле `name: String`. Тогда весь клиентский код, который полагается на то, что `Rectangle` является `Copy`, внезапно будет отклонён компилятором. Чтобы избежать этой проблемы, авторы API должны явно добавить `#[derive(Copy)]`, чтобы указать, что они ожидают, что их структура всегда будет `Copy`.

Чтобы лучше понять проблему, давайте запустим симуляцию. Предположим, мы добавили `name: String` в `Rectangle`. Что бы произошло, если бы Rust позволил `set_to_max` скомпилироваться?

```aquascope,interpreter,shouldFail,horizontal
struct Rectangle {
    width: u32,
    height: u32,
    name: String,
}

impl Rectangle {    
#  fn max(self, other: Self) -> Self {
#    let w = self.width.max(other.width);
#    let h = self.height.max(other.height);
#    Rectangle { 
#      width: w,
#      height: h,
#      name: String::from("max")
#    }
#  }
    fn set_to_max(&mut self, other: Rectangle) {
        `[]`let max = self.max(other);`[]`
        drop(*self);`[]` // Обычно это неявно,
                         // но добавлено здесь для ясности.
        *self = max;
    }
}

fn main() {
    let mut r1 = Rectangle { 
        width: 9, 
        height: 9, 
        name: String::from("r1") 
    };
    let r2 = Rectangle {
        width: 16,
        height: 16,
        name: String::from("r2")
    };
    r1.set_to_max(r2);
}
```

В этой программе мы вызываем `set_to_max` с двумя прямоугольниками `r1` и `r2`. `self` — это изменяемая ссылка на `r1`, а `other` — это перемещение `r2`. После вызова `self.max(other)` метод `max` потребляет владение обоими прямоугольниками. Когда `max` возвращается, Rust деаллоцирует обе строки "r1" и "r2" в куче. Обратите внимание на проблему: в месте L2 предполагается, что `*self` доступен для чтения и записи. Однако `(*self).name` (на самом деле `r1.name`) был деаллоцирован.

Поэтому когда мы делаем `*self = max`, мы сталкиваемся с неопределённым поведением. Когда мы перезаписываем `*self`, Rust неявно удаляет данные, ранее находившиеся в `*self`. Чтобы сделать это поведение явным, мы добавили `drop(*self)`. После вызова `drop(*self)` Rust пытается освободить `(*self).name` второй раз. Это действие — двойное освобождение, что является неопределённым поведением.

Так что помните: когда вы видите ошибку вроде "cannot move out of `*self`", это обычно потому, что вы пытаетесь вызвать метод `self` на ссылке типа `&self` или `&mut self`. Rust защищает вас от двойного освобождения.


## Итоги

Структуры позволяют создавать пользовательские типы, значимые для вашей предметной области. Используя структуры, вы можете хранить связанные части данных вместе и называть каждую часть, чтобы сделать ваш код понятным. В блоках `impl` вы можете определять функции, связанные с вашим типом, а методы — это вид ассоциированных функций, которые позволяют вам указать поведение, которое имеют экземпляры ваших структур.

Но структуры — не единственный способ создавать пользовательские типы: давайте обратимся к перечислениям Rust, чтобы добавить ещё один инструмент в ваш арсенал.

{{#quiz ../quizzes/ch05-03-method-syntax-sec2.toml}}

[enums]: ch06-00-enums.html
[trait-objects]: ch18-02-trait-objects.md
[public]: ch07-03-paths-for-referring-to-an-item-in-the-module-tree.html#%D1%80%D0%B0%D1%81%D0%BA%D1%80%D1%8B%D1%82%D0%B8%D0%B5-%D0%BF%D1%83%D1%82%D0%B5%D0%B9-%D1%81-%D0%BF%D0%BE%D0%BC%D0%BE%D1%89%D1%8C%D1%8E-%D0%BA%D0%BB%D1%8E%D1%87%D0%B5%D0%B2%D0%BE%D0%B3%D0%BE-%D1%81%D0%BB%D0%BE%D0%B2%D0%B0-pub
[modules]: ch07-02-defining-modules-to-control-scope-and-privacy.html
