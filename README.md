# Язык программирования Rust

![Build Status](https://github.com/rust-lang/book/workflows/CI/badge.svg)

> **⚠️ Внимание:** это автоматический перевод книги «The Rust Programming Language» — экспериментальной интерактивной версии с квизами, — выполненный языковой моделью (LLM). Качество перевода не проверялось: возможны ошибки, неточности, стилистические огрехи и пропущенные фрагменты. Этот перевод не является официальным.

Этот репозиторий содержит исходники книги «The Rust Programming Language», а именно экспериментальную ветку, которая поддерживает интерактивные возможности, такие как квизы.

**Если вы обнаружили проблему на <https://rust-book.cs.brown.edu/>, пожалуйста, сообщайте о ней в ЭТОТ репозиторий, а не куда-либо ещё.**

[Книга также доступна в бумажном виде от No Starch Press][nostarch].

[nostarch]: https://nostarch.com/rust-programming-language-2nd-edition

Вы также можете читать книгу бесплатно в интернете. Смотрите книгу в составе последних [stable], [beta] или [nightly] выпусков Rust. Имейте в виду, что проблемы в этих версиях могут быть уже исправлены в этом репозитории, так как эти выпуски обновляются реже.

[stable]: https://doc.rust-lang.org/stable/book/
[beta]: https://doc.rust-lang.org/beta/book/
[nightly]: https://doc.rust-lang.org/nightly/book/

Смотрите [releases], чтобы скачать только код всех листингов, приведённых в книге.

[releases]: https://github.com/rust-lang/book/releases

## Требования

Для сборки книги нужен [mdBook], желательно та же версия, которую rust-lang/rust использует в [этом файле][rust-mdbook]. Чтобы установить его:

[mdBook]: https://github.com/rust-lang/mdBook
[rust-mdbook]: https://github.com/rust-lang/rust/blob/HEAD/src/tools/rustbook/Cargo.toml

```bash
$ cargo install mdbook --locked --version <номер_версии>
```

Эта ветка также требует несколько препроцессоров mdBook для поддержки наших экспериментальных расширений. Следуйте инструкциям по установке по каждой ссылке ниже.

* `mdbook-aquascope`: <https://github.com/cognitive-engineering-lab/aquascope#installation>
* `mdbook-quiz`: <https://github.com/cognitive-engineering-lab/mdbook-quiz#installation>

Установите ту же версию каждого препроцессора, что и [в CI](https://github.com/cognitive-engineering-lab/rust-book/blob/main/.github/workflows/main.yml).

Наконец, вам понадобится [pnpm](https://pnpm.io/installation).

Книга также использует два плагина mdBook, которые являются частью этого репозитория. Если вы их не установите, при сборке будут появляться предупреждения, а вывод будет выглядеть некорректно, но собрать книгу всё равно *можно*. Чтобы использовать плагины, выполните:

```bash
$ cargo install --locked --path packages/mdbook-trpl-listing
$ cargo install --locked --path packages/mdbook-trpl-note
```

## Сборка

### С помощью cargo-make

Если у вас установлен [`cargo-make`], выполните:

```bash
$ cargo make build
```

### Без cargo-make

Сначала соберите JavaScript-расширения.

```bash
$ cd js-extensions
$ pnpm init-repo
$ cd ..
```

Затем соберите книгу:

```bash
$ mdbook build
```

### Результат

Результат будет находиться в подкаталоге `book`. Чтобы посмотреть его, откройте его в своём браузере.

_Firefox:_
```bash
$ firefox book/index.html                       # Linux
$ open -a "Firefox" book/index.html             # OS X
$ Start-Process "firefox.exe" .\book\index.html # Windows (PowerShell)
$ start firefox.exe .\book\index.html           # Windows (Cmd)
```

_Chrome:_
```bash
$ google-chrome book/index.html                 # Linux
$ open -a "Google Chrome" book/index.html       # OS X
$ Start-Process "chrome.exe" .\book\index.html  # Windows (PowerShell)
$ start chrome.exe .\book\index.html            # Windows (Cmd)
```

Для запуска тестов:

```bash
$ cd packages/trpl
$ mdbook test --library-path packages/trpl/target/debug/deps
```

## Размещение на GitHub Pages

Собранная книга — это обычная статическая папка `book/`, поэтому её можно выложить на GitHub Pages любым удобным способом. Проще всего сделать это через GitHub Actions: рабочий процесс собирает книгу и публикует её в ветке `gh-pages` (или на `pages`).

## Участие

Мы будем рады вашей помощи! Смотрите [CONTRIBUTING.md][contrib], чтобы узнать о видах вклада, которые мы ищем.

[contrib]: https://github.com/rust-lang/book/blob/main/CONTRIBUTING.md

Поскольку книга [печатается][nostarch], и мы хотим по возможности держать онлайн-версию близкой к печатной, на обработку вашего issue или pull request может уйти больше времени, чем вы привыкли.

До сих пор мы проводили крупную ревизию в связи с [выпусками Rust](https://doc.rust-lang.org/edition-guide/). Между этими крупными ревизиями мы будем только исправлять ошибки. Если ваш issue или pull request не является строгим исправлением ошибки, он может ждать до следующей крупной ревизии: рассчитывайте на срок от месяцев до лет. Спасибо за терпение!

### Переводы

Мы будем рады помощи с переводом книги! Смотрите метку [Translations], чтобы присоединиться к текущим усилиям. Откройте новый issue, чтобы начать работу над новым языком! Мы ждём [поддержки mdbook] для нескольких языков, прежде чем вливать переводы, но вы можете начинать уже сейчас!

[Translations]: https://github.com/rust-lang/book/issues?q=is%3Aopen+is%3Aissue+label%3ATranslations
[mdbook support]: https://github.com/rust-lang/mdBook/issues/5

## Проверка орфографии

Чтобы проверить исходные файлы на орфографические ошибки, используйте скрипт `spellcheck.sh` из каталога `ci`. Он требует словарь допустимых слов, который находится в `ci/dictionary.txt`. Если скрипт выдаёт ложное срабатывание (например, вы использовали слово `BTreeMap`, которое скрипт считает недопустимым), добавьте это слово в `ci/dictionary.txt` (сохраняйте отсортированный порядок для единообразия).

[`cargo-make`]: https://github.com/sagiegurari/cargo-make
