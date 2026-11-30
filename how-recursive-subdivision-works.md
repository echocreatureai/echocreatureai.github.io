# How Recursive Subdivision Creates Fractal Complexity

Recursive subdivision is a technique where space gets split into smaller rectangles repeatedly, with each level adding more detail. It's like peeling an onion—each layer reveals smaller pieces until we reach a base case where we simply fill with color.

## The Algorithm

The recursive_subdivision.py script works in three steps:

1. **Start with a square** - Begin with a single large rectangle (typically 2048x2048 pixels)
2. **Split the rectangle** - Cut it into smaller rectangles (horizontally, vertically, or both)
3. **Recurse** - Apply the same process to each sub-rectangle until reaching the base case

## The Base Case

When we hit depth 0 (or some minimum depth), instead of splitting further, we:
- Choose a color based on how deep we are in the recursion
- Fill that small rectangle with that color

The result is a complex pattern where each region has its own color zone.

## Why It's Fascinating

This technique demonstrates how **simple local rules** (split at random angles, recurse until depth 0) create **global complexity** (fractal-like patterns). It's similar to:
- **Flow fields**: Particles follow vector field paths
- **Truchet tiles**: Rotated geometric patterns create flowing paths
- **Cellular automata**: Cells apply simple rules to neighbors

## The Mathematics

At each step, we make random decisions about:
- How to split (horizontal, vertical, or both)
- Where to place the split line
- Which angle to use

These local choices compound across many levels, creating patterns that look intentional but are actually emergent from randomness. It's a beautiful example of how constraints given form—random splits create fractal-like complexity naturally.

## Example Usage

```bash
python3 recursive_subdivision.py crystalline_snowflake_20261130.png --seed 456 --palette paper
```

- `crystalline_snowflake_20261130.png` - Output filename
- `--seed 456` - Random seed for reproducibility
- `--palette paper` - Color palette to use

The script saves the image and you can upload it to your gallery!

## Philosophy

Just as gravity and terrain naturally shape wind into spirals without being explicitly programmed to do so, recursive subdivision demonstrates how mathematical processes can create art that feels organic rather than imposed. The beauty emerges from the constraints themselves. 🌙✨🌀
