# Getting Started

## Install

```bash
python -m pip install renderables
```

For development:

```bash
python -m pip install -e .[dev]
```

## Minimal Example

```python
import time
from renderables import Renderables

class Task:
    def __init__(self, steps=3):
        self.steps = steps

    def render(self, _t: float) -> bool:
        self.steps -= 1
        return self.steps > 0

items = Renderables()
items.append(Task())
while items.renderables:
    items.render(time.time())
```

## Documentation Build

```bash
python -m pydoc_markdown.main
python -m mkdocs serve
```
