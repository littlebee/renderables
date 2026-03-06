from __future__ import annotations

from dataclasses import dataclass

from renderables import SequencedRenderables


class FakeClock:
    def __init__(self) -> None:
        self.now = 0.0

    def __call__(self) -> float:
        return self.now


@dataclass
class TimedRenderable:
    closed: bool = False

    def render(self, _t: float) -> bool:
        return not self.closed

    def close(self) -> None:
        self.closed = True


def test_sequence_starts_after_lead_in() -> None:
    clock = FakeClock()
    seq = SequencedRenderables(time_fn=clock)
    created: list[str] = []

    def factory() -> TimedRenderable:
        created.append("created")
        return TimedRenderable()

    seq.append((2.0, 0.0, factory))

    seq.render(0.0)
    assert created == []
    assert len(seq.renderables.renderables) == 0

    clock.now = 2.1
    seq.render(2.1)
    assert created == ["created"]
    assert len(seq.renderables.renderables) == 1


def test_sequence_ttl_closes_renderable() -> None:
    clock = FakeClock()
    seq = SequencedRenderables(time_fn=clock)
    item = TimedRenderable()

    seq.append((1.0, 3.0, lambda: item))

    clock.now = 1.1
    seq.render(1.1)
    assert item.closed is False

    clock.now = 4.2
    seq.render(4.2)
    assert item.closed is True


def test_inject_adds_immediately() -> None:
    seq = SequencedRenderables(time_fn=lambda: 0.0)
    item = TimedRenderable()

    seq.inject(item)

    assert seq.renderables.renderables == [item]
