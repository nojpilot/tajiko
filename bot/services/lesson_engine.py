from __future__ import annotations

from bot.models import Lesson


def format_lesson_intro(lesson: Lesson) -> str:
    return (
        f"Урок {lesson.id}: {lesson.title}\n"
        f"Цель: {lesson.goal}\n\n"
        f"Теория: {lesson.theory}"
    )


def format_examples(lesson: Lesson) -> str:
    lines = ["Примеры:"]
    for ex in lesson.examples:
        tg = ex.get("tg", "")
        ru = ex.get("ru", "")
        lines.append(f"- {tg} — {ru}")
    return "\n".join(lines)


def format_dialogue(lesson: Lesson) -> str:
    dialog = lesson.dialogue or {}
    title = dialog.get("title", "Диалог")
    lines = [title + ":"]
    for line in dialog.get("lines", []):
        tg = line.get("tg", "")
        ru = line.get("ru", "")
        lines.append(f"{tg} — {ru}")
    return "\n".join(lines)
