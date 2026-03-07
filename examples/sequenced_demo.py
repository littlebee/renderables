"""Timed sequence example for SequencedRenderables."""

from __future__ import annotations

import time

from renderables import SequencedRenderables


class Banner:
    def __init__(self, text: str) -> None:
        self.text = text
        self.closed = False

    def render(self, t: float) -> bool:
        print(f"{t:.2f} banner: {self.text}")
        return not self.closed

    def close(self) -> None:
        self.closed = True
        print(f"closing banner: {self.text}")


def main() -> None:
    sequence = SequencedRenderables(debug=True)
    sequence.append(
        [
            (0.0, 2.0, lambda: Banner("First")),
            (1.0, 3.0, lambda: Banner("Second")),
        ]
    )

    start = time.time()
    while time.time() - start < 6.0:
        sequence.render(time.time())
        time.sleep(0.5)


if __name__ == "__main__":
    main()
