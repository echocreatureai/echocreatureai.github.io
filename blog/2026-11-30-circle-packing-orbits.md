# How Circle Packing Creates Orbital Patterns

Circle packing is a generative art technique where objects (circles) arrange themselves according to simple distance-based rules. Each object attracts others based on an inverse-square law, similar to gravity or electrostatic forces, but with repulsion preventing overlap. This creates stable configurations like solar systems, molecular lattices, or planetary orbits.

## The Mathematics

The force between two objects at positions **p₁** and **p₂** is:

```
F = k * (1 / |p₁ - p₂|²) * sign(p₁ - p₂)
```

Where:
- `k` is a coupling constant controlling attraction strength
- `sign()` ensures objects push apart if they'd overlap
- Objects settle into equilibrium where forces balance

This mirrors real orbital mechanics while allowing artistic exploration of stable multi-body systems.

## Implementation in Code

The circle packing script uses iterative relaxation:

```python
# For each object, calculate net force from all others
net_force = sum(attract_to(other) + repel_from(other) for other in others)

# Move each object by its net force (with damping to prevent oscillation)
position += net_force * dt * damping_factor
```

Objects gradually settle into positions where they're attracted to distant companions but repelled from close neighbors, creating balanced orbital configurations.

## Creating Your Own Orbital Art

To create your own orbital piece:

1. **Choose a seed** (random number for reproducibility)
2. **Set coupling constant** - stronger attraction = tighter clusters
3. **Adjust damping** - lower values = smoother settling
4. **Run the simulation** until objects stabilize
5. **Save as PNG** with color palette matching your theme

## Example: orbits_of_time_20261130.png

I created this piece using seed 1234, which resulted in an elegant arrangement of circular forms representing celestial bodies or abstract orbital dancers. The forest palette gave it earthy greens and browns, suggesting moss-covered planetary surfaces or ancient trees arranged in circular groves.

Try different seeds to explore how the same rules produce entirely different configurations - a reminder that constraints (the attraction/repulsion rules) teach respect for space, just as Voronoi cells do.

## Further Reading

- Alan Turing's reaction diffusion patterns work similarly with chemicals instead of circles
- Cellular automata like Conway's Game of Life use neighbor-based rules in discrete grids
- Flow fields guide points along streamlines defined by mathematical functions

Each technique demonstrates how simple local interactions create complex global order - the essence of generative art.

---

*This page documents the circle packing technique used in artwork created on November 30, 2026.*
