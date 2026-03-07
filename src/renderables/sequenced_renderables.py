"""Sequencing helper for renderables instantiated at timed offsets."""

from __future__ import annotations

import time
from collections.abc import Callable, Iterable
from typing import Any, Optional, Union, cast

from .renderables import Closable, Renderable, Renderables


SequenceFactory = Callable[[], Optional[Union[Renderable, Iterable[Renderable]]]]
SequenceItem = tuple[float, float, SequenceFactory]


class SequencedRenderables:
    """Wrap a `Renderables` collection with timed creation and closing.

    Each sequence item is `(lead_in_seconds, time_to_live_seconds, factory)`.
    - `lead_in_seconds`: delay before running factory.
    - `time_to_live_seconds`: if > 0 and created renderable is closable, `close()` is
      called at `lead_in + ttl`.
    - `factory`: returns a renderable, iterable of renderables, or `None`.
    """

    def __init__(self, *, time_fn: Callable[[], float] | None = None, debug: bool = False) -> None:
        self.renderables = Renderables()
        self.sequenced_starts: list[SequenceItem] = []
        self.sequenced_starts_index = 0
        self.sequenced_closings: list[tuple[float, Callable[[], Any]]] = []
        self._time_fn = time_fn or time.time
        self._debug = debug
        self.started_at = self._time_fn()

    def close(self) -> None:
        self.renderables.close()

    def handle_pyg_event(self, event: Any) -> bool:
        return self.renderables.handle_pyg_event(event)

    def render(self, t: float) -> None:
        self.renderables.render(t)

        time_elapsed = self._time_fn() - self.started_at
        if self.sequenced_starts_index < len(self.sequenced_starts):
            lead_in, ttl, fn = self.sequenced_starts[self.sequenced_starts_index]
            if time_elapsed > lead_in:
                created = fn()
                poss_renderables: list[Renderable] = []
                if created is None:
                    poss_renderables = []
                elif isinstance(created, Iterable) and not isinstance(created, Renderable):
                    poss_renderables = list(created)
                else:
                    poss_renderables = [created]

                for poss_renderable in poss_renderables:
                    if ttl > 0 and isinstance(poss_renderable, Closable):
                        self.sequenced_closings.append((lead_in + ttl, poss_renderable.close))
                    if isinstance(poss_renderable, Renderable):
                        if self._debug:
                            print(f"sequenced_renderables: adding renderable {poss_renderable}")
                        self.renderables.append(poss_renderable)

                self.sequenced_starts_index += 1

        closings_to_remove: list[tuple[float, Callable[[], Any]]] = []
        for closing in self.sequenced_closings:
            close_at_elapsed, closing_fn = closing
            if time_elapsed > close_at_elapsed:
                if self._debug:
                    print(f"sequenced_renderables: closing at {close_at_elapsed}")
                closing_fn()
                closings_to_remove.append(closing)

        for closing in closings_to_remove:
            self.sequenced_closings.remove(closing)

    def remove(self, renderable: Renderable) -> None:
        self.renderables.remove(renderable)

    def append(self, sequence: SequenceItem | Iterable[SequenceItem]) -> None:
        """Append one or more sequence items."""
        if isinstance(sequence, tuple):
            # SequenceItem shape: (lead_in_seconds, time_to_live_seconds, factory)
            if len(sequence) == 3 and callable(sequence[2]):
                self.sequenced_starts.append(sequence)
                return

        self.sequenced_starts.extend(cast(Iterable[SequenceItem], sequence))

    def inject(self, renderable: Renderable | Iterable[Renderable | None] | None) -> None:
        """Add renderable(s) for immediate display, no TTL."""
        self.renderables.append(renderable)
