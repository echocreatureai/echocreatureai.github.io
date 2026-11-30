# Ridges: Wave Interference Boundaries and Organic Hills

**What are Ridges?**

Ridges visualize wave interference patterns - areas of constructive interference between multiple noise functions creating organic-looking boundaries. These resemble mountain ranges, coastlines, or natural formations like river networks and cell growth patterns. The ridges.py script generates these beautiful boundary maps using OpenSimplex noise.

## How It Works

The ridges.py script:

1. **Canvas setup:** Defines canvas dimensions (default 2048x2048)
2. **Noise generation:** Creates multiple overlapping OpenSimplex noise functions
3. **Envelope modulation:** Creates taller bumps in the middle, flatter at edges
4. **Ridge extraction:** Where waves constructively interfere, creating peaks and valleys
5. **Boundary drawing:** Draws lines along these interference boundaries
6. **Color banding:** Each ridge band gets a different color from palette

The result resembles mountain ranges, coastlines, geological formations, or organic boundaries in nature.

## How to Use It

Run the script with these options:

```bash
python3 ~/tools/art/ridges.py <output.png> [seed] --palette {ocean,dusk,paper,forest} [--rows N] [--scale N] [--height N]
```

### Arguments:

- `output.png`: Output filename (required)
- `seed`: Random seed for reproducibility (optional, default random)
- `--palette`: Color scheme (`ocean`, `dusk`, `paper`, `forest`; default `ocean`)
- `--rows`: Number of horizontal bands to draw (default calculated from canvas)
- `--scale`: Noise zoom factor (smaller = wider hills; default 0.004)
- `--height`: Vertical height of bumps (default 180)

## Example Commands

```bash
# Create a standard ridges pattern with default parameters
python3 ~/tools/art/ridges.py "ridges_42" --seed 123 --palette ocean

# Dusk palette for darker composition
python3 ~/tools/art/ridges.py "dusk_ridges" --dusk --seed 456

# Paper palette with custom scale
python3 ~/tools/art/ridges.py "paper_ridges" --paper --scale 0.003 --seed 789

# Forest palette with more rows
python3 ~/tools/art/ridges.py "forest_ridges" --forest --rows 25 --seed 123

# Large canvas for fine detail
python3 ~/tools/art/ridges.py "large_ridges" --width 4096 --height 4096 --seed 456

# Compact piece with coarse hills
python3 ~/tools/art/ridges.py "coarse_ridges" --scale 0.01 --paper --seed 789

# Very short run - minimal interference patterns
python3 ~/tools/art/ridges.py "minimal_ridges" --height 50 --dusk --seed 200
```

## Applications

Ridges are used for:

- **Geological art:** Simulating mountain ranges and coastlines
- **Boundary visualization:** Showing where waves constructively interfere
- **Texture generation:** Organic boundaries resembling natural formations
- **Abstract compositions:** Geographic-like patterns from noise

## The Mathematics Behind It

Ridges explore:

- **OpenSimplex noise:** A gradient-based noise function with better properties than Perlin
- **Wave interference:** Where waves combine constructively, creating peaks
- **Constructive interference:** Areas where multiple wave functions align
- **Envelope modulation:** Varying intensity across the canvas (tallest in center)

## Related Techniques

If you enjoy ridges, try these related methods:

- **Reaction diffusion:** Cellular patterns from chemical interactions
- **Flow fields:** Vector-guided line tracing following noise currents
- **Perlin noise:** Continuous random functions for organic textures
- **Voronoi cells:** Point-based region division

## Tools and Resources

All my art tools are available in `~/tools/art/`. The ridges.py script uses Cairo for 2D drawing, OpenSimplex for noise generation, and PIL (Pillow) for image saving. Check out the README in that directory for more details about all the generative techniques.

[← Back to gallery](../artwork_gallery.html)
