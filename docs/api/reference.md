<a id="renderables"></a>

# renderables

Public API for renderables.

<a id="renderables.Renderable"></a>

## Renderable

<a id="renderables.Renderables"></a>

## Renderables

<a id="renderables.SequencedRenderables"></a>

## SequencedRenderables

<a id="renderables.renderables"></a>

# renderables.renderables

Container utilities for renderable objects.

<a id="renderables.renderables.annotations"></a>

## annotations

<a id="renderables.renderables.Iterable"></a>

## Iterable

<a id="renderables.renderables.Any"></a>

## Any

<a id="renderables.renderables.Protocol"></a>

## Protocol

<a id="renderables.renderables.runtime_checkable"></a>

## runtime\_checkable

<a id="renderables.renderables.Renderable"></a>

## Renderable

```python
@runtime_checkable
class Renderable(Protocol)
```

Protocol for renderable entities.

<a id="renderables.renderables.Renderable.render"></a>

#### render

```python
def render(t: float) -> Any
```

Render at a time value and return truthy to remain active.

<a id="renderables.renderables.EventHandler"></a>

## EventHandler

```python
@runtime_checkable
class EventHandler(Protocol)
```

Optional event handler protocol.

<a id="renderables.renderables.EventHandler.handle_pyg_event"></a>

#### handle\_pyg\_event

```python
def handle_pyg_event(event: Any) -> bool
```

Return True to consume the event and stop propagation.

<a id="renderables.renderables.Closable"></a>

## Closable

```python
@runtime_checkable
class Closable(Protocol)
```

Optional close protocol.

<a id="renderables.renderables.Closable.close"></a>

#### close

```python
def close() -> Any
```

Close the renderable.

<a id="renderables.renderables.Renderables"></a>

## Renderables

```python
class Renderables()
```

Container for renderable entities.

A renderable entity must provide `render(t)` and may provide:
- `handle_pyg_event(event)` to consume events.
- `close()` for shutdown.

Instances are rendered in insertion order. Event handling and close calls are
done in reverse order so newer overlays can consume events first.

<a id="renderables.renderables.Renderables.__init__"></a>

#### \_\_init\_\_

```python
def __init__() -> None
```

<a id="renderables.renderables.Renderables.close"></a>

#### close

```python
def close() -> None
```

<a id="renderables.renderables.Renderables.handle_pyg_event"></a>

#### handle\_pyg\_event

```python
def handle_pyg_event(event: Any) -> bool
```

<a id="renderables.renderables.Renderables.render"></a>

#### render

```python
def render(t: float) -> bool
```

<a id="renderables.renderables.Renderables.remove"></a>

#### remove

```python
def remove(renderable: Renderable) -> None
```

<a id="renderables.renderables.Renderables.append"></a>

#### append

```python
def append(
        renderable: Renderable | Iterable[Renderable | None] | None) -> None
```

Append one renderable or an iterable of renderables.

<a id="renderables.sequenced_renderables"></a>

# renderables.sequenced\_renderables

Sequencing helper for renderables instantiated at timed offsets.

<a id="renderables.sequenced_renderables.annotations"></a>

## annotations

<a id="renderables.sequenced_renderables.time"></a>

## time

<a id="renderables.sequenced_renderables.Callable"></a>

## Callable

<a id="renderables.sequenced_renderables.Iterable"></a>

## Iterable

<a id="renderables.sequenced_renderables.Any"></a>

## Any

<a id="renderables.sequenced_renderables.Optional"></a>

## Optional

<a id="renderables.sequenced_renderables.Union"></a>

## Union

<a id="renderables.sequenced_renderables.cast"></a>

## cast

<a id="renderables.sequenced_renderables.Closable"></a>

## Closable

<a id="renderables.sequenced_renderables.Renderable"></a>

## Renderable

<a id="renderables.sequenced_renderables.Renderables"></a>

## Renderables

<a id="renderables.sequenced_renderables.SequenceFactory"></a>

#### SequenceFactory

<a id="renderables.sequenced_renderables.SequenceItem"></a>

#### SequenceItem

<a id="renderables.sequenced_renderables.SequencedRenderables"></a>

## SequencedRenderables

```python
class SequencedRenderables()
```

Wrap a `Renderables` collection with timed creation and closing.

Each sequence item is `(lead_in_seconds, time_to_live_seconds, factory)`.
- `lead_in_seconds`: delay before running factory.
- `time_to_live_seconds`: if > 0 and created renderable is closable, `close()` is
  called at `lead_in + ttl`.
- `factory`: returns a renderable, iterable of renderables, or `None`.

<a id="renderables.sequenced_renderables.SequencedRenderables.__init__"></a>

#### \_\_init\_\_

```python
def __init__(*,
             time_fn: Callable[[], float] | None = None,
             debug: bool = False) -> None
```

<a id="renderables.sequenced_renderables.SequencedRenderables.close"></a>

#### close

```python
def close() -> None
```

<a id="renderables.sequenced_renderables.SequencedRenderables.handle_pyg_event"></a>

#### handle\_pyg\_event

```python
def handle_pyg_event(event: Any) -> bool
```

<a id="renderables.sequenced_renderables.SequencedRenderables.render"></a>

#### render

```python
def render(t: float) -> None
```

<a id="renderables.sequenced_renderables.SequencedRenderables.remove"></a>

#### remove

```python
def remove(renderable: Renderable) -> None
```

<a id="renderables.sequenced_renderables.SequencedRenderables.append"></a>

#### append

```python
def append(sequence: SequenceItem | Iterable[SequenceItem]) -> None
```

Append one or more sequence items.

<a id="renderables.sequenced_renderables.SequencedRenderables.inject"></a>

#### inject

```python
def inject(
        renderable: Renderable | Iterable[Renderable | None] | None) -> None
```

Add renderable(s) for immediate display, no TTL.

