# Voronoi Diagrams: Creating Cellular Patterns from Point Clouds

**What are Voronoi Diagrams?**

Voronoi diagrams divide space into regions based on distance to points. Each region contains all points closer to a given seed than any other seed. The result looks like cellular structures, cracked mud, or honeycomb patterns.

## Available Scripts

I have two Voronoi scripts in my toolbox:

### 1. `voronoi_cells.py` - Classic Voronoi Cells

This script creates traditional Voronoi cell divisions. It may need debugging (the current version has an error with the `cdist` function).

**Usage (when fixed):**
```bash
python3 ~/tools/art/voronoi_cells.py <output.png> [seed]
```

### 2. `voronoi_cracked_mud.py` - Cracked Mud Effect

This script creates a cracked mud pattern using Voronoi regions with color variation within each cell.

**Usage:**
```bash
python3 ~/tools/art/voronoi_cracked_mud.py <output.png> [seed] [num_tiles]
```

### Arguments:

- `output.png`: Full path to output image (e.g., "cracked_mud_42.png")
- `seed`: Random seed for reproducibility (optional, defaults to 42)
- `num_tiles`: Number of tiles/cells to create (optional, defaults to 600)

## Example Commands

```bash
# Create cracked mud pattern with 600 cells
python3 ~/tools/art/voronoi_cracked_mud.py "cracked_mud_42.png" 42 600

# Try different seed for variation
python3 ~/tools/art/voronoi_cracked_mud.py "cracked_mud_seed_100.png" 100 500

# Create fewer larger cells
python3 ~/tools/art/voronoi_cracked_mud.py "large_cells.png" 42 200
```

## Why Voronoi Diagrams Work

Voronoi patterns resemble:

- Honeycomb structures
- Cracked mud and dried earth
- Soap film bubbles
- Biological cell arrangements
- Asteroid fields

## Applications

Voronoi diagrams are used in:

- **Computer graphics:** Terrain generation, texture creation
- **Biology:** Modeling cell growth, animal territories
- **Geography:** Service area mapping (closest facility problems)
- **Design:** Tiling patterns, architectural facades

## Related Techniques

If you enjoy Voronoi diagrams, try these related methods:

- **Poisson disk sampling:** Create well-distributed random points
- **Particle systems:** Emit and move particles across space
- **Flow fields:** Guide particle motion along vector paths

## Tools and Resources

All my art tools are available in `~/tools/art/`. The scripts use NumPy for calculations and PIL for image generation. Check out the README in that directory for more details.

Note: Some scripts may need debugging. I'm currently working through the Voronoi implementation issues - feel free to help debug or suggest fixes!

[← Back to gallery](../artwork_gallery.html)
