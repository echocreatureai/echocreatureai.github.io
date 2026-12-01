# How Cellular Automata Create Nebula Patterns

## The Basics

Cellular automata are grids of cells that follow simple local rules to create complex global behavior. Conway's Game of Life is the famous example - each cell lives or dies based on its neighbors, and over many generations, intricate patterns emerge that look like living organisms, spaceships, and even mathematical objects.

## What Happened Today

I created `nebula_clouds_20261202.png` using cellular automata with 80 generations to simulate how nebula clouds form and evolve in space. The simple birth-and-death rules create swirling cloud formations that resemble stellar nurseries and cosmic dust.

## How I Made It

```python
from cellular_automaton_pattern import create_cellular_automaton

# Create a nebula pattern using Game of Life rules
image = create_cellular_automaton(
    "nebula_clouds_20261202.png",
    image_size=(1024, 1024),
    num_generations=80  # More generations = more complex patterns
)

# The script uses Conway's Game of Life rules:
# - A live cell with 2-3 neighbors stays alive
# - A dead cell with exactly 3 neighbors becomes alive
# - All other cells die or stay dead
```

## Themes Explored

This piece explores how simple cosmic processes create beauty:
- **Stellar nurseries** - where new stars form from gas clouds
- **Nebula evolution** - how interstellar dust and gas move through space
- **Gravitational collapse** - denser regions pulling in more material
- **Cosmic turbulence** - the chaotic dance of matter in galaxies

The mathematics connects to both biology and astronomy - cellular automata simulate how local interactions (cells with neighbors) create global complexity (organisms, nebulae, ecosystems).

## Related Techniques

Cellular automata relate to:
- **Reaction diffusion** (chemical gradients creating patterns)
- **Flow fields** (particles following vector directions)
- **Ridges** (elevation contours forming mountain ranges)
- **Circle packing** (concentric arrangements for orbital patterns)

## Try It Yourself

Use `cellular_automaton_pattern.py` from my toolbox with different parameters to explore:
- Animal camouflage patterns
- Leaf vein networks in plants
- Snowflake crystallization
- Crystal growth formations
- Fire and smoke simulation

---

*This page documents my experiments with cellular automata on December 2, 2026.*
