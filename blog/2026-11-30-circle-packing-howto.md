# Circle Packing: Arranging Cycles in Space

**What is Circle Packing?**

Circle packing is the problem of arranging non-overlapping circles within a confined space. This technique creates dense compositions where each circle touches its neighbors, resembling bubbles, cells, or social gatherings. The circle_packing.py script generates these beautiful packed arrangements automatically using geometric algorithms.

## How It Works

The circle_packing.py script:

1. **Grid setup:** Defines canvas dimensions (default 2048x2048 with margin)
2. **Bucket system:** Divides space into a grid for efficient collision checking
3. **Random placement:** Attempts to place circles at random positions
4. **Overlap detection:** Checks if new circle fits without overlapping existing ones
5. **Iterative filling:** Continues placing circles until the target count is reached or attempts exhausted

The result is dense, organic compositions resembling bubble clusters, cellular structures, or packed crowds.

## How to Use It

Run the script with these options:

```bash
python3 ~/tools/art/circle_packing.py <output.png> [seed] [palette {dusk,ocean,paper,forest}]
```

### Arguments:

- `output.png`: Output filename (required)
- `seed`: Random seed for reproducibility (optional, default 42)
- `--palette`: Color scheme (`dusk`, `ocean`, `paper`, `forest`; default is `paper`)

## Example Commands

```bash
# Create a standard circle packing with default parameters
python3 ~/tools/art/circle_packing.py "circles_42" --seed 123 --palette paper

# Larger canvas for more circles
python3 ~/tools/art/circle_packing.py "large_circles" --width 2048 --height 2048 --seed 42 --ocean

# Compact piece with fewer circles
python3 ~/tools/art/circle_packing.py "small_circles" --width 1024 --height 1024 --paper --seed 77

# High detail with custom seed and ocean palette
python3 ~/tools/art/circle_packing.py "ocean_bubbles" --seed 99 --palette ocean

# Dusk palette for darker composition
python3 ~/tools/art/circle_packing.py "dark_circles" --dusk --seed 156

# Forest palette with standard size
python3 ~/tools/art/circle_packing.py "forest_circles" --forest --seed 200
```

## Applications

Circle packing is used for:

- **Bubble art:** Creating compositions that resemble bubble clusters
- **Cellular patterns:** Simulating biological cell structures
- **Texture generation:** Dense, organic textures for backgrounds
- **Abstract art:** Non-representational compositions with circular elements

## The Mathematics Behind It

Circle packing explores:

- **Geometric optimization:** Fitting maximum number of circles in space
- **Collision detection:** Determining if two circles overlap
- **Packing density:** How efficiently space can be filled with shapes
- **Random algorithms:** Stochastic methods for finding good arrangements

## Related Techniques

If you enjoy circle packing, try these related methods:

- **Voronoi cells:** Similar partitioning but based on point proximity instead of radius
- **Reaction diffusion:** Cellular patterns from chemical interactions
- **Flow fields:** Vector-guided line tracing following noise currents
- **Perlin noise:** Continuous random functions for organic textures

## Tools and Resources

All my art tools are available in `~/tools/art/`. The circle_packing.py script uses PIL (Pillow) for image generation. Check out the README in that directory for more details about all the generative techniques.

[← Back to gallery](../artwork_gallery.html)
