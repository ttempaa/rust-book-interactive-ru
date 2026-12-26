#!/usr/bin/env python3
"""Post-build fixes for the Russian translation. Run after `mdbook build`.

mdbook-quiz 0.5.0 and mdbook-aquascope 0.4.0 hardcode their UI strings in
English. On top of that, mdbook-aquascope records interpreter mark positions
as byte offsets into the code, while the frontend reads them as character
indices, so any non-ASCII comment shifts every mark after it.

This script patches the built book in place:

* quiz UI strings -> Russian, in `book/quiz/quiz-embed.iife.js` and `book/quiz/style.css`;
* aquascope memory headers Stack/Heap -> Стек/Куча, in `book/aquascope/embed.iife.js`;
* interpreter mark positions recomputed as character indices, on every
  `book/*.html` page that embeds aquascope with non-ASCII code;
* search index rebuilt with Russian words, which mdBook drops on the way,
  and search UI strings -> Russian, in `book/searchindex-*.js`,
  `book/searcher-*.js`, `book/book-*.js` and on every `book/*.html` page;
* the rest of the book chrome (navigation, contents, theme, print), the code
  block buttons and the ferris tooltips -> Russian.

The book is regenerated on every build, so this must run every time.
"""

import html
import json
import re
import sys
import unicodedata
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOOK = ROOT / "book"
QUIZ_BUNDLE = BOOK / "quiz" / "quiz-embed.iife.js"
QUIZ_STYLES = BOOK / "quiz" / "style.css"
AQUASCOPE_BUNDLE = BOOK / "aquascope" / "embed.iife.js"
SEARCH_INDEX_GLOB = "searchindex-*.js"
SEARCHER_GLOB = "searcher-*.js"
BOOK_SCRIPT_GLOB = "book-*.js"

NBSP = "\xa0"

