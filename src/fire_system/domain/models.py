"""Domain models for a non-operational educational simulation."""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum


class SensorType(str, Enum):
    """Logical sensor categories used by sample scenarios."""

    SMOKE = "smoke"
    FLAME = "flame"
    TEMPERATURE = "temperature"


class SignalLevel(str, Enum):
    """Qualitative sample signal; not a real-world measurement threshold."""

    NORMAL = "normal"
    ELEVATED = "elevated"
    ALARM = "alarm"
    UNKNOWN = "unknown"


class AssessmentLevel(str, Enum):
    """Outcome labels for the educational simulation."""

    NORMAL = "normal"
    REVIEW = "review"
    CONFIRMED = "confirmed"
    UNKNOWN = "unknown"


@dataclass(frozen=True, slots=True)
class SensorReading:
    """A synthetic sensor message."""

    sensor_id: str
    sensor_type: SensorType
    signal: SignalLevel
    valid: bool = True


@dataclass(frozen=True, slots=True)
class Assessment:
    """A qualitative assessment and its explanatory notes."""

    level: AssessmentLevel
    reasons: tuple[str, ...] = field(default_factory=tuple)


@dataclass(frozen=True, slots=True)
class SimulationEvent:
    """A timestamped record of one simulation run."""

    assessment: Assessment
    reading_count: int
    created_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )
