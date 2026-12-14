"""Entrypoint that writes the product-photo prompt formula to /output/entry.txt."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

text = """Formula: swap each [SLOT] for one or two words, nothing else changes. [ADJECTIVE] [PRODUCT] on a [BACKGROUND COLOR] seamless sweep backdrop, lit by a large [LIGHT MODIFIER] at 45 degrees left, soft fill card right, [COLOR] rim light behind, shot from a [ANGLE] angle with an [LENS] lens at f/[APERTURE], [STYLE] style, sharp focus on the [DETAIL], natural shadow, no props. Example: Glossy handmade ceramic mug on a warm ivory seamless sweep backdrop, lit by a large octabox at 45 degrees left, soft fill card right, warm amber rim light behind, shot from a slightly elevated three-quarter angle with an 85mm lens at f/5.6, bright airy style, sharp focus on the glaze texture, natural shadow, no props."""

# Create output directory if needed
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text + "\n")

import codecs
with open("/output/entry.txt", "rb") as f:
    data = f.read()
assert data.decode("utf-8")
chars = len(data)
assert 1 <= chars <= 780
print(f"OK {chars} chars")