# (exact old string, exact new string, expected count)
REPLACEMENTS = [
    (
        "Determine whether the program will pass the compiler. If it passes, "
        'write the expected output of the program if it were executed."',
        "Определите, пройдёт ли программа компиляцию. Если пройдёт, "
        'напишите ожидаемый вывод программы при её выполнении."',
        1,
    ),
    ('"This program:"', '"Эта программа:"', 1),
    ('"DOES compile"', '"КОМПИЛИРУЕТСЯ"', 1),
    ('},"OR"', '},"ИЛИ"', 1),
    ('"does NOT compile"', '"НЕ компилируется"', 1),
    ('"Write the program\'s stdout here..."', '"Запишите здесь вывод программы..."', 1),
    ('"Write your answer here..."', '"Напишите здесь ваш ответ..."', 2),
    ('"Question "', '"Вопрос "', 3),
    (',"Question"," "', ',"Вопрос"," "', 1),
    (
        '" question",t.questions.length>1&&"s"',
        # The bundle renders "<n> question(s)"; pick the Russian form for <n>.
        '" ",(n=>n%10===1&&n%100!==11?"вопрос":'
        'n%10>=2&&n%10<=4&&(n%100<10||n%100>=20)?"вопроса":"вопросов")(t.questions.length)',
        1,
    ),
    ('"Response"', '"Ответ"', 1),
    ('},"Submit")', '},"Отправить")', 1),
    (
        f'"In 1-2 sentences, please explain why you picked this answer. {NBSP}{NBSP}"',
        f'"В 1-2 предложениях объясните, почему вы выбрали этот ответ. {NBSP}{NBSP}"',
        1,
    ),
    ('title:"Explanation"', 'title:"Объяснение"', 1),
    (
        '" has multiple parts."',
        '" состоит из нескольких частей."',
        1,
    ),
    (
        '" The box below contains the shared context for each part."',
        '" В поле ниже находится общий контекст для каждой части."',
        1,
    ),
    ('"Return to question context "', '"Вернуться к контексту вопроса "', 1),
    ('"You answered:"', '"Вы ответили:"', 1),
    ('"The correct answer is:"', '"Правильный ответ:"', 1),
    ("**Context**:\n", "**Контекст**:\n", 1),
    (
        '"You can either"," ",Se.createElement("button",{type:"button",onClick:t},"retry the quiz"),'
        '" ","or"," ",Se.createElement("button",{type:"button",onClick:s},"see the correct answers"),"."',
        '"Вы можете либо"," ",Se.createElement("button",{type:"button",onClick:t},"пройти квиз заново"),'
        '" ","или"," ",Se.createElement("button",{type:"button",onClick:s},"посмотреть правильные ответы"),"."',
        1,
    ),
    ('"Answer Review"', '"Просмотр ответов"', 1),
    ('"You answered"', '"Вы правильно ответили на"', 1),
    ('"questions correctly."', '"вопросов."', 1),
    ('||"Quiz"', '||"Квиз"', 1),
    ('"Why is this quiz fullscreen?"', '"Почему этот квиз открывается на весь экран?"', 1),
    (
        '"We want to know how much you are learning that can be recalled without assistance. '
        'Please complete the quiz without re-reading the text, e.g. by opening it in another tab."',
        '"Мы хотим понять, сколько из изученного вы можете вспомнить без подсказок. '
        'Пожалуйста, пройдите квиз, не перечитывая текст — например, открыв его в другой вкладке."',
        1,
    ),
    ('"Report a bug in this question"', '"Сообщить об ошибке в этом вопросе"', 1),
    ('"Report a bug"', '"Сообщить об ошибке"', 1),
    (
        '"If you found an issue in this question (e.g. a typo or an incorrect answer), '
        'please describe the issue and report it:"',
        '"Если вы нашли ошибку в этом вопросе (например, опечатку или неверный ответ), '
        'пожалуйста, опишите проблему и сообщите о ней:"',
        1,
    ),
    ('"Bug feedback"', '"Отзыв об ошибке"', 1),
    ('"Submit bug feedback"', '"Отправить отзыв об ошибке"', 1),
    (
        "\nNormally, we only observe *whether* readers get a question correct or incorrect. "
        "\nThis explanation helps us understand *why* a reader answers a particular way, so "
        "\nwe can better improve the surrounding text.\n",
        "\nОбычно мы видим только *правильно* ли читатель ответил на вопрос. "
        "\nЭто объяснение помогает нам понять, *почему* читатель отвечает тем или иным образом, "
        "\nчтобы мы могли улучшить окружающий текст.\n",
        1,
    ),
    ('"QUIZ FORMAT ERROR: unknown question type "', '"ОШИБКА ФОРМАТА КВИЗА: неизвестный тип вопроса "', 1),
    ('onClick:Cl(()=>{i.started=!0})},"Start")', 'onClick:Cl(()=>{i.started=!0})},"Начать")', 1),
    ('"The output of this program will be:"', '"Вывод этой программы будет:"', 2),
    (
        '"This program"," ",Se.createElement("strong",null,e.doesCompile?"does":"does not")," compile.")',
        '"Эта программа"," ",Se.createElement("strong",null,e.doesCompile?"компилируется":"не компилируется"),".")',
        1,
    ),
    # A bare <input type="submit"> is labelled by the browser, in its own language.
    (
        'Se.createElement("input",{type:"submit"})',
        'Se.createElement("input",{type:"submit",value:"Отправить"})',
        1,
    ),
    (
        '{type:"submit","aria-label":',
        '{type:"submit",value:"Отправить","aria-label":',
        1,
    ),
]

QUIZ_CSS_REPLACEMENTS = [
    ('content:"✓ Correct"', 'content:"✓ Правильно"', 1),
    ('content:"✗ Incorrect"', 'content:"✗ Неправильно"', 1),
]

AQUASCOPE_REPLACEMENTS = [
    (
        'React.createElement(Header, { className: "memory-header" }, "Stack")',
        'React.createElement(Header, { className: "memory-header" }, "Стек")',
        1,
    ),
    (
        'React.createElement(Header, { className: "memory-header" }, "Heap")',
        'React.createElement(Header, { className: "memory-header" }, "Куча")',
        1,
    ),
]

