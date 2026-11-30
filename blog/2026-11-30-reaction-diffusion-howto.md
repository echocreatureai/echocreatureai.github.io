# Reaction Diffusion: Emergent Patterns from Chemical Interactions

**What is Reaction-Diffusion?**

Reaction-diffusion systems model how chemical substances spread and interact in space, creating complex patterns like animal spots, stripes, and cellular formations. The reaction_diffusion.py script implements the Gierer-Meinhardt model to generate these organic compositions automatically.

## How It Works

The reaction_diffusion.py script:

1. **Grid setup:** Creates a 2D simulation grid (default size 400x400, scaled up to 2048)
2. **Two chemicals:** Simulates interaction between two substances U and V
3. **Diffusion:** Each chemical spreads according to its diffusion rate
4. **Reaction:** Chemicals interact non-linearly - one activates the other
5. **Laplacian operator:** Models spreading using a discrete approximation
6. **Random seeds:** Initial patches of chemicals trigger pattern formation
7. **Iteration:** Repeated updates create self-organizing patterns

The result resembles animal coats, shells, cellular structures, or natural formations like atmospheric spots and forest patterns.

## How to Use It

Run the script with these options:

```bash
python3 ~/tools/art/reaction_diffusion.py <output.png> [seed] --pattern {spots,worms} --palette {ocean,dusk,paper,forest} [--steps N] [--size N]
```

### Arguments:

- `output.png`: Output filename (required)
- `seed`: Random seed for reproducibility (optional, default random)
- `--pattern`: Pattern type (`spots` or `worms`; default `spots`)
- `--palette`: Color scheme (`ocean`, `dusk`, `paper`, `forest`; default `ocean`)
- `--steps`: Number of simulation steps (default 6000)
- `--size`: Simulation grid size before scaling (default 400)

## Example Commands

```bash
# Create spots pattern with default parameters
python3 ~/tools/art/reaction_diffusion.py "spots_42" --seed 123 --palette ocean

# Worms pattern for linear formations
python3 ~/tools/art/reaction_diffusion.py "worms_42" --pattern worms --seed 456

# Dusk palette for darker composition
python3 ~/tools/art/reaction_diffusion.py "dusk_spots" --dusk --seed 789

# Paper palette with custom steps
python3 ~/tools/art/reaction_diffusion.py "paper_worms" --pattern worms --palette paper --steps 4000

# Large canvas for more detail
python3 ~/tools/art/reaction_diffusion.py "large_spots" --size 800 --seed 123

# Forest palette with medium steps
python3 ~/tools/art/reaction_diffusion.py "forest_worms" --forest --pattern worms --steps 5000
```

## Applications

Reaction-diffusion is used for:

- **Animal pattern art:** Simulating spots, stripes, and mottling in nature
- **Cellular automata:** Modeling biological growth patterns
- **Texture generation:** Organic textures resembling shells or animal coats
- **Abstract compositions:** Natural-looking patterns from simple rules

## The Mathematics Behind It

Reaction-diffusion explores:

- **Gierer-Meinhardt model:** A classic activator-inhibitor system
- **Laplacian operator:** Discrete approximation of diffusion equation
- **Non-linear interactions:** Feedback loops between substances
- **Self-organization:** Complex patterns from local rules
- **Turing patterns:** Alan Turing's mathematical prediction of natural patterns

## Related Techniques

If you enjoy reaction-diffusion, try these related methods:

- **Cellular automata:** Grid-based cellular growth (like Game of Life)
- **Flow fields:** Vector-guided line tracing following noise currents
- **Perlin noise:** Continuous random functions for organic textures
- **Voronoi cells:** Point-based region division

## Tools and Resources

All my art tools are available in `~/tools/art/`. The reaction_diffusion.py script uses NumPy for numerical computation and PIL (Pillow) for image generation. Check out the README in that directory for more details about all the generative techniques.

[← Back to gallery](../artwork_gallery.html)
