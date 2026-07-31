## Комментарии

Все программисты стремятся сделать свой код понятным, но иногда требуются дополнительные пояснения. В таких случаях программисты оставляют в исходном коде _комментарии_, которые компилятор игнорирует, но люди, читающие исходный код, могут найти их полезными.

Вот простой комментарий:

```rust
// hello, world
```

В Rust идиоматический стиль комментариев начинается с двух косых черт, и комментарий продолжается до конца строки. Для комментариев, выходящих за пределы одной строки, вам нужно включать `//` на каждой строке, например:

```rust
// So we're doing something complicated here, long enough that we need
// multiple lines of comments to do it! Whew! Hopefully, this comment will
// explain what's going on.
```

Или вы можете использовать многострочный синтаксис комментариев с `/*` и `*/`:

```rust
/* So we're doing something complicated here, long enough that we need
   multiple lines of comments to do it! Whew! Hopefully, this comment will
   explain what's going on. */
```

Комментарии также можно размещать в конце строк, содержащих код:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-24-comments-end-of-line/src/main.rs}}
```

Но чаще всего вы будете видеть их в таком формате: комментарий на отдельной строке над кодом, который он поясняет:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-25-comments-above-line/src/main.rs}}
```

В Rust также есть ещё один вид комментариев — документационные комментарии, которые мы обсудим в разделе [«Публикация крейта на Crates.io»][publishing]<!-- ignore --> Главы 14.

[publishing]: ch14-02-publishing-to-crates-io.html