SEARCH_PAGE_REPLACEMENTS = [
    ('placeholder="Search this book ..."', 'placeholder="Поиск по книге…"', 1),
    ('title="Search (`/`)"', 'title="Поиск (`/`)"', 1),
    ('aria-label="Toggle Searchbar"', 'aria-label="Показать или скрыть поиск"', 1),
    ('<h2 class="mdbook-help-title">Keyboard shortcuts</h2>',
     '<h2 class="mdbook-help-title">Горячие клавиши</h2>', 1),
    ('<p>Press <kbd>←</kbd> or <kbd>→</kbd> to navigate between chapters</p>',
     '<p>Нажмите <kbd>←</kbd> или <kbd>→</kbd>, чтобы перейти к соседней главе</p>', 1),
    ('<p>Press <kbd>S</kbd> or <kbd>/</kbd> to search in the book</p>',
     '<p>Нажмите <kbd>S</kbd> или <kbd>/</kbd> для поиска по книге</p>', 1),
    ('<p>Press <kbd>?</kbd> to show this help</p>',
     '<p>Нажмите <kbd>?</kbd>, чтобы показать эту справку</p>', 1),
    ('<p>Press <kbd>Esc</kbd> to hide this help</p>',
     '<p>Нажмите <kbd>Esc</kbd>, чтобы скрыть эту справку</p>', 1),
]

# Search is configured with `use-boolean-and`, so a query like "что такое
# владение" finds nothing unless the function words are dropped.
RUSSIAN_STOPWORDS = [
    "а", "без", "более", "бы", "был", "была", "были", "было", "быть", "в",
    "вам", "вас", "весь", "во", "вот", "все", "всё", "вы", "да", "для",
    "до", "его", "ее", "её", "ей", "ему", "если", "же", "за", "и", "из",
    "или", "им", "их", "к", "как", "когда", "ко", "кто", "ли", "либо", "на",
    "нам", "нас", "не", "него", "ней", "нет", "ни", "но", "ну", "о", "об",
    "он", "она", "они", "оно", "от", "по", "под", "при", "про", "с", "сам",
    "со", "так", "также", "те", "тем", "то", "того", "той", "том", "тот",
    "ту", "ты", "у", "уже", "хотя", "чего", "чем", "что", "чтобы", "это",
    "эти", "этим", "этот", "эту", "я",
]

# Replace every occurrence: the number of navigation buttons varies per page.
CHROME_REPLACEMENTS = [
    ('aria-label="Table of contents"', 'aria-label="Оглавление"'),
    ('title="Toggle Table of Contents"', 'title="Показать или скрыть оглавление"'),
    ('aria-label="Toggle Table of Contents"', 'aria-label="Показать или скрыть оглавление"'),
    ('title="Change theme"', 'title="Сменить тему"'),
    ('aria-label="Change theme"', 'aria-label="Сменить тему"'),
    ('aria-label="Themes"', 'aria-label="Темы"'),
    ('title="Print this book"', 'title="Распечатать книгу"'),
    ('aria-label="Print this book"', 'aria-label="Распечатать книгу"'),
    ('title="Git repository"', 'title="Репозиторий на GitHub"'),
    ('aria-label="Git repository"', 'aria-label="Репозиторий на GitHub"'),
    ('aria-label="Page navigation"', 'aria-label="Навигация по главам"'),
    ('title="Previous chapter"', 'title="Предыдущая глава"'),
    ('aria-label="Previous chapter"', 'aria-label="Предыдущая глава"'),
    ('title="Next chapter"', 'title="Следующая глава"'),
    ('aria-label="Next chapter"', 'aria-label="Следующая глава"'),
]

# The button title is also used as its state: it is compared and assigned as-is.
BOOK_SCRIPT_REPLACEMENTS = [
    ('Show hidden lines', 'Показать скрытые строки', 4),
    ("'Hide lines'", "'Скрыть строки'", 2),
    ('Copy to clipboard', 'Копировать в буфер обмена', 2),
    ('Copied!', 'Скопировано!', 1),
    ('Clipboard error!', 'Не удалось скопировать', 1),
    ('Run this code', 'Запустить этот код', 1),
    ('Undo changes', 'Отменить изменения', 1),
    ('No output', 'Нет вывода', 1),
]

FERRIS_GLOB = "ferris-*.js"
FERRIS_REPLACEMENTS = [
    ('This code does not compile!', 'Этот код не компилируется!', 1),
    ('This code panics!', 'Этот код паникует!', 1),
    (
        'This code does not produce the desired behavior.',
        'Этот код работает не так, как нужно.',
        1,
    ),
]

