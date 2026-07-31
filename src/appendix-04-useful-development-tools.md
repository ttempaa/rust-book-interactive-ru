## Приложение Г: Полезные инструменты разработки

В этом приложении мы расскажем о некоторых полезных инструментах разработки, которые предоставляет проект Rust. Мы рассмотрим автоматическое форматирование, быстрые способы применения исправлений предупреждений, линтер и интеграцию с IDE.

### Автоматическое форматирование с помощью `rustfmt`

Инструмент `rustfmt` переформатирует ваш код в соответствии со стилем кода сообщества. Многие совместные проекты используют `rustfmt`, чтобы предотвратить споры о том, какой стиль использовать при написании Rust: все форматируют свой код с помощью этого инструмента.

Установки Rust включают `rustfmt` по умолчанию, поэтому программы `rustfmt` и `cargo-fmt` уже должны быть в вашей системе. Эти две команды аналогичны `rustc` и `cargo` в том смысле, что `rustfmt` позволяет более тонко управлять форматированием, а `cargo-fmt` понимает соглашения проекта, использующего Cargo. Чтобы отформатировать любой проект Cargo, введите следующее:

```console
$ cargo fmt
```

Выполнение этой команды переформатирует весь код Rust в текущем крейте. Это должно изменить только стиль кода, а не его семантику. Для получения дополнительной информации о `rustfmt` смотрите [его документацию][rustfmt].

### Исправление кода с помощью `rustfix`

Инструмент `rustfix` включён в установку Rust и может автоматически исправлять предупреждения компилятора, для которых есть очевидный способ исправления проблемы, скорее всего, подходящий вам. Вы, вероятно, уже видели предупреждения компилятора. Например, рассмотрим этот код:

<span class="filename">Файл: src/main.rs</span>

```rust
fn main() {
    let mut x = 42;
    println!("{x}");
}
```

Здесь мы объявляем переменную `x` как изменяемую, но никогда её не изменяем. Rust предупреждает нас об этом:

```console
$ cargo build
   Compiling myprogram v0.1.0 (file:///projects/myprogram)
warning: variable does not need to be mutable
 --> src/main.rs:2:9
  |
2 |     let mut x = 0;
  |         ----^
  |         |
  |         help: remove this `mut`
  |
  = note: `#[warn(unused_mut)]` on by default
```

Предупреждение предлагает нам убрать ключевое слово `mut`. Мы можем автоматически применить это предложение с помощью инструмента `rustfix`, запустив команду `cargo fix`:

```console
$ cargo fix
    Checking myprogram v0.1.0 (file:///projects/myprogram)
      Fixing src/main.rs (1 fix)
    Finished dev [unoptimized + debuginfo] target(s) in 0.59s
```

Когда мы снова посмотрим на *src/main.rs*, мы увидим, что `cargo fix` изменил код:

<span class="filename">Файл: src/main.rs</span>

```rust
fn main() {
    let x = 42;
    println!("{x}");
}
```

Переменная `x` теперь неизменяема, и предупреждение больше не появляется.

Вы также можете использовать команду `cargo fix` для перехода вашего кода между разными редакциями Rust. Редакции рассматриваются в [приложении Д][editions].

### Больше проверок с Clippy

Инструмент Clippy — это набор проверок (lints) для анализа вашего кода, чтобы вы могли находить распространённые ошибки и улучшать свой код на Rust. Clippy входит в стандартную установку Rust.

Чтобы запустить проверки Clippy для любого проекта Cargo, введите следующее:

```console
$ cargo clippy
```

Например, предположим, вы пишете программу, которая использует приближение математической константы, такой как число Пи, как в этой программе:

<Listing file-name="src/main.rs">

```rust
fn main() {
    let x = 3.1415;
    let r = 8.0;
    println!("the area of the circle is {}", x * r * r);
}
```

</Listing>

Запуск `cargo clippy` для этого проекта приводит к следующей ошибке:

```text
error: approximate value of `f{32, 64}::consts::PI` found
 --> src/main.rs:2:13
  |
2 |     let x = 3.1415;
  |             ^^^^^^
  |
  = note: `#[deny(clippy::approx_constant)]` on by default
  = help: consider using the constant directly
  = help: for further information visit https://rust-lang.github.io/rust-clippy/master/index.html#approx_constant
```

Эта ошибка сообщает вам, что в Rust уже определена более точная константа `PI`, и ваша программа будет более корректной, если вы будете использовать эту константу. Затем вы должны изменить свой код, чтобы использовать константу `PI`.

Следующий код не вызывает ошибок или предупреждений от Clippy:

<Listing file-name="src/main.rs">

```rust
fn main() {
    let x = std::f64::consts::PI;
    let r = 8.0;
    println!("the area of the circle is {}", x * r * r);
}
```

</Listing>

Для получения дополнительной информации о Clippy смотрите [его документацию][clippy].

### Интеграция с IDE с помощью `rust-analyzer`

Чтобы упростить интеграцию с IDE, сообщество Rust рекомендует использовать [`rust-analyzer`][rust-analyzer]. Этот инструмент представляет собой набор ориентированных на компилятор утилит, которые используют [Language Server Protocol][lsp] — спецификацию для взаимодействия IDE и языков программирования друг с другом. Различные клиенты могут использовать `rust-analyzer`, например [подключаемый модуль Rust analyzer для Visual Studio Code][vscode].

Посетите [домашнюю страницу][rust-analyzer] проекта `rust-analyzer` для получения инструкций по установке, затем установите поддержку языкового сервера в вашей конкретной IDE. Ваша IDE получит такие возможности, как автозаполнение, переход к определению и встроенные ошибки.

[rustfmt]: https://github.com/rust-lang/rustfmt
[editions]: appendix-05-editions.md
[clippy]: https://github.com/rust-lang/rust-clippy
[rust-analyzer]: https://rust-analyzer.github.io
[lsp]: http://langserver.org/
[vscode]: https://marketplace.visualstudio.com/items?itemName=rust-lang.rust-analyzer
