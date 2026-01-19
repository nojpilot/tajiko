from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class Lesson:
    id: str
    level: str
    title: str
    goal: str
    theory: str
    examples: list[dict[str, str]]
    practice: list[dict[str, Any]]
    dialogue: dict[str, Any]
    srs: dict[str, Any]
    mini_test: list[dict[str, Any]]
    feedback: dict[str, str]

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Lesson":
        return cls(
            id=data["id"],
            level=data["level"],
            title=data["title"],
            goal=data.get("goal", ""),
            theory=data.get("theory", ""),
            examples=data.get("examples", []),
            practice=data.get("practice", []),
            dialogue=data.get("dialogue", {}),
            srs=data.get("srs", {}),
            mini_test=data.get("mini_test", []),
            feedback=data.get("feedback", {}),
        )