# elasticlunr (the search engine behind mdBook) is made for English: its
# trimmer cuts a token down to nothing unless it begins and ends with an
# ASCII letter, and its stopword list knows no Russian.
# elasticlunr (the search engine behind mdBook) is made for English: its
# trimmer cuts a token down to nothing unless it begins and ends with an
# ASCII letter, and its stopword list knows no Russian.
SEARCHER_INIT = "        searchindex = elasticlunr.Index.load(config.index);"
SEARCHER_INIT_RU = (
    "        elasticlunr.addStopWords("
    + json.dumps(RUSSIAN_STOPWORDS, ensure_ascii=False)
    + ");\n"
    + """        function unicodeTrimmer(token) {
            return token.replace(/^[^\\p{L}\\p{N}_]+/u, "").replace(/[^\\p{L}\\p{N}_]+$/u, "");
        }
        elasticlunr.Pipeline.registerFunction(unicodeTrimmer, "unicodeTrimmer");
        searchindex = elasticlunr.Index.load(config.index);
        searchindex.pipeline.reset();
        searchindex.pipeline.add(unicodeTrimmer, elasticlunr.stopWordFilter, elasticlunr.stemmer);"""
)

SEARCHER_REPLACEMENTS = [
    (SEARCHER_INIT, SEARCHER_INIT_RU, 1),
    (
        """    function formatSearchMetric(count, searchterm) {
        if (count === 1) {
            return count + ' search result for \\'' + searchterm + '\\':';
        } else if (count === 0) {
            return 'No search results for \\'' + searchterm + '\\'.';
        } else {
            return count + ' search results for \\'' + searchterm + '\\':';
        }
    }""",
        """    function formatSearchMetric(count, searchterm) {
        const last = count % 10;
        const noun = count === 1 ? 'результат'
            : last >= 2 && last <= 4 && (count < 12 || count > 14) ? 'результата' : 'результатов';
        if (count === 0) {
            return 'Ничего не найдено по запросу «' + searchterm + '».';
        }
        return count + ' ' + noun + ' по запросу «' + searchterm + '»:';
    }""",
        1,
    ),
    ('aria-label="Search Result Teaser"', 'aria-label="Фрагмент страницы"', 1),
    # `e.key` is layout-dependent: on a Russian layout the same keys give "ы" and ".".
    (
        "        } else if (!hasFocus() && (e.key === 's' || e.key === '/')) {",
        "        } else if (!hasFocus() && (e.key === 's' || e.key === '/'\n"
        "                               || e.code === 'KeyS' || e.code === 'Slash')) {",
        1,
    ),
]

AQUASCOPE_EMBED = re.compile(r'<div class="aquascope-embed" ([^>]*)>')

# What elasticlunr's trimmer keeps: ASCII letters, digits and the underscore.
ASCII_TRIM = re.compile(r"^[^0-9A-Za-z_]+|[^0-9A-Za-z_]+$")
SEARCH_INDEX_FIELDS = ("body", "breadcrumbs", "title")
SECTION_HEADING_TAGS = ("h1", "h2", "h3")
IGNORED_TAGS = ("script", "style", "noscript")


def rewrite_file(path: Path, replacements, note: str) -> bool:
    """Apply every replacement exactly once; report the ones that do not match."""
    text = path.read_text(encoding="utf-8")
    failed = []
    for old, new, expected in replacements:
        count = text.count(old)
        if count != expected:
            failed.append((old[:80], expected, count))
            continue
        text = text.replace(old, new)

    if failed:
        print(f"FAILED to apply {note} (expected/actual):", file=sys.stderr)
        for old, exp, act in failed:
            print(f"  expected {exp}, got {act}: {old!r}", file=sys.stderr)
        return False

    path.write_text(text, encoding="utf-8")
    print(f"{note}: done in {path}")
    return True


def fix_state_locations(text: str, fname: str) -> tuple[str, int]:
    """mdbook-aquascope stores interpreter mark positions as byte offsets into the
    code, while the frontend reads them as character indices. Recompute them."""
    out, pos, changed = [], 0, 0
    for m in AQUASCOPE_EMBED.finditer(text):
        tag = m.group(0)
        attrs = dict(re.findall(r'(data-[\w-]+)="([^"]*)"', m.group(1)))
        if "data-code" not in attrs or "data-annotations" not in attrs:
            continue
        code = json.loads(html.unescape(attrs["data-code"]))
        ann = json.loads(html.unescape(attrs["data-annotations"]))
        locs = (ann.get("interp") or {}).get("state_locations") or []
        if not locs or code.isascii():
            continue
        raw = code.encode()
        try:
            new_locs = [len(raw[:v].decode()) for v in locs]
        except UnicodeDecodeError:
            # Already character indices (the page has been patched before).
            continue
        if new_locs == locs:
            continue
        ann["interp"]["state_locations"] = new_locs
        enc = html.escape(
            json.dumps(ann, ensure_ascii=False, separators=(",", ":")), quote=True
        )
        old_attr = f'data-annotations="{attrs["data-annotations"]}"'
        out.append(text[pos : m.start()])
        out.append(tag.replace(old_attr, f'data-annotations="{enc}"'))
        pos = m.end()
        changed += 1
    out.append(text[pos:])
    return "".join(out), changed


