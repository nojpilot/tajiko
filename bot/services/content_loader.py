from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path
from typing import Iterable

from bot.models import Lesson


ROOT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT_DIR / "data"
LESSONS_DIR = DATA_DIR / "lessons"


@lru_cache
def load_all_lessons() -> dict[str, Lesson]:
    lessons: dict[str, Lesson] = {}
    if not LESSONS_DIR.exists():
        return lessons

    for level_dir in sorted(LESSONS_DIR.iterdir()):
        if not level_dir.is_dir():
            continue
        for file_path in sorted(level_dir.glob("*.json")):
            with file_path.open("r", encoding="utf-8") as f:
                data = json.load(f)
            lesson = Lesson.from_dict(data)
            lessons[lesson.id] = lesson
    return lessons


def get_lesson(lesson_id: str) -> Lesson | None:
    return load_all_lessons().get(lesson_id)


def get_lessons_by_level(level: str) -> list[Lesson]:
    lessons = [l for l in load_all_lessons().values() if l.level == level]
    lessons.sort(key=lambda l: l.id)
    return lessons


def iter_lesson_ids(level: str) -> Iterable[str]:
    for lesson in get_lessons_by_level(level):
        yield lesson.id


@lru_cache
def build_srs_index() -> dict[str, dict]:
    index: dict[str, dict] = {}
    for lesson in load_all_lessons().values():
        for item in lesson.srs.get("items", []):
            if "id" in item:
                index[item["id"]] = item
    return index


def get_srs_item(item_id: str) -> dict | None:
    return build_srs_index().get(item_id)
