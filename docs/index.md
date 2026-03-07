# renderables

`renderables` helps you compose objects that are rendered on each loop tick and
optionally handle events or close themselves when done.

## Core Types

- `Renderables`: a container that renders each item and removes those that return falsey.
- `SequencedRenderables`: a timed wrapper for scheduled creation and optional TTL-based closing.

## Design Notes

- Rendering order is insertion order.
- Event propagation and `close()` calls run in reverse order (overlay-friendly).
- Sequence activation uses elapsed wall-clock time relative to construction.