def load_search_index(text: str) -> dict:
    prefix = "JSON.parse('"
    start = text.index(prefix) + len(prefix)
    literal = text[start : text.rindex("')")]
    escapes = {m.group(1) for m in re.finditer(r"\\(.)", literal)}
    if escapes - set("\\'\""):
        raise ValueError(f"unexpected escapes in the search index literal: {escapes}")
    return json.loads(re.sub(r"\\(.)", r"\1", literal))


def dump_search_index(data: dict, original: str) -> str:
    encoded = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    # Same escaping as mdBook's own: the literal is single-quoted, so double
    # quotes go in as they are.
    for ch in ("\\", "'"):
        encoded = encoded.replace(ch, "\\" + ch)
    head = original[: original.index("JSON.parse('") + len("JSON.parse('")]
    return head + encoded + "'));"


def is_word_char(ch: str) -> bool:
    return ch == "_" or unicodedata.category(ch)[0] in "LN"


def trim_token(token: str) -> str:
    start, end = 0, len(token)
    while start < end and not is_word_char(token[start]):
        start += 1
    while end > start and not is_word_char(token[end - 1]):
        end -= 1
    return token[start:end]


def russian_tokens(text: str) -> list[str]:
    """Tokens that the English pipeline dropped: no ASCII letter at either end."""
    kept = []
    for token in text.lower().replace("-", " ").split():
        if ASCII_TRIM.sub("", token):
            continue
        token = trim_token(token)
        if token and token not in RUSSIAN_STOPWORDS:
            kept.append(token)
    return kept


