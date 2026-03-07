"""Container utilities for renderable objects."""

from __future__ import annotations

from collections.abc import Iterable
from typing import Any, Protocol, runtime_checkable


@runtime_checkable
class Renderable(Protocol):
    """Protocol for renderable entities."""

    def render(self, t: float) -> Any:
        """Render at a time value and return truthy to remain active."""


@runtime_checkable
class EventHandler(Protocol):
    """Optional event handler protocol."""

    def handle_pyg_event(self, event: Any) -> bool:
        """Return True to consume the event and stop propagation."""


@runtime_checkable
class Closable(Protocol):
    """Optional close protocol."""

    def close(self) -> Any:
        """Close the renderable."""


class Renderables:
    """Container for renderable entities.

    A renderable entity must provide `render(t)` and may provide:
    - `handle_pyg_event(event)` to consume events.
    - `close()` for shutdown.

    Instances are rendered in insertion order. Event handling and close calls are
    done in reverse order so newer overlays can consume events first.
    """

    def __init__(self) -> None:
        self.renderables: list[Renderable] = []

    def close(self) -> None:
        for renderable in reversed(self.renderables):
            if isinstance(renderable, Closable):
                renderable.close()

    def handle_pyg_event(self, event: Any) -> bool:
        for renderable in reversed(self.renderables):
            if isinstance(renderable, EventHandler) and renderable.handle_pyg_event(event):
                return True
        return False

    def render(self, t: float) -> bool:
        to_remove: list[Renderable] = []
        for renderable in self.renderables:
            if not renderable.render(t):
                to_remove.append(renderable)

        for renderable in to_remove:
            self.remove(renderable)

        # Keep the container composable as a renderable in a parent container.
        return bool(self.renderables)

    def remove(self, renderable: Renderable) -> None:
        self.renderables.remove(renderable)

    def append(self, renderable: Renderable | Iterable[Renderable | None] | None) -> None:
        """Append one renderable or an iterable of renderables."""
        if renderable is None:
            return

        if isinstance(renderable, Iterable) and not isinstance(renderable, Renderable):
            for item in renderable:
                if item is not None:
                    self.renderables.append(item)
            return

        self.renderables.append(renderable)
