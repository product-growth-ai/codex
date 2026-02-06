#!/usr/bin/env python3
"""Generate Product Growth AI content in parallel."""

from __future__ import annotations

import json
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Iterable

BASE_DIR = Path(__file__).resolve().parent.parent
SOURCES_DIR = BASE_DIR / "content_sources"
TEMPLATES_DIR = BASE_DIR / "templates"
OUTPUT_DIR = BASE_DIR / "content_outputs"


@dataclass(frozen=True)
class ContentTrack:
    name: str
    source: Path
    template: Path
    output: Path
    formatter: Callable[[dict], str]


def _render_list(items: Iterable[str]) -> str:
    return "\n".join(f"- {item}" for item in items)


def _daily_formatter(data: dict) -> str:
    items = _render_list(
        f"**{item['headline']}** — {item['summary']}" for item in data["items"]
    )
    return items


def _learn_formatter(data: dict) -> str:
    items = _render_list(
        f"**{item['name']}**: {item['focus']}" for item in data["modules"]
    )
    return items


def _tools_formatter(data: dict) -> str:
    items = _render_list(
        f"**{item['name']}**: {item['purpose']}" for item in data["tools"]
    )
    return items


def _services_formatter(data: dict) -> str:
    items = _render_list(
        f"**{item['name']}**: {item['detail']}" for item in data["offers"]
    )
    return items


def _meeting_formatter(data: dict) -> str:
    items = _render_list(
        f"**{item['section']}**: {item['details']}" for item in data["agenda"]
    )
    return items


def _load_template(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _load_source(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _render_track(track: ContentTrack) -> None:
    data = _load_source(track.source)
    template = _load_template(track.template)
    items = track.formatter(data)
    content = template.format(
        title=data["title"],
        intro=data["intro"],
        items=items,
        cta=data["cta"],
    )
    track.output.write_text(content + "\n", encoding="utf-8")


def _tracks() -> list[ContentTrack]:
    return [
        ContentTrack(
            name="daily",
            source=SOURCES_DIR / "daily.json",
            template=TEMPLATES_DIR / "daily.md",
            output=OUTPUT_DIR / "daily.md",
            formatter=_daily_formatter,
        ),
        ContentTrack(
            name="learn",
            source=SOURCES_DIR / "learn.json",
            template=TEMPLATES_DIR / "learn.md",
            output=OUTPUT_DIR / "learn.md",
            formatter=_learn_formatter,
        ),
        ContentTrack(
            name="tools",
            source=SOURCES_DIR / "tools.json",
            template=TEMPLATES_DIR / "tools.md",
            output=OUTPUT_DIR / "tools.md",
            formatter=_tools_formatter,
        ),
        ContentTrack(
            name="services",
            source=SOURCES_DIR / "services.json",
            template=TEMPLATES_DIR / "services.md",
            output=OUTPUT_DIR / "services.md",
            formatter=_services_formatter,
        ),
        ContentTrack(
            name="meeting",
            source=SOURCES_DIR / "meeting.json",
            template=TEMPLATES_DIR / "meeting.md",
            output=OUTPUT_DIR / "meeting.md",
            formatter=_meeting_formatter,
        ),
    ]


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    tracks = _tracks()
    with ThreadPoolExecutor(max_workers=len(tracks)) as executor:
        list(executor.map(_render_track, tracks))
    print("Generated content for:", ", ".join(track.name for track in tracks))


if __name__ == "__main__":
    main()
