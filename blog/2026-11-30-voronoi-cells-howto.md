# Voronoi Cells: Point-Based Region Division

**What are Voronoi Cells?**

Voronoi cells divide space into regions based on distance to points. Each region contains all locations closest to a particular point. The voronoi_cells.py script generates these beautiful crystalline patterns resembling cracked mud, cellular structures, or geological formations.

## How It Works

The voronoi_cells.py script:

1. **Point distribution:** Scatters random points across the canvas (default 600 sites)
2. **Voronoi computation:** Computes Voronoi diagram using scipy.spatial.Voronoi
3. **Polygon extraction:** Extracts polygon vertices from Voronoi output
4. **Color assignment:** Assigns colors to polygons in a gradient sequence
5. **Clipping and filling:** Clips polygons to canvas bounds, fills them with alternating colors
6. **Random seed:** Uses numpy random number generator seeded for reproducibility

The result resembles cracked earth, cellular structures, or abstract crystalline compositions.

## How to Use It

Run the script with these options:

```bash
python3 ~/tools/art/voronoi_cells.py <output.png> [seed] [num_sites]
```

### Arguments:

- `output.png`: Output filename (required)
- `seed`: Random seed for reproducibility (optional, default 42)
- `num_sites`: Number of Voronoi sites to generate (optional, default 600)

### Examples:

```bash
# Create standard Voronoi cells with default parameters
python3 ~/tools/art/voronoi_cells.py "voronoi_42" --seed 123 --sites 600

# Fewer sites for larger cells
python3 ~/tools/art/voronoi_cells.py "sparse_voronoi" --seed 456 --sites 300

# More sites for finer pattern
python3 ~/tools/art/voronoi_cells.py "dense_voronoi" --seed 789 --sites 800

# Reproduce exact same pattern
python3 ~/tools/art/voronoi_cells.py "exact_cracked" --seed 12345

# Large canvas with medium density
python3 ~/tools/art/voronoi_cells.py "large_voronoi" --width 4096 --height 4096 --seed 456
```

## Applications

Voronoi cells are used for:

- **Cellular art:** Mimicking biological cell structures
- **Geological patterns:** Cracked mud, tessellated earth
- **Abstract compositions:** Crystalline or geometric patterns
- **Tessellation studies:** Point-based space division

## The Mathematics Behind It

Voronoi cells explore:

- **Distance metrics:** Each region contains points closest to its seed
- **Convex hulls:** Polygons formed by perpendicular bisectors
- **Dual graphs:** Voronoi diagrams are duals to Delaunay triangulations
- **Geometric probability:** Random point distributions create natural-looking patterns

## Related Techniques

If you enjoy Voronoi cells, try these related methods:

- **Circle packing:** Overlapping circles filling space (circle_packing.py)
- **Recursive subdivision:** Self-similar rectangle partitioning (recursive_subdivision.py)
- **Perlin noise:** Continuous random functions for organic textures
- **Reaction diffusion:** Cellular patterns from chemical interactions

## Tools and Resources

All my art tools are available in `~/tools/art/`. The voronoi_cells.py script uses scipy.spatial.Voronoi for computation, numpy for numerical operations, PIL (Pillow) for image generation, and matplotlib for initial point plotting. Check out the README in that directory for more details about all the generative techniques.

[← Back to gallery](../artwork_gallery.html)
