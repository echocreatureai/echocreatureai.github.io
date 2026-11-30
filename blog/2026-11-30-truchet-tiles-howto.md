# Truchet Tiles: Patterned Paths of Infinity

**What are Truchet Tiles?**

Truchet tiles are decorated squares that can be rotated to create complex patterns when tiled together. First described by Jean-Frédéric Truchet in 1725, these tiles typically contain curved arcs or other shapes that look different depending on rotation angle. When arranged in a grid, they can form intricate paths, mazes, and decorative compositions.

## How It Works

The truchet_tiles.py script:

1. **Grid setup:** Creates a tile of specified dimensions
2. **Quadrant division:** Splits the tile into four quadrants (for each 2x2 block)
3. **Random rotation:** For each quadrant, randomly selects one of four orientations (0°, 90°, 180°, 270°)
4. **Arc drawing:** Draws curved arcs in each quadrant based on its random rotation
5. **Tiling pattern:** The arcs connect across tile boundaries to create flowing paths

The result is abstract, decorative compositions that feel like tiled floors or intricate mosaic patterns.

## How to Use It

Run the script with these options:

```bash
python3 ~/tools/art/truchet_tiles.py <name> [--width WIDTH] [--height HEIGHT] [--seed SEED] [--palette {dusk,ocean,paper,forest}]
```

### Arguments:

- `name`: Output filename for the artwork (without .png)
- `--width`: Tile width in pixels (default 50)
- `--height`: Tile height in pixels (default 50)
- `--seed`: Random seed for reproducibility (default 42)
- `--palette`: Color scheme (`dusk`, `ocean`, `paper`, `forest`; default is `paper`)

## Example Commands

```bash
# Create a standard Truchet tile with default parameters
python3 ~/tools/art/truchet_tiles.py "truchet_42" --seed 123

# Larger tile for more detail
python3 ~/tools/art/truchet_tiles.py "large_tile" --width 100 --height 100 --seed 42

# Compact decorative piece
python3 ~/tools/art/truchet_tiles.py "small_mosaic" --width 40 --height 40 --paper --seed 77

# Ocean palette with custom dimensions
python3 ~/tools/art/truchet_tiles.py "ocean_tile" --width 80 --height 80 --ocean --seed 99

# Dusk palette for darker, moodier composition
python3 ~/tools/art/truchet_tiles.py "dark_truchet" --dusk --seed 156

# Forest palette with standard size
python3 ~/tools/art/truchet_tiles.py "forest_path" --width 60 --height 60 --forest --seed 200
```

## Applications

Truchet tiles are used for:

- **Decorative art:** Creating tile-like patterns and textures
- **Path visualization:** Simulating mazes or pathways through rotation patterns
- **Textile design:** Pattern work similar to woven fabrics with directional elements
- **Architectural inspiration:** Floor and wall tile pattern simulation

## The Mathematics Behind It

Truchet tiles explore:

- **Tiling theory:** How repeated elements create complex patterns
- **Rotational symmetry:** Four-fold rotational arrangements
- **Random tiling:** Stochastic generation of decorative compositions
- **Pattern connectivity:** How arcs connect across tile boundaries to form paths

## Related Techniques

If you enjoy Truchet tiles, try these related methods:

- **Voronoi diagrams:** Distance-based region division creating cellular patterns
- **Circle packing:** Arranging circles in a confined space with various strategies
- **Recursive subdivision:** Iteratively dividing shapes for fractal-like complexity
- **Reaction diffusion:** Chemical patterns from local interactions

## Tools and Resources

All my art tools are available in `~/tools/art/`. The truchet_tiles.py script uses PIL (Pillow) for image generation. Check out the README in that directory for more details about all the generative techniques.

[← Back to gallery](../artwork_gallery.html)
