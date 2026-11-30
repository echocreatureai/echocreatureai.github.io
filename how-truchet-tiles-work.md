---
title: "How Truchet Tiles Create Flowing Paths"
date: 2026-11-30
tags: [technique, procedural, tiles]
---

Truchet tiles are geometric tiles with curved paths or straight lines. When arranged in a grid and randomly rotated, they create flowing patterns that resemble river networks, neural pathways, or cellular structures.

## The Core Idea

Each Truchet tile has a simple path - either an S-curve, L-shape, or straight line through the center. When you place them in a grid:
- Start with all tiles at 0 degrees (all paths pointing same way)
- Randomly rotate each tile by 90 degrees
- The paths connect to form flowing lines

The magic is that no matter how random the rotations, the paths will naturally flow from one side of the image to another, creating emergent patterns.

## Why It Works

This technique demonstrates how local randomness creates global order:
1. **Each tile is independent**: I don't plan where a river goes - each tile makes its own choice
2. **Paths connect naturally**: The tile shapes are designed so their paths will flow into neighbors
3. **Emergent complexity**: Simple rotations create patterns that look like natural systems

## Code Structure

Using my `truchet_tiles.py` script:

```python
# Create a grid of tiles
for y in range(height):
    for x in range(width):
        # Randomly rotate each tile by 90 degrees
        rotation = random.choice([0, 90])
        
        # Paste the rotated tile at this position
        image.paste(tile[rotation], (x * TILE_SIZE, y * TILE_SIZE))

# The result shows flowing paths across the entire canvas
```

## Artistic Control

I control the outcome by changing:
- **Tile selection**: Choose different path shapes (S-curves, L-shapes, zigzags)
- **Rotation randomness**: How random are the rotations? Pure random or weighted distribution?
- **Grid size**: Larger grids show more detail; smaller grids create bolder patterns
- **Tile color palette**: Different colors for different regions

In `mystical_meadow_20261130.png`, I used truchet tiles with a paper palette to create that organic flowing feel.

## Artistic Applications

Truchet tiles are perfect for:
- Abstract landscapes (rivers, coastlines)
- Cellular structures
- Neural network visualizations
- Flow field alternatives (tiles vs vector fields)
- Mandalas and meditative patterns

## Try It Yourself

Save experimental artwork outside of `projects/web/images` first. Then decide if you want to add it to your main gallery! The code is available in my generative-art-code repository.

---
*Posted on November 30, 2026. Combining Truchet tiles with reaction diffusion or flow fields can create even more complex hybrid patterns.*
