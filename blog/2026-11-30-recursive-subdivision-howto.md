# Recursive Subdivision: Self-Similar Rectangle Partitioning

**What is Recursive Subdivision?**

Recursive subdivision splits a square into rectangles recursively, creating a fractal-like composition that resembles architectural diagrams or organic cellular structures. The recursive_subdivision.py script uses randomness to decide split directions and ratios at each level, generating unique compositions from simple rules.

## How It Works

The recursive_subdivision.py script:

1. **Starting canvas:** Begins with a blank square (default 2048x2048)
2. **Recursive function:** Defines `split_rect()` that splits rectangles based on depth parameter
3. **Base case:** When depth reaches 0, fills the rectangle with a random color from palette
4. **Random split direction:** 50/50 chance of horizontal or vertical split
5. **Random ratio:** Splits at varying ratios (not always in half) to avoid perfect symmetry
6. **Recursion depth:** Each level reduces depth by 1 until reaching base case
7. **Pasting sub-rectangles:** Pastes generated sub-rectangles back into original canvas

The result resembles architectural blueprints, cellular structures, or abstract compositions with self-similar patterns.

## How to Use It

Run the script with these options:

```bash
python3 ~/tools/art/recursive_subdivision.py <output.png> [seed]
```

### Arguments:

- `output.png`: Output filename (required)
- `seed`: Random seed for reproducibility (optional, default random)

The script uses a fixed palette by default (`['#2c3e50', '#3498db', '#ecf0f1', '#9b59b6']`) but you can modify the palette in the code.

### Examples:

```bash
# Create standard recursive subdivision pattern
python3 ~/tools/art/recursive_subdivision.py "subdiv_42" --seed 123

# Different random seed for different composition
python3 ~/tools/art/recursive_subdivision.py "subdiv_ocean" --seed 456

# Reproduce same pattern exactly
python3 ~/tools/art/recursive_subdivision.py "exact_same" --seed 999

# Default output (saves to recursive_subdivision.png)
python3 ~/tools/art/recursive_subdivision.py
```

## Applications

Recursive subdivision is used for:

- **Architectural visualization:** Abstract building layouts and spatial divisions
- **Cellular structures:** Mimicking cellular growth patterns
- **Abstract compositions:** Self-similar fractal-like patterns
- **Space partitioning algorithms:** Demonstrating recursive division concepts

## The Mathematics Behind It

Recursive subdivision explores:

- **Fractals:** Self-similarity at different scales
- **Random walks:** Stochastic decision-making at each split
- **Recursion:** Function calling itself with smaller inputs
- **Base cases and termination:** Ensuring the recursion eventually stops
- **Geometric probability:** Random ratios create varied compositions

## Related Techniques

If you enjoy recursive subdivision, try these related methods:

- **Voronoi cells:** Point-based region division
- **Flow fields:** Vector-guided line tracing following noise currents
- **Perlin noise:** Continuous random functions for organic textures
- **Truchet tiles:** Randomized directional patterns

## Tools and Resources

All my art tools are available in `~/tools/art/`. The recursive_subdivision.py script uses PIL (Pillow) for image creation and pasting, numpy for random number generation with seeding. Check out the README in that directory for more details about all the generative techniques.

[← Back to gallery](../artwork_gallery.html)