class SectionText(HTMLParser):
    """Collects the text of every heading section on a page, keyed by the
    heading id. mdBook makes a document for each heading down to level 3, with
    everything up to the next such heading; deeper headings belong to it too."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.sections: dict[str, list[str]] = {}
        self.anchor = ""
        self.ignored = 0

    def handle_starttag(self, tag, attrs):
        if tag in IGNORED_TAGS:
            self.ignored += 1
        elif tag in SECTION_HEADING_TAGS and "id" in dict(attrs):
            self.anchor = dict(attrs)["id"]
            self.sections.setdefault(self.anchor, [])

    def handle_endtag(self, tag):
        if tag in IGNORED_TAGS:
            self.ignored -= 1

    def handle_data(self, data):
        if self.anchor and not self.ignored:
            self.sections[self.anchor].append(data)


def section_bodies(data: dict, pages) -> list[str]:
    """Full section text for every search document, in index order. The index
    itself stores only a teaser of each section."""
    sections: dict[str, str] = {}
    # `print.html` carries the whole book and is not among the documents.
    wanted = {url.partition("#")[0] for url in data["doc_urls"]}
    for page in pages:
        if page.name not in wanted:
            continue
        html_text = page.read_text(encoding="utf-8")
        parser = SectionText()
        parser.feed(html_text[html_text.index("<main>") : html_text.index("</main>")])
        for anchor, chunks in parser.sections.items():
            sections[f"{page.name}#{anchor}"] = " ".join(chunks)
    missing = []
    bodies = []
    for url in data["doc_urls"]:
        if url in sections:
            bodies.append(sections[url])
        else:
            bodies.append("")
            missing.append(url)
    if missing:
        print(f"warning: no section text for {missing}", file=sys.stderr)
    return bodies


def rebuild_search_index(data: dict, pages) -> tuple[dict, int]:
    """Add the dropped Russian words to the inverted index, keeping every term
    that is already there."""
    index = data["index"]
    docs = index["documentStore"]["docs"]
    bodies = section_bodies(data, pages)
    added = 0
    for field in SEARCH_INDEX_FIELDS:
        # term -> {doc ref -> term frequency}
        terms: dict[str, dict[str, int]] = {}

        def collect(node, prefix):
            for key, child in node.items():
                if key == "docs":
                    if prefix:
                        terms[prefix] = dict(child)
                elif key != "df":
                    collect(child, prefix + key)

        collect(index["index"][field]["root"], "")
        existing = len(terms)
        for ref, doc in docs.items():
            text = bodies[int(ref)] if field == "body" else doc[field]
            new = russian_tokens(text)
            index["documentStore"]["docInfo"][ref][field] += len(new)
            for token in new:
                hits = terms.setdefault(token, {})
                hits[ref] = hits.get(ref, 0) + 1
        added += len(terms) - existing
        root = {"df": 0, "docs": {}}
        for term, hits in sorted(terms.items()):
            node = root
            for ch in term:
                node = node.setdefault(ch, {})
                if "df" not in node:
                    node.update(df=0, docs={})
            node["df"] = len(hits)
            node["docs"] = hits
        index["index"][field]["root"] = root
    return data, added


def localize_page(text: str):
    if 'aria-label="Table of contents"' not in text:
        return text, []
    failed = []
    for old, new, expected in SEARCH_PAGE_REPLACEMENTS:
        count = text.count(old)
        if count != expected:
            failed.append((old[:80], expected, count))
            continue
        text = text.replace(old, new)
    for old, new in CHROME_REPLACEMENTS:
        text = text.replace(old, new)
    return text, failed


def main() -> int:
    if not QUIZ_BUNDLE.exists():
        print(f"error: {QUIZ_BUNDLE} not found. Run `mdbook build` first.", file=sys.stderr)
        return 1

    ok = rewrite_file(QUIZ_BUNDLE, REPLACEMENTS, "quiz UI strings")
    ok = rewrite_file(QUIZ_STYLES, QUIZ_CSS_REPLACEMENTS, "quiz styles") and ok
    ok = rewrite_file(AQUASCOPE_BUNDLE, AQUASCOPE_REPLACEMENTS, "aquascope memory headers") and ok
    searchers = sorted(BOOK.glob(SEARCHER_GLOB))
    search_indexes = sorted(BOOK.glob(SEARCH_INDEX_GLOB))
    book_scripts = sorted(BOOK.glob(BOOK_SCRIPT_GLOB))
    ferris = sorted(BOOK.glob(FERRIS_GLOB))
    if any(len(matches) != 1 for matches in (book_scripts, ferris, searchers, search_indexes)):
        print(
            f"error: expected one {BOOK_SCRIPT_GLOB}, one {FERRIS_GLOB}, one {SEARCHER_GLOB} "
            f"and one {SEARCH_INDEX_GLOB} in {BOOK}",
            file=sys.stderr,
        )
        return 1
    ok = rewrite_file(searchers[0], SEARCHER_REPLACEMENTS, "search UI strings") and ok
    ok = rewrite_file(book_scripts[0], BOOK_SCRIPT_REPLACEMENTS, "book UI strings") and ok
    ok = rewrite_file(ferris[0], FERRIS_REPLACEMENTS, "ferris titles") and ok
    if not ok:
        # The page fixups below are not idempotent, so they must only run on a
        # book that has not been patched yet.
        return 1

    pages = 0
    embeds = 0
    localized_pages = 0
    for page in sorted(BOOK.glob("*.html")):
        text = page.read_text(encoding="utf-8")
        fixed, changed = fix_state_locations(text, page.name)
        localized, failed = localize_page(fixed)
        if failed:
            print(f"FAILED to localize UI strings in {page.name} (expected/actual):", file=sys.stderr)
            for old, exp, act in failed:
                print(f"  expected {exp}, got {act}: {old!r}", file=sys.stderr)
            ok = False
        if changed or localized != text:
            page.write_text(localized, encoding="utf-8")
        pages += bool(changed)
        embeds += changed
        localized_pages += localized != fixed
    print(f"aquascope mark positions: fixed {embeds} embeds on {pages} pages")
    print(f"UI strings: localized on {localized_pages} pages")
    if not ok:
        return 1

    original = search_indexes[0].read_text(encoding="utf-8")
    data, added = rebuild_search_index(load_search_index(original), sorted(BOOK.glob("*.html")))
    search_indexes[0].write_text(dump_search_index(data, original), encoding="utf-8")
    print(f"search index: added {added} Russian terms in {search_indexes[0].name}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
