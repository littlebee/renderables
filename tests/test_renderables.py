from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from renderables import Renderables


@dataclass
class DummyRenderable:
    keep: bool = True
    closed: bool = False
    events: list[Any] | None = None

    def render(self, _t: float) -> bool:
        return self.keep and not self.closed

    def close(self) -> None:
        self.closed = True

    def handle_pyg_event(self, event: Any) -> bool:
        if self.events is not None:
            self.events.append(event)
        return False


def test_append_single_and_list() -> None:
    items = Renderables()
    a = DummyRenderable()
    b = DummyRenderable()

    items.append(a)
    items.append([b, None])

    assert items.renderables == [a, b]


def test_append_keeps_falsy_renderable_objects() -> None:
    class FalsyRenderable:
        def __bool__(self) -> bool:  # pragma: no cover - behavior under test
            return False

        def render(self, _t: float) -> bool:
            return True

    items = Renderables()
    falsy = FalsyRenderable()
    items.append([falsy, None])
    assert items.renderables == [falsy]


def test_render_removes_falsey_renderables() -> None:
    items = Renderables()
    keep = DummyRenderable(keep=True)
    drop = DummyRenderable(keep=False)

    items.append([keep, drop])
    items.render(0.0)

    assert items.renderables == [keep]
    assert items.render(0.0) is True


def test_handle_event_reverse_order_and_consumption() -> None:
    items = Renderables()
    calls: list[str] = []

    class First:
        def handle_pyg_event(self, _event: Any) -> bool:
            calls.append("first")
            return False

        def render(self, _t: float) -> bool:
            return True

    class Overlay:
        def handle_pyg_event(self, _event: Any) -> bool:
            calls.append("overlay")
            return True

        def render(self, _t: float) -> bool:
            return True

    items.append([First(), Overlay()])
    consumed = items.handle_pyg_event({"type": "click"})

    assert consumed is True
    assert calls == ["overlay"]


def test_close_calls_reverse_order() -> None:
    items = Renderables()
    close_order: list[str] = []

    class A:
        def close(self) -> None:
            close_order.append("a")

        def render(self, _t: float) -> bool:
            return True

    class B:
        def close(self) -> None:
            close_order.append("b")

        def render(self, _t: float) -> bool:
            return True

    items.append([A(), B()])
    items.close()

    assert close_order == ["b", "a"]


def test_container_is_composable_and_removed_when_empty() -> None:
    class Child:
        def __init__(self) -> None:
            self.remaining = 2

        def render(self, _t: float) -> bool:
            self.remaining -= 1
            return self.remaining > 0

    parent = Renderables()
    child_container = Renderables()
    child_container.append(Child())
    parent.append(child_container)

    assert parent.render(0.0) is True
    assert parent.renderables == [child_container]
    assert parent.render(0.1) is False
    assert parent.renderables == []
