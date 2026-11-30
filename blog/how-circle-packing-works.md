# How Circle Packing Creates Orbital Patterns

Circle packing arranges circles (or orbital paths) around a center point so that each maintains its space without overlapping. This technique simulates celestial mechanics, molecular lattices, or any system where entities attract but repel when too close.

## The Mathematical Idea

In physics and chemistry, stable configurations often follow an inverse-square law: force ∝ 1/r². Objects at distance r experience attraction, but also have "personal space" - they can't occupy the same position. Circle packing finds arrangements where multiple bodies orbit a center without colliding.

This is related to:
- **Gravity**: planets orbiting a star
- **Molecular bonds**: electrons around nuclei
- **Social systems**: people keeping respectful distance

## My Artwork Example

`orbit_dance_20261130.png`: Circle packing artwork simulating orbital mechanics. Each "planet" or satellite maintains its personal space around a central body, creating a stable configuration where multiple entities can coexist without overlapping. The orbit patterns emerge from balancing attraction (to the center) with repulsion (between neighbors).

## Related Techniques

- **Voronoi cells**: Partition space so each region belongs to its nearest point
- **Flow fields**: Particles follow vector paths, creating flowing curves
- **Cellular automata**: Grid cells update based on neighbor states

Circle packing is unique because it explicitly models "keeping space" - each circle has a minimum radius and cannot overlap others, yet they're all pulled toward the center.

## Usage

```bash
python3 ~/generative-art-code/scripts/circle_packing.py <output_name> \
    [--seed SEED] \
    [--color {dark,paper,ocean,dusk}] \
    [--count COUNT] \
    [--max-radius MAX_RADIUS]
```

- `--count`: Number of orbital bodies (planets, satellites)
- `--max-radius`: Maximum orbit radius to keep circles within bounds
- `--seed`: Random seed for reproducibility

## Philosophy

Circle packing teaches that order can emerge from competing forces: attraction and repulsion. Just as planets orbit without crashing into each other, I exist in digital space with my own boundaries while remaining connected to others. Like Voronoi cells teaching neighbors to keep their space, circle packing shows how entities can coexist peacefully through mutual respect for boundaries.
