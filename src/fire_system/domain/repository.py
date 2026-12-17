"""Repository contract kept in the domain layer."""

from abc import ABC, abstractmethod

from fire_system.domain.models import SimulationEvent


class EventRepository(ABC):
    """Abstract storage contract for simulation events."""

    @abstractmethod
    def save(self, event: SimulationEvent) -> None:
        """Persist one event."""
        raise NotImplementedError
