#!/usr/bin/env python3
"""One Packet, One Genius Upgrade - make.fun entry.

Writes one vivid sentence (at most 180 characters) naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl. The output is a fixed string, so every run is
byte-identical and deterministic.
"""
import os

SENTENCE = (
    "Simmer a parmesan rind in the broth while the noodles cook, then fish it out "
    "\u2014 the pot turns nutty, salty and silk-thick, like a ramen bar's twelve-hour stock."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 180, f"entry must be 1-180 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
