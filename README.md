# Язык программирования Rust

Русский перевод интерактивной редакции книги «The Rust Programming Language» — с квизами и визуализацией владения.

Читать: **<https://ttempaa.github.io/rust-book-interactive-ru/>**

> [!NOTE]
> Перевод сделан с помощью языковой модели и не является официальным.

## На чём основано

Оригинал книги: [rust-lang/book](https://github.com/rust-lang/book). Исследователи из Брауновского университета сделали его интерактивную редакцию ([cognitive-engineering-lab/rust-book](https://github.com/cognitive-engineering-lab/rust-book)). Русский перевод: [kucer0043/rust-book-interactive-ru](https://github.com/kucer0043/rust-book-interactive-ru). В этом репозитории его доработанная версия.

## Что изменено относительно перевода

- Текст сверен с оригиналом и подтянут до его состояния на 19 ноября 2026 года: исправлены ошибки перевода, неверные номера глав и листингов, восстановлены пропущенные абзацы.
- Единая терминология: «трейт», «владение», «заимствование», «время жизни»; borrow checker латиницей.
- Переведены оставшиеся на английском подписи листингов и рисунков.
- Исправлены внутренние ссылки-якоря.
- Русский поиск: индексация русских слов, русские сообщения и склонения, горячие клавиши в русской раскладке.
- Переведён интерфейс книги: оглавление, темы, кнопки в блоках кода, подсказки Ferris, квизы.
- Исправлены квизы и вставки Aquascope на русских страницах.
- Ссылки на Википедию ведут на русский раздел.

## Сборка

Нужны [mdBook], [pnpm] и два препроцессора: [mdbook-aquascope] и [mdbook-quiz]. Версии указаны в [`.github/workflows/main.yml`](.github/workflows/main.yml); там же тулчейн Rust, которым собираются листинги.

[mdBook]: https://github.com/rust-lang/mdBook
[pnpm]: https://pnpm.io/installation
[mdbook-aquascope]: https://github.com/cognitive-engineering-lab/aquascope#installation
[mdbook-quiz]: https://github.com/cognitive-engineering-lab/mdbook-quiz#installation

```bash
cd js-extensions && pnpm init-repo && cd ..
cargo install --locked --path packages/mdbook-trpl-listing
cargo install --locked --path packages/mdbook-trpl-note
mdbook build
python3 scripts/localize.py
```

Скрипт в последней команде правит собранный сайт в `book/` и не рассчитан на повторный запуск, поэтому перед новой сборкой удаляйте каталог.

## Деплой

При пуше в `main` GitHub Actions собирает книгу теми же шагами и публикует результат в ветку `gh-pages`, откуда её раздаёт GitHub Pages.
