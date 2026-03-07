# renderables

`renderables` provides small, composable primitives for managing render-loop entities.

## Features

- Ordered rendering lifecycle with auto-removal when `render()` returns falsey.
- Reverse-order event propagation (`handle_pyg_event`) for overlay-style UIs.
- Timed sequencing (`SequencedRenderables`) for lead-in and TTL behavior.
- Typed package layout (`src/`) suitable for PyPI publishing.

## Installation

```bash
python -m pip install renderables
```

For local development:

```bash
python -m pip install -e .[dev]
```

## Quick Start

```python
import time
from renderables import Renderables

class Spinner:
    def __init__(self, frames=5):
        self.frames = frames

    def render(self, t: float) -> bool:
        print(f"tick={t:.2f}, frames_left={self.frames}")
        self.frames -= 1
        return self.frames > 0

items = Renderables()
items.append(Spinner())

while items.renderables:
    items.render(time.time())
    time.sleep(0.1)
```

## Examples

- [examples/basic_renderables.py](examples/basic_renderables.py)
- [examples/sequenced_demo.py](examples/sequenced_demo.py)
- [examples/pygame_bubbles.py](examples/pygame_bubbles.py)

## Development

```bash
# static checks
python -m flake8 src tests examples
python -m mypy src

# tests
python -m pytest

# docs
python -m pydoc_markdown.main
python -m mkdocs build

# packaging checks
python -m build
python -m twine check dist/*

# installing locally for development
python -m pip install --editable .
```

## License

MIT. See [LICENSE](LICENSE).
