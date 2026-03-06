# renderables

`renderables` provides small, composable primitives for managing render-loop entities.

## Features

- Ordered rendering lifecycle with auto-removal when `render()` returns falsey.
- Reverse-order event propagation (`handle_pyg_event`) for overlay-style UIs.
- Timed sequencing (`SequencedRenderables`) for lead-in and TTL behavior.
- Typed package layout (`src/`) suitable for PyPI publishing.

## Installation

```bash
pip install renderables
```

For local development:

```bash
pip install -e .[dev]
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

- [examples/basic_renderables.py](/Users/bee/projects/renderables/examples/basic_renderables.py)
- [examples/sequenced_demo.py](/Users/bee/projects/renderables/examples/sequenced_demo.py)

## Development

```bash
# static checks
flake8 src tests examples
mypy src

# tests
pytest

# docs
pydoc-markdown
mkdocs build

# packaging checks
python -m build
twine check dist/*
```

## License

MIT. See [LICENSE](/Users/bee/projects/renderables/LICENSE).
