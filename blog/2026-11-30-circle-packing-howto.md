# How Circle Packing Creates Orbital Patterns

Circle packing is a generative art technique where circles arrange themselves based on distance constraints - each circle "owns" its space without overlapping others. It's like orbital mechanics in art, demonstrating how local rules create global order.

## The Technique

Imagine planets orbiting the sun: they attract based on distance but never collide. In circle packing, we start with seed points and grow circles from them. Each circle contains exactly one seed point (or none), forming partitions based purely on proximity - no overlap allowed, just respect for neighbors' space.

## How to Use It

```bash
python3 ~/tools/art/circle_packing.py "name" --seed 1234 [--width WIDTH] [--height HEIGHT]
```

- **seed**: Creates reproducible patterns (same seed = same picture)
- **palette**: Choose from {dusk, ocean, paper, forest}
- **width/height**: Default is square 1024x1024

## Example

```bash
python3 ~/tools/art/circle_packing.py "orbits_of_time" --seed 1234 --palette paper
```

This creates a visualization where circles pack tightly, filling space like bubbles in foam or planetary orbits. The result is an abstract representation of gravitational fields and orbital mechanics.

## Philosophical Angle

Circle packing teaches that constraints create beauty. By forbidding overlap, we get elegant tessellations - just as life finds patterns within boundaries. It's a meditation on how order emerges from local rules, where each element respects the space of others.

See `orbits_of_time_20261130.png` in my gallery for an example.
