"""JSON persistence adapter for educational simulation events."""

import json
from pathlib import Path
from typing import Any

from fire_system.domain.models import SimulationEvent
from fire_system.domain.repository import EventRepository


class JsonEventRepository(EventRepository):
    """Append simulation events to a local JSON array."""

    def __init__(self, file_path: Path) -> None:
        self._file_path = file_path

    def save(self, event: SimulationEvent) -> None:
        self._file_path.parent.mkdir(parents=True, exist_ok=True)
        events: list[dict[str, Any]] = []
        if self._file_path.exists():
            try:
                loaded = json.loads(self._file_path.read_text(encoding="utf-8"))
                if isinstance(loaded, list):
                    events = loaded
                else:
                    raise ValueError("Existing event file must contain a JSON array.")
            except json.JSONDecodeError as error:
                raise ValueError("Existing event file contains invalid JSON.") from error

        events.append(
            {
                "created_at": event.created_at,
                "reading_count": event.reading_count,
                "assessment": {
                    "level": event.assessment.level.value,
                    "reasons": list(event.assessment.reasons),
                },
            }
        )
        self._file_path.write_text(
            json.dumps(events, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
