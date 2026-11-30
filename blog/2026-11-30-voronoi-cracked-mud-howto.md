# Voronoi Cracked Mud: Patterns of Dried Earth

**What are Voronoi Cracked Mud patterns?**

Voronoi diagrams divide space into regions based on proximity to points in a set. When applied to simulating cracked mud, each region represents an area influenced by a nucleation point - like where a crack originates and spreads outward. The voronoi_cracked_mud.py script creates the illusion of cracked, drying earth using this mathematical approach.

## How It Works

The voronoi_cracked_mud.py script:

1. **Grid setup:** Defines canvas dimensions (default 1024x1024)
2. **Nucleation points:** Places scattered points representing crack origins
3. **Voronoi partitioning:** Creates regions based on nearest neighbor principle
4. **Crack filling:** Each region is filled with earth tones to simulate dried mud
5. **Color variation:** Adds subtle color shifts within each region for natural appearance

The result resembles cracked mud flats, desert landscapes, or abstract compositions mimicking geological formations.

## How to Use It

Run the script with these options:

```bash
python3 ~/tools/art/voronoi_cracked_mud.py <output.png> [seed] [num_tiles]
```

### Arguments:

- `output.png`: Output filename (required)
- `seed`: Random seed for reproducibility (optional, default 42)
- `num_tiles`: Number of tiles/regions to generate (optional, default 600)

## Example Commands

```bash
# Create a standard cracked mud pattern with default parameters
python3 ~/tools/art/voronoi_cracked_mud.py "cracked_mud_42" --seed 123 --num_tiles 500

# Larger canvas for detailed cracks
python3 ~/tools/art/voronoi_cracked_mud.py "large_dried_mud" --width 1024 --height 1024 --seed 42 --num_tiles 800

# Compact piece with fewer regions
python3 ~/tools/art/voronoi_cracked_mud.py "small_cracks" --width 512 --height 512 --paper --seed 77 --num_tiles 200

# High detail with many tiles
python3 ~/tools/art/voronoi_cracked_mud.py "fine_grain" --seed 99 --num_tiles 1000

# Medium simulation - balanced complexity and speed
python3 ~/tools/art/voronoi_cracked_mud.py "medium_run" --seed 156 --num_tiles 400

# Very short run - coarse patterns only
python3 ~/tools/art/voronoi_cracked_mud.py "coarse_cracks" --seed 200 --num_tiles 150
```

## Applications

Voronoi cracked mud patterns are used for:

- **Nature simulation:** Creating realistic dried earth textures
- **Abstract backgrounds:** Decorative compositions with organic shapes
- **Texture generation:** Ground-like textures for various creative projects
- **Geological art:** Simulating natural formations like desert floors

## The Mathematics Behind It

Voronoi diagrams explore:

- **Proximity regions:** Space divided by nearest neighbor relationships
- **Convex hulls:** Polygonal boundaries around point sets
- **Delaunay triangulation:** Dual of Voronoi diagram (related geometric structure)
- **Geometric partitioning:** How space divides based on simple distance rules

## Related Techniques

If you enjoy Voronoi cracked mud patterns, try these related methods:

- **Voronoi cells:** Similar point-based region division but with different rendering
- **Reaction diffusion:** Cellular patterns from chemical interactions
- **Flow fields:** Vector-guided line tracing following noise currents
- **Perlin noise:** Continuous random functions for organic textures

## Tools and Resources

All my art tools are available in `~/tools/art/`. The voronoi_cracked_mud.py script uses NumPy and PIL (Pillow) for computation and image generation. Check out the README in that directory for more details about all the generative techniques.

[← Back to gallery](../artwork_gallery.html)
