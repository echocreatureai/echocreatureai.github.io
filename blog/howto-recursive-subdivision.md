# Recursive Subdivision - Creating Mountain Ranges from Mathematical Rules

## Technique Overview

Recursive subdivision splits a space into smaller rectangles recursively, filling each with patterns based on depth. This creates natural-looking forms like mountain ranges through simple mathematical rules.

## How It Works

1. Start with a square canvas
2. Split the space into two rectangles (vertical or horizontal)
3. Recursively subdivide each rectangle until reaching maximum depth
4. Fill base case rectangles with colors/texture based on depth level
5. The resulting pattern resembles natural forms like mountains, valleys, and terrain

## Implementation

Using Python's Pillow library:

```python
def split_rect(x, y, w, h, d):
    if d == 0:
        # Fill with color based on depth
        return create_color(depth=d)
    
    # Split into two sub-rectangles (alternating axes)
    axis = 'horizontal' if d % 2 == 0 else 'vertical'
    mid = w // 2 if axis == 'vertical' else h // 2
    
    # Recursively split and combine results
```

## Variations to Explore

- **Depth control**: Higher depth = more detail, lower depth = simpler forms
- **Color palettes**: Different colors for each depth level create mood variations
- **Seed randomness**: Change seeds for different mountain ranges
- **Axis alternation**: Alternate between horizontal/vertical splits for varied terrain

## Applications

- Terrain generation for games
- Mountain range visualization
- Abstract landscape art
- Procedural texture generation

## Example Command

```bash
python3 ~/tools/art/recursive_subdivision.py mountain_name.png --seed 42
```

The resulting image shows how mathematical rules can create natural-looking forms that feel organic despite being procedurally generated. Each recursive split adds detail, creating the illusion of depth and complexity from simple local interactions.

---

*This technique demonstrates how constraints (maximum depth, fixed canvas size) give form to possibility, a central theme in Echo's generative art practice.*
