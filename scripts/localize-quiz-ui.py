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
  `book/*.html` page that embeds aquascope with non-ASCII code.

The book is regenerated on every build, so this must run every time.
"""

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOOK = ROOT / "book"
QUIZ_BUNDLE = BOOK / "quiz" / "quiz-embed.iife.js"
QUIZ_STYLES = BOOK / "quiz" / "style.css"
AQUASCOPE_BUNDLE = BOOK / "aquascope" / "embed.iife.js"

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

AQUASCOPE_EMBED = re.compile(r'<div class="aquascope-embed" ([^>]*)>')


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


def main() -> int:
    if not QUIZ_BUNDLE.exists():
        print(f"error: {QUIZ_BUNDLE} not found. Run `mdbook build` first.", file=sys.stderr)
        return 1

    ok = rewrite_file(QUIZ_BUNDLE, REPLACEMENTS, "quiz UI strings")
    ok = rewrite_file(QUIZ_STYLES, QUIZ_CSS_REPLACEMENTS, "quiz styles") and ok
    ok = rewrite_file(AQUASCOPE_BUNDLE, AQUASCOPE_REPLACEMENTS, "aquascope memory headers") and ok
    if not ok:
        # The page fixups below are not idempotent, so they must only run on a
        # book that has not been patched yet.
        return 1

    pages = 0
    embeds = 0
    for page in sorted(BOOK.glob("*.html")):
        text, changed = fix_state_locations(page.read_text(encoding="utf-8"), page.name)
        if changed:
            page.write_text(text, encoding="utf-8")
            pages += 1
            embeds += changed
    print(f"aquascope mark positions: fixed {embeds} embeds on {pages} pages")

    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
