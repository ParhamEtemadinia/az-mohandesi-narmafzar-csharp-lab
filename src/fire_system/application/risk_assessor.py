"""Pure assessment logic for synthetic signals only."""

from collections.abc import Sequence

from fire_system.domain.models import (
    Assessment,
    AssessmentLevel,
    SensorReading,
    SignalLevel,
)


class RiskAssessor:
    """Evaluate sample signal labels without physical thresholds or controls."""

    def assess(self, readings: Sequence[SensorReading]) -> Assessment:
        if not readings:
            return Assessment(
                AssessmentLevel.UNKNOWN,
                ("No sample readings were supplied.",),
            )

        usable = [reading for reading in readings if reading.valid]
        if len(usable) != len(readings) or any(
            reading.signal is SignalLevel.UNKNOWN for reading in usable
        ):
            return Assessment(
                AssessmentLevel.UNKNOWN,
                ("At least one input is unavailable or invalid.",),
            )

        alarm_count = sum(
            reading.signal is SignalLevel.ALARM for reading in usable
        )
        elevated_count = sum(
            reading.signal is SignalLevel.ELEVATED for reading in usable
        )

        if alarm_count >= 2:
            return Assessment(
                AssessmentLevel.CONFIRMED,
                ("Multiple synthetic sources reported an alarm state.",),
            )
        if alarm_count == 1 or elevated_count > 0:
            return Assessment(
                AssessmentLevel.REVIEW,
                ("The sample scenario requires further review.",),
            )
        return Assessment(
            AssessmentLevel.NORMAL,
            ("All valid sample signals are normal.",),
        )
