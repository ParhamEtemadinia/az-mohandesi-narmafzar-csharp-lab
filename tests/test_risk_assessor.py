from fire_system.application.risk_assessor import RiskAssessor
from fire_system.domain.models import (
    AssessmentLevel,
    SensorReading,
    SensorType,
    SignalLevel,
)


def reading(sensor_id: str, sensor_type: SensorType, signal: SignalLevel):
    return SensorReading(sensor_id, sensor_type, signal)


def test_empty_readings_return_unknown():
    assert RiskAssessor().assess([]).level is AssessmentLevel.UNKNOWN


def test_all_normal_readings_return_normal():
    result = RiskAssessor().assess(
        [
            reading("s1", SensorType.SMOKE, SignalLevel.NORMAL),
            reading("s2", SensorType.FLAME, SignalLevel.NORMAL),
        ]
    )
    assert result.level is AssessmentLevel.NORMAL


def test_multiple_alarm_labels_return_confirmed():
    result = RiskAssessor().assess(
        [
            reading("s1", SensorType.SMOKE, SignalLevel.ALARM),
            reading("s2", SensorType.FLAME, SignalLevel.ALARM),
        ]
    )
    assert result.level is AssessmentLevel.CONFIRMED


def test_single_alarm_label_returns_review():
    result = RiskAssessor().assess(
        [reading("s1", SensorType.SMOKE, SignalLevel.ALARM)]
    )
    assert result.level is AssessmentLevel.REVIEW


def test_unknown_signal_returns_unknown():
    result = RiskAssessor().assess(
        [reading("s1", SensorType.SMOKE, SignalLevel.UNKNOWN)]
    )
    assert result.level is AssessmentLevel.UNKNOWN


def test_invalid_reading_returns_unknown():
    invalid = SensorReading(
        "s1",
        SensorType.SMOKE,
        SignalLevel.NORMAL,
        valid=False,
    )
    assert RiskAssessor().assess([invalid]).level is AssessmentLevel.UNKNOWN
