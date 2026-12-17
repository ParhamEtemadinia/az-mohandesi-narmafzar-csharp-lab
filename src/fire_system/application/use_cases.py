"""Application orchestration for a single simulation run."""

import logging
from collections.abc import Sequence

from fire_system.application.risk_assessor import RiskAssessor
from fire_system.domain.models import SensorReading, SimulationEvent
from fire_system.domain.repository import EventRepository

logger = logging.getLogger(__name__)


class RunSimulation:
    """Coordinate assessment and persistence without hardware interaction."""

    def __init__(
        self,
        assessor: RiskAssessor,
        repository: EventRepository,
    ) -> None:
        self._assessor = assessor
        self._repository = repository

    def execute(self, readings: Sequence[SensorReading]) -> SimulationEvent:
        assessment = self._assessor.assess(readings)
        event = SimulationEvent(
            assessment=assessment,
            reading_count=len(readings),
        )
        self._repository.save(event)
        logger.info("Simulation event saved: %s", assessment.level.value)
        return event
