# Проектные компромиссы

Этот раздел посвящён **проектным компромиссам** в Rust. Чтобы быть эффективным инженером Rust, недостаточно просто знать, как работает Rust. Вы должны решить, какие из множества инструментов Rust подходят для конкретной задачи. В этом разделе мы дадим вам серию викторин о вашем понимании проектных компромиссов в Rust. После каждой викторины мы подробно объясним наше обоснование каждого вопроса.

Вот пример того, как будет выглядеть вопрос. Он начнётся с описания программного кейса с пространством дизайнов:

> **Контекст:** Вы проектируете приложение с глобальной конфигурацией, например, содержащей флаги командной строки.
>
> **Функциональность:** Приложению нужно передавать неизменяемые ссылки на эту конфигурацию по всему приложению.
>
> **Дизайны:** Ниже представлены несколько предложенных дизайнов для реализации функциональности.
>
> ```rust,ignore
> use std::rc::Rc;
> use std::sync::Arc;
>
> struct Config { 
>     flags: Flags,
>     // .. more fields ..
> }
> 
> // Option 1: use a reference
> struct ConfigRef<'a>(&'a Config);
> 
> // Option 2: use a reference-counted pointer
> struct ConfigRef(Rc<Config>);
> 
> // Option 3: use an atomic reference-counted pointer
> struct ConfigRef(Arc<Config>);
> ```
 
Имея только контекст и ключевую функциональность, все три дизайна являются потенциальными кандидатами. Нам нужно больше информации о целях системы, чтобы решить, какие из них имеют наибольший смысл. Поэтому мы даём новое требование:

> Выберите каждый вариант дизайна, который удовлетворяет следующему требованию:
>
> **Требование:** Ссылка на конфигурацию должна быть доступна для совместного использования между несколькими потоками.
>
> **Ответ:**
>
> <input type="checkbox" checked disabled> Option 1 <br>
> <input type="checkbox" disabled> Option 2 <br>
> <input type="checkbox" checked disabled> Option 3 <br>

Формально это означает, что `ConfigRef` реализует трейты [`Send`] и [`Sync`]. Предполагая `Config: Send + Sync`, и `&Config`, и `Arc<Config>` удовлетворяют этому требованию, но [`Rc`] — нет (потому что неатомарные указатели с подсчётом ссылок не являются потокобезопасными). Таким образом, Option 2 не удовлетворяет требованию, а Option 3 удовлетворяет.

Мы могли бы также поддаться искушению заключить, что Option 1 не удовлетворяет требованию, потому что такие функции, как [`thread::spawn`], требуют, чтобы все данные, перемещаемые в поток, могли содержать только ссылки с временем жизни `'static`. Однако это не исключает Option 1 по двум причинам:
1. `Config` может быть сохранён как глобальная статическая переменная (например, с помощью [`OnceLock`]), так что можно создать ссылки `&'static Config`.
2. Не все механизмы конкурентности требуют времени жизни `'static`, например, [`thread::scope`].

Поэтому сформулированное требование исключает только не-[`Send`] типы, и мы считаем варианты 1 и 3 правильными ответами.

[`thread::spawn`]: https://doc.rust-lang.org/std/thread/fn.spawn.html
[`Send`]: https://doc.rust-lang.org/std/marker/trait.Send.html
[`Sync`]: https://doc.rust-lang.org/std/marker/trait.Sync.html
[`Rc`]: https://doc.rust-lang.org/std/rc/struct.Rc.html
[`OnceLock`]: https://doc.rust-lang.org/std/sync/struct.OnceLock.html
[`thread::scope`]: https://doc.rust-lang.org/std/thread/fn.scope.html

<hr>

Теперь попробуйте сами с вопросами ниже! Каждый раздел содержит викторину, сфокусированную на одном сценарии. Пройдите викторину и обязательно прочитайте контекст ответа после каждой викторины.
 <!-- These questions are both experimental and opinionated &mdash; please leave us feedback via the bug button 🐞 if you disagree with our answers. -->

Вместе с каждой викториной мы также предоставили ссылки на популярные крейты Rust, которые послужили вдохновением для викторины.

## Ссылки (References)

*Вдохновение:* [Bevy assets], [Petgraph node indices], [Cargo units]

{{#quiz ../quizzes/ch17-05-design-challenge-references.toml}}


[Bevy assets]: https://docs.rs/bevy/0.11.2/bevy/asset/struct.Assets.html
[Petgraph node indices]: https://docs.rs/petgraph/0.6.4/petgraph/graph/struct.NodeIndex.html
[Cargo units]: https://docs.rs/cargo/0.73.1/cargo/core/compiler/struct.Unit.html

## Деревья трейтов (Trait Trees)

*Вдохновение:* [Yew components], [Druid widgets]

{{#quiz ../quizzes/ch17-05-design-challenge-trait-trees.toml}}

[Yew components]: https://docs.rs/yew/0.20.0/yew/html/trait.Component.html
[Druid widgets]: https://docs.rs/druid/0.8.3/druid/trait.Widget.html

## Диспетчеризация (Dispatch)

*Вдохновение:* [Bevy systems], [Diesel queries], [Axum handlers]

{{#quiz ../quizzes/ch17-05-design-challenge-dispatch.toml}}

[Bevy systems]: https://docs.rs/bevy_ecs/0.11.2/bevy_ecs/system/trait.IntoSystem.html
[Diesel queries]: https://docs.diesel.rs/2.1.x/diesel/query_dsl/trait.BelongingToDsl.html
[Axum handlers]: https://docs.rs/axum/0.6.20/axum/handler/trait.Handler.html

## Промежуточные (Intermediates)

*Вдохновение:* [Serde] и [miniserde]

{{#quiz ../quizzes/ch17-05-design-challenge-intermediates.toml}}

[Serde]: https://docs.rs/serde/1.0.188/serde/trait.Serialize.html
[miniserde]: https://docs.rs/miniserde/0.1.34/miniserde/trait.Serialize.html
