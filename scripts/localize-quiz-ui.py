#!/usr/bin/env python3
"""Localize the mdbook-quiz frontend UI strings to Russian.

mdbook-quiz 0.5.0 hardcodes English UI strings in its JS bundle
(quiz-embed.iife.js), and its Tracing question type always renders the
English prompt "Determine whether the program will pass the compiler...".
This script rewrites the built bundle in `book/quiz/quiz-embed.iife.js`
so every user-visible quiz UI string is in Russian.

Run after `mdbook build`. The bundle is regenerated on each build, so this
must run every time.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUNDLE = ROOT / "book" / "quiz" / "quiz-embed.iife.js"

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
    ('"Write the program\'s stdout here..."', '"Запишите здесь stdout программы..."', 1),
    ('"Write your answer here..."', '"Напишите здесь ваш ответ..."', 2),
    ('"Question "', '"Вопрос "', 3),
    (',"Question"," "', ',"Вопрос"," "', 1),
    ('" question",t.questions.length>1&&"s"', '" вопрос(ов)"', 1),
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
]


def main() -> int:
    if not BUNDLE.exists():
        print(f"error: {BUNDLE} not found. Run `mdbook build` first.", file=sys.stderr)
        return 1

    text = BUNDLE.read_text(encoding="utf-8")
    failed = []
    for old, new, expected in REPLACEMENTS:
        count = text.count(old)
        if count != expected:
            failed.append((old[:80], expected, count))
            continue
        text = text.replace(old, new)

    if failed:
        print("FAILED to apply (expected/actual):", file=sys.stderr)
        for old, exp, act in failed:
            print(f"  expected {exp}, got {act}: {old!r}", file=sys.stderr)
        return 1

    BUNDLE.write_text(text, encoding="utf-8")
    print(f"localized quiz UI strings in {BUNDLE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
