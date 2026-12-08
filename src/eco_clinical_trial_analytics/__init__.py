"""Summarize aggregate clinical-trial arm counts."""

from dataclasses import dataclass


@dataclass(frozen=True)
class TrialArm:
    name: str
    enrolled: int
    completed: int
    reported_events: int


@dataclass(frozen=True)
class ArmSummary:
    name: str
    completion_rate: float
    reported_event_rate: float


def summarize_arms(arms: list[TrialArm]) -> list[ArmSummary]:
    """Validate arm counts and return percentage rates without inference."""
    seen: set[str] = set()
    result: list[ArmSummary] = []
    for arm in arms:
        if not arm.name.strip() or arm.name in seen:
            raise ValueError("arm names must be non-empty and unique")
        seen.add(arm.name)
        if arm.enrolled <= 0 or not 0 <= arm.completed <= arm.enrolled:
            raise ValueError(f"invalid enrollment counts for {arm.name}")
        if arm.reported_events < 0:
            raise ValueError(f"invalid reported event count for {arm.name}")
        result.append(
            ArmSummary(
                name=arm.name,
                completion_rate=100 * arm.completed / arm.enrolled,
                reported_event_rate=100 * arm.reported_events / arm.enrolled,
            )
        )
    return result
