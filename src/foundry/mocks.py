"""Read-only synthetic connector used until an owner approves a real source contract."""

from collections.abc import Iterable

from .contracts import EvidenceEvent


class MockConnector:
    def __init__(self, source_system: str, events: Iterable[EvidenceEvent]) -> None:
        self.source_system = source_system
        self._events = tuple(event for event in events if event.source_system == source_system)

    def read_events(self) -> tuple[EvidenceEvent, ...]:
        return self._events
