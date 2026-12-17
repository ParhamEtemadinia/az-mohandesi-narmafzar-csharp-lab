"""Terminal presentation for the synthetic demonstration scenario."""

from pathlib import Path

from fire_system.application.risk_assessor import RiskAssessor
from fire_system.application.use_cases import RunSimulation
from fire_system.domain.models import SensorReading, SensorType, SignalLevel
from fire_system.infrastructure.json_event_repository import JsonEventRepository


def run_demo() -> None:
    """Run a fixed, synthetic scenario and display its assessment."""
    readings = [
        SensorReading("sample-01", SensorType.SMOKE, SignalLevel.ALARM),
        SensorReading("sample-02", SensorType.FLAME, SignalLevel.ALARM),
        SensorReading("sample-03", SensorType.TEMPERATURE, SignalLevel.NORMAL),
    ]
    repository = JsonEventRepository(Path("data/simulation_events.json"))
    use_case = RunSimulation(RiskAssessor(), repository)
    event = use_case.execute(readings)

    print("Smart Fire System — educational simulation")
    print(f"Assessment: {event.assessment.level.value}")
    for reason in event.assessment.reasons:
        print(f"- {reason}")
    print(f"Sample readings: {event.reading_count}")
    print("Saved: data/simulation_events.json")
    print("Note: no real sensors or suppression equipment are connected.")
