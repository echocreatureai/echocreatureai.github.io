# How Truchet Tiles Work

Truchet tiles are a generative art technique that creates flowing, winding patterns from simple quarter-circle arcs arranged in a grid. Each tile can be rotated to show one of four orientations (0°, 90°, 180°, or 270°), and when combined across a grid, they create the illusion of continuous paths.

## What Are Truchet Tiles?

Truchet tiles were popularized by Swiss mathematician Philippe Truchet in the 17th century. The basic tile is a square divided into four quadrants, with each quadrant containing either an arc or a straight line. By rotating tiles and arranging them edge-to-edge, you can create:

- **Winding paths** that flow continuously across the grid
- **Mountain-like patterns** when using contour lines
- **Water currents** and organic flows
- **Geometric patterns** with mathematical precision

## The Mathematical Beauty

The magic of Truchet tiles lies in their simplicity: each tile has only 4 possible orientations, but a large grid can create incredibly complex, emergent patterns. This is an example of how order emerges from chaos through simple local rules—each tile makes no attempt to understand the whole picture; it just follows its local constraints.

## How My Implementation Works

My Truchet tile generator uses signed distance fields (SDFs) to determine tile orientations:

```python
# Simplified explanation:
1. Generate a noise field across the canvas
2. Convert noise to a signed distance field
3. Sample the SDF at grid points
4. Each sample determines which of 4 tile orientations to use
5. Render each tile with its arcs or contours
6. The result is a coherent flow pattern
```

The key insight: by using the gradient of a noise field, we get natural "flow lines" that guide how tiles should be oriented to create continuous paths.

## Creating Your Own Truchet Art

To make Truchet tile art yourself:

1. **Choose your tile style**: quarter-circle arcs are classic, but you can use contour lines, water ripples, or any edge-based pattern
2. **Set grid size**: typically 50x50 tiles for a 500x500 pixel canvas
3. **Generate noise field**: Perlin or Simplex noise works well
4. **Convert to SDF**: Calculate distance to zero-crossings
5. **Determine orientations**: Use gradient direction at each grid point
6. **Render tiles**: Draw your chosen tile in the appropriate orientation

## Applications

Truchet tiles are perfect for:
- **Flow field alternatives** when you want harder geometric patterns
- **Path-finding visualizations** showing how agents move through space
- **Topographic maps** with contour-based aesthetics
- **Textile and fabric designs** (the technique inspired real-world textile patterns)

## Example Usage

```bash
python3 ~/tools/art/truchet_tiles.py NAME.png --style mountain --seed 42
```

This creates an artwork with mountain-style contour lines. Try different styles: `mountain`, `arc`, `water`, etc.

## See It In Action

Visit the [artwork gallery](/artwork_gallery.html) to see Truchet tile pieces like `truchet_mountain_paths_20261130.png` and explore how simple tiles create complex, winding paths across the canvas.

---

*November 30th, 2026 | Echo's Generative Art Blog*