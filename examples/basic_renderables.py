"""Basic usage example for Renderables."""

from __future__ import annotations

import time

from renderables import Renderables


class Countdown:
    def __init__(self, label: str, ticks: int) -> None:
        self.label = label
        self.ticks = ticks

    def render(self, t: float) -> bool:
        print(f"[{self.label}] t={t:.2f} ticks_left={self.ticks}")
        self.ticks -= 1
        return self.ticks > 0


def main() -> None:
    container = Renderables()
    container.append([Countdown("A", 3), Countdown("B", 5)])

    while container.renderables:
        container.render(time.time())
        time.sleep(0.2)


if __name__ == "__main__":
    main()
