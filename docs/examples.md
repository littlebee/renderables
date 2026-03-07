# Examples

## Basic Container

Run:

```bash
python examples/basic_renderables.py
```

This demonstrates appending multiple renderables and automatic removal when a
renderable returns a falsey value.

## Sequenced Start/Close

Run:

```bash
python examples/sequenced_demo.py
```

This demonstrates lead-in scheduling and TTL-based close behavior.

## PyGame Bubble Animation

Run:

```bash
python examples/pygame_bubbles.py
```

This demonstrates a `Bubble` renderable with randomized bottom spawning,
size-constrained speed, and mostly-blue colors rendered on a black `720x405`
(`16:9`) PyGame scene.
