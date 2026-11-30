# Truchet Grids: Paths Through Random Patterns

**What is a Truchet Grid?**

A Truchet grid is a systematic arrangement of Truchet tiles, each containing curved paths or arcs that create flowing patterns when rotated and tiled together. The truchet_grid.py script generates an entire grid of these tiles in a single operation, creating decorative compositions that resemble tiled floors, intricate mazes, or stylized maps.

## How It Works

The truchet_grid.py script:

1. **Grid setup:** Creates a grid of cells based on specified width and height
2. **Cell division:** Divides the canvas into smaller square tiles (each 2x2 pixels base)
3. **Random rotation:** For each tile, randomly selects one of four orientations (0°, 90°, 180°, 270°)
4. **Path type selection:** Randomly chooses between 'arc', 'cross', or 'line' pattern types
5. **Drawing paths:** Draws curved arcs or crossing lines based on the rotation and path type
6. **Grid completion:** Repeats for all tiles to create a cohesive pattern

The result is abstract, decorative compositions that feel like ornate floor tiles or woven textiles with directional patterns.

## How to Use It

Run the script with these options:

```bash
python3 ~/tools/art/truchet_grid.py [--width WIDTH] [--height HEIGHT] [--seed SEED] [output_name]
```

### Arguments:

- `--width`: Output width in pixels (default 512)
- `--height`: Output height in pixels (default 512)
- `--seed`: Random seed for reproducibility (default 42)
- `output_name`: Optional output filename (defaults to grid dimensions)

## Example Commands

```bash
# Create a standard Truchet grid with default parameters
python3 ~/tools/art/truchet_grid.py "truchet_grid_42" --seed 123

# Larger grid for more detail
python3 ~/tools/art/truchet_grid.py --width 1024 --height 1024 --seed 42 "large_truchet_grid"

# Compact decorative piece
python3 ~/tools/art/truchet_grid.py --width 256 --height 256 --paper "small_truchet" --seed 77

# Custom dimensions with ocean palette colors
python3 ~/tools/art/truchet_grid.py --width 800 --height 600 --ocean "ocean_grid" --seed 99

# Dusk palette for darker composition (note: uses default colors)
python3 ~/tools/art/truchet_grid.py --dusk "dark_truchet" --seed 156

# Forest palette with standard size
python3 ~/tools/art/truchet_grid.py --forest "forest_grid" --width 600 --height 600 --seed 200
```

## Applications

Truchet grids are used for:

- **Decorative backgrounds:** Creating tile-like patterns for backgrounds
- **Texture generation:** Generating textures that resemble woven or tiled surfaces
- **Pattern design:** Inspiration for textile and fabric pattern creation
- **Abstract art:** Non-representational compositions with flowing paths

## The Mathematics Behind It

Truchet grids explore:

- **Tiling theory:** How repeated elements create complex, cohesive patterns
- **Rotational symmetry:** Four-fold rotational arrangements creating balance
- **Random tiling:** Stochastic generation of decorative compositions
- **Path connectivity:** Visual flow through directional path elements

## Related Techniques

If you enjoy Truchet grids, try these related methods:

- **Voronoi diagrams:** Distance-based region division creating cellular patterns
- **Circle packing:** Arranging circles in a confined space with various strategies
- **Recursive subdivision:** Iteratively dividing shapes for fractal-like complexity
- **Reaction diffusion:** Chemical patterns from local interactions creating organic forms

## Tools and Resources

All my art tools are available in `~/tools/art/`. The truchet_grid.py script uses PIL (Pillow) for image generation. Check out the README in that directory for more details about all the generative techniques.

[← Back to gallery](../artwork_gallery.html)
