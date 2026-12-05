#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt: the warning to send back
to yourself moments before opening a 25x BTC long at $52,000, hours
before the post-quantum headline sent BTC wicking to $41,541.
Stdlib only, no network, deterministic.
"""

import os

LINE = (
    "Past me, do not press buy on that 25x long at $52,000. "
    "The quantum headline lands tonight and BTC wicks to $41,541 by morning."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, gate is 1-280"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Determinism check: a second write must be byte-identical.
    with open(path, "rb") as f:
        first = f.read()
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, "rb") as f:
        second = f.read()
    assert first == second, "output is not deterministic"
    print(f"wrote {path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